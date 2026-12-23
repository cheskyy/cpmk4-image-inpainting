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


# Urutan kolom mengikuti cara membaca hasil. Nilai asli tetap ada di CSV.
COLUMN_LABELS = {
    "photo": "Foto", "group": "Kelompok", "percent": "Mask", "actual_percent": "Luas aktual",
    "method": "Metode", "radius": "Radius", "n": "Jumlah foto", "median_s": "Median (s)",
    "question": "Soal", **NAMES,
    **{f"t{i}_s": f"Uji {i} (s)" for i in range(1, 6)},
    **{f"{metric}_{area}": f"{label}<br>{region}"
       for area, region in [("mask", "mask"), ("full", "foto utuh")]
       for metric, label in [("psnr", "PSNR ↑"), ("ssim", "SSIM ↑"), ("lpips", "LPIPS ↓")]},
}


def display_value(key, value, names):
    if not value:
        return "—"
    if key == "photo":
        return f"{escape(value)} · {names[value]}"
    if key == "method":
        return NAMES[value]
    if key == "group":
        return escape(value.capitalize())
    if key == "percent":
        return f"{int(value)}%"
    if key == "actual_percent":
        return number(value, 3) + "%"
    if key == "radius":
        return f"{int(value)} px"
    if key in METRICS or key.endswith("_s"):
        return number(value, 6 if key.endswith("_s") else 4)
    return escape(value)


def data_tables(out, metrics, timing, prefix, names):
    """Sertakan seluruh baris agar tabel juga berfungsi saat dibuka tanpa server."""
    datasets = [
        ("foto", "Per foto", f"{metrics}/main.csv", "Skor tiap metode untuk setiap foto dan luas mask."),
        ("kelompok", "Per kelompok", f"{metrics}/summary.csv",
         "Rata-rata skor dan median waktu untuk semua foto, foto bertekstur dan foto struktur."),
        ("waktu", "Waktu", timing, "Lima pengukuran waktu per konfigurasi dalam detik, setelah pemanasan."),
        ("radius-foto", "Radius per foto", f"{metrics}/ablation.csv",
         "Hasil Telea pada lima radius untuk setiap foto dengan mask 25%."),
        ("radius", "Rata-rata radius", f"{metrics}/radius.csv",
         "Rata-rata skor dan median waktu Telea untuk semua foto dan tiga foto bertekstur."),
        ("suara", "Suara", f"{prefix}2026-12-21/suara.csv",
         "Pilihan 11 responden pada tiap soal. Baris terakhir menjumlahkan suara dari 10 soal."),
    ]
    links, panels = [], []
    for slug, label, file, description in datasets:
        rows = read_csv(out / file)
        columns = [key for key in COLUMN_LABELS if key in rows[0]]
        if set(columns) != set(rows[0]):
            raise ValueError(f"Kolom CSV belum dikenali di {file}")
        if "question" in columns:
            columns = list(rows[0])
        header = "".join(f'<th scope="col">{COLUMN_LABELS[k]}</th>' for k in columns)
        body = []
        for row in rows:
            values = [display_value(key, row[key], names) for key in columns]
            cells = "".join(f"<td>{v}</td>" for v in values[1:])
            body.append(f'<tr><th scope="row">{values[0]}</th>{cells}</tr>')
        panel_id = f"data-{slug}"
        links.append(f'<a href="#{panel_id}">{label}</a>')
        panels.append(f"""
        <div class="dataset" id="{panel_id}">
          <h3>{label}</h3>
          <p>{description}</p>
          <div class="tools">
            <label hidden>Cari <input type="search" placeholder="Ketik kata atau angka" aria-label="Cari di tabel {label}"></label>
            <span role="status">{len(rows)} baris</span>
            <a href="{file}" download>Unduh CSV ↓</a>
          </div>
          <div class="scroll" tabindex="0" role="region" aria-label="Tabel {label}">
            <table aria-label="{label}">
              <thead><tr>{header}</tr></thead>
              <tbody>{''.join(body)}</tbody>
            </table>
          </div>
        </div>""")
    return '<nav aria-label="Pilih tabel">' + "".join(links) + "</nav>" + "".join(panels)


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
    template = Template((VIEWS / "index.html").read_text(encoding="utf-8"))
    html = template.substitute(
        css="\n".join((VIEWS / f).read_text(encoding="utf-8") for f in ("report.css", "trial.css")),
        js="\n".join((VIEWS / f).read_text(encoding="utf-8") for f in ("gallery.js", "trial.js")),
        trial=(VIEWS / "trial.html").read_text(encoding="utf-8"),
        edition="Arsip eksperimen · 20 Desember 2026" if archive else "Hasil lokal",
        options="".join(options), panels="".join(panels), groups="".join(groups),
        votes=survey(report), decisions=decisions(), prefix=prefix,
        plot=plot, datasets=data_tables(out, metrics, timing, prefix, names),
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
