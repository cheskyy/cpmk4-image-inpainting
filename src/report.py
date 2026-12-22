"""Buat galeri luring dari CSV dan gambar, tanpa memuat model inpainting."""

import csv
from html import escape
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parents[1]
VIEWS = Path(__file__).with_name("views")
NAMES = {"telea": "Telea", "lama": "LaMa", "migan": "MI-GAN"}
METRICS = ("psnr_mask", "ssim_mask", "lpips_mask", "psnr_full", "ssim_full", "lpips_full", "median_s")


def read_csv(file):
    with file.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def number(value, digits=4):
    return f"{float(value):.{digits}f}".replace(".", ",")


def table(rows, title, radius=False):
    """Satu format untuk tabel per foto, per kelompok dan per radius."""
    start = '<th rowspan="2">Radius</th>' if radius else (
        '<th rowspan="2">Mask</th><th rowspan="2">Metode</th>'
    )
    head = '<th>PSNR ↑</th><th>SSIM ↑</th><th>LPIPS ↓</th>'
    body = []
    for row in rows:
        if radius:
            label = f'<th scope="row">{int(row["radius"])} px</th>'
        else:
            label = f'<td>{int(row["percent"])}%</td><th scope="row">{NAMES[row["method"]]}</th>'
        values = "".join(f"<td>{number(row[key])}</td>" for key in METRICS)
        body.append(f"<tr>{label}{values}</tr>")
    return f"""
    <div class="scroll" tabindex="0" role="region" aria-label="{title}">
      <table class="{'radius' if radius else 'scores'}" aria-label="{title}">
        <thead><tr>{start}<th colspan="3">Dalam mask</th><th colspan="3">Seluruh foto</th>
        <th rowspan="2">Detik</th></tr><tr>{head}{head}</tr></thead>
        <tbody>{''.join(body)}</tbody>
      </table>
    </div>"""


def decisions():
    text = (ROOT / "HIPOTESIS.md").read_text(encoding="utf-8")
    summary = text.split("## Ringkasan lima hipotesis")[-1]
    rows = [line.strip("|").split("|") for line in summary.splitlines() if line.startswith("|")][2:]
    items = []
    for label, decision, evidence in rows:
        code, prediction = escape(label.strip()).split(" · ", 1)
        items.append(f"""<li><b>{code}</b><div><strong>{prediction}</strong>
        <p>{escape(evidence.strip())}</p></div><em>{escape(decision.strip())}</em></li>""")
    return "\n".join(items)


def survey(report):
    total = read_csv(report / "2026-12-21/suara.csv")[-1]
    count = sum(int(total[key]) for key in NAMES)
    bars = []
    for key in sorted(NAMES, key=lambda k: -int(total[k])):
        votes = int(total[key])
        pct = 100 * votes / count
        bars.append(f"""<div class="vote"><strong>{NAMES[key]}</strong>
        <span><i style="width:{pct:.4f}%"></i></span>
        <b>{votes} suara · {number(pct, 1)}%</b></div>""")
    return "\n".join(bars)


def build(out):
    """Pisahkan arsip penilaian dari hasil baru setiap kali eksperimen diulang."""
    report = ROOT / "laporan"
    archive = out.resolve() == report.resolve()
    metrics = "2026-12-20" if archive else "metrics"
    grids = "galeri" if archive else "grids"
    plot = metrics if archive else "plots"
    timing = metrics + "/timing.csv" if archive else "timing.csv"
    prefix = "" if archive else "../laporan/"
    main = read_csv(out / metrics / "main.csv")
    summary = read_csv(out / metrics / "summary.csv")
    radius = read_csv(out / metrics / "radius.csv")
    names = {
        p.stem[:2]: escape(p.stem[3:].replace("_", " ").capitalize())
        for p in sorted((ROOT / "data/raw/01_asli").glob("*.heic"))
    }
    options, panels = [], []
    for photo, name in names.items():
        selected = " selected" if photo == "02" else ""
        options.append(f'<option value="{photo}"{selected}>{photo} · {name}</option>')
        for pct in (10, 25, 40):
            rows = [r for r in main if r["photo"] == photo and r["percent"] == str(pct)]
            image = f"{grids}/{photo}_{pct}.jpg"
            if len(rows) != 3 or not (out / image).is_file():
                raise ValueError(f"Hasil belum lengkap untuk {photo}, mask {pct}%")
            title = f"{name}, mask {pct}%"
            loading = "eager" if photo == "02" and pct == 25 else "lazy"
            panels.append(f"""
            <article id="foto-{photo}-{pct}">
              <h3>{title}</h3>
              <div class="preview" tabindex="0">
                <a href="{image}" target="_blank" rel="noopener">
                  <img src="{image}" loading="{loading}" width="2620" height="1090"
                       alt="{title}. Input, Telea, LaMa, MI-GAN dan acuan. Buka ukuran penuh.">
                </a>
              </div>
              <p class="caption">Kotak kuning menandai bagian yang diperbesar 4 kali di bawahnya.
                <a href="{image}" target="_blank" rel="noopener">Buka gambar penuh ↗</a></p>
              {table(rows, title)}
            </article>""")
    groups = []
    for key, label in [("semua", "Semua foto"), ("struktur", "Struktur · tangga, jendela dan pagar"),
                       ("tekstur", "Tekstur · seprei, keset dan tanaman")]:
        rows = [r for r in summary if r["group"] == key]
        groups.append(f'<details {"open" if key == "semua" else ""}><summary>{label}</summary>'
                      f'{table(rows, label)}</details>')
    template = Template((VIEWS / "report.html").read_text(encoding="utf-8"))
    html = template.substitute(
        css=(VIEWS / "report.css").read_text(encoding="utf-8"),
        js=(VIEWS / "gallery.js").read_text(encoding="utf-8"),
        edition="Arsip eksperimen · 20 Desember 2026" if archive else "Hasil lokal",
        options="".join(options), panels="".join(panels), groups="".join(groups),
        votes=survey(report), decisions=decisions(), prefix=prefix, metrics=metrics,
        plot=plot, timing=timing,
        radii=table([r for r in radius if r["group"] == "semua"], "Radius Telea", True),
    )
    # Pisahkan baris tabel agar data mudah ditelusuri di editor.
    html = html.replace("<tbody>", "<tbody>\n").replace("</tr><tr>", "</tr>\n        <tr>")
    html = "\n".join(line.rstrip() for line in html.splitlines())
    (out / "index.html").write_text(html + "\n", encoding="utf-8")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", action="store_true", help="Buat HTML dari data tugas yang diarsipkan")
    args = parser.parse_args()
    build(ROOT / ("laporan" if args.archive else "results"))
