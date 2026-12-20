"""Score each reconstruction once, then aggregate with equal weight per photo."""

import csv
import json
import statistics as st
import platform, subprocess
import numpy as np
from PIL import Image
from .engine import METHODS, square, SEED
from .quality import scores, load_model

TEXTURE = {"02", "03", "10"}
STRUCTURE = {"05", "08", "09"}
METRICS = [f"{m}_{r}" for r in ("mask", "full") for m in ("psnr", "ssim", "lpips")]


def write_csv(path, rows):
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def summary(rows):
    return dict(
        n=len(rows),
        **{k: st.mean(float(r[k]) for r in rows) for k in METRICS},
        median_s=st.median(float(r["median_s"]) for r in rows),
    )


def evaluate(out):
    folder = out / "images"
    metrics = out / "metrics"
    metrics.mkdir(exist_ok=True)
    info = {
        "system": platform.platform(),
        "architecture": platform.machine(),
        "provider": "CPUExecutionProvider",
        "threads": 4,
        "warmup": 1,
        "repeats": 5,
        "seed": SEED,
        "lpips": "squeeze v0.1 spatial",
    }
    if platform.system() == "Darwin":
        for key in ["machdep.cpu.brand_string", "hw.memsize"]:
            info[key] = subprocess.check_output(
                ["sysctl", "-n", key], text=True
            ).strip()
    (metrics / "device.json").write_text(json.dumps(info, indent=2))
    with (out / "timing.csv").open() as f:
        trials = list(csv.DictReader(f))
    if len(trials) != 130:
        raise ValueError("Data pengukuran belum lengkap")
    net = load_model()
    main, ablation = [], []
    for row in trials:
        photo = row["photo"]
        pct = int(row["percent"])
        radius = int(row["radius"])
        method = row["method"]
        key = method if radius in (0, 3) else method + str(radius)
        ref = np.asarray(Image.open(folder / f"{photo}_ref.png"))
        pred = np.asarray(Image.open(folder / f"{photo}_{pct}_{key}.png"))
        m = square(pct)
        if not np.array_equal(pred[m == 0], ref[m == 0]):
            raise ValueError("Perubahan di luar mask")
        values = scores(net, ref, pred, m)
        if not np.isfinite(list(values.values())).all():
            raise ValueError(row)
        group = (
            "tekstur"
            if photo in TEXTURE
            else "struktur"
            if photo in STRUCTURE
            else "lain"
        )
        item = dict(
            photo=photo,
            group=group,
            percent=pct,
            actual_percent=row["actual_percent"],
            method=method,
            radius=radius or "",
            median_s=float(row["median_s"]),
            **values,
        )
        if radius in (0, 3):
            main.append(item)
        if pct == 25 and method == "telea":
            ablation.append(item)
    write_csv(metrics / "main.csv", main)
    write_csv(metrics / "ablation.csv", ablation)
    aggregates = []
    for group in ("semua", "tekstur", "struktur"):
        for pct in (10, 25, 40):
            for method in METHODS:
                selection = [
                    r
                    for r in main
                    if r["percent"] == pct
                    and r["method"] == method
                    and (group == "semua" or r["group"] == group)
                ]
                aggregates.append(
                    dict(group=group, percent=pct, method=method, **summary(selection))
                )
    write_csv(metrics / "summary.csv", aggregates)
    series = []
    for group in ("semua", "tekstur"):
        for radius in [1, 3, 5, 7, 9]:
            rows = [
                r
                for r in ablation
                if r["radius"] == radius and (group == "semua" or r["group"] == group)
            ]
            series.append(dict(group=group, radius=radius, **summary(rows)))
    write_csv(metrics / "radius.csv", series)
    plot(out, series)


def plot(out, series):
    import matplotlib

    matplotlib.use("Agg")
    from matplotlib import pyplot as plt

    (out / "plots").mkdir(exist_ok=True)
    fig, axes = plt.subplots(1, 3, figsize=(13, 4.3))
    for ax, metric, title in zip(axes, METRICS[:3], ["PSNR (dB)", "SSIM", "LPIPS"]):
        for group, label, color in [
            ("semua", "10 foto", "#1464a5"),
            ("tekstur", "3 foto tekstur", "#b54113"),
        ]:
            data = [r for r in series if r["group"] == group]
            ax.plot(
                [r["radius"] for r in data],
                [r[metric] for r in data],
                marker="o",
                label=label,
                color=color,
            )
        ax.set(xticks=[1, 3, 5, 7, 9], xlabel="Radius (px)", title=title)
        ax.grid(axis="y", alpha=0.25)
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].legend(frameon=False)
    fig.suptitle("Telea  /  Rata-rata metrik di dalam mask 25%", fontsize=16)
    fig.tight_layout()
    fig.savefig(out / "plots/ablation.png", dpi=160)
    plt.close(fig)
