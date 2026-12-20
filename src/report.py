"""Local HTML index. Preserve numerical results without drafting the student's analysis."""

import csv
from html import escape
from .engine import ROOT


def table(rows):
    keys = [
        "psnr_mask",
        "ssim_mask",
        "lpips_mask",
        "psnr_full",
        "ssim_full",
        "lpips_full",
        "median_s",
    ]
    names = {"telea": "Telea", "lama": "LaMa", "migan": "MI-GAN"}
    body = []
    for r in rows:
        cells = "".join(f"<td>{float(r[k]):.4f}</td>" for k in keys)
        body.append(
            f"<tr><td>{r['percent']}%</td><td>{names[r['method']]}</td>{cells}</tr>"
        )
    return (
        """<div class="scroll"><table><thead><tr><th rowspan="2">Luas</th><th rowspan="2">Metode</th>
    <th colspan="3">Di dalam mask</th><th colspan="3">Seluruh citra</th><th rowspan="2">Detik</th></tr>
    <tr><th>PSNR ↑</th><th>SSIM ↑</th><th>LPIPS ↓</th><th>PSNR ↑</th><th>SSIM ↑</th><th>LPIPS ↓</th></tr>
    </thead><tbody>"""
        + "".join(body)
        + "</tbody></table></div>"
    )


def build(out):
    with (out / "metrics/summary.csv").open() as f:
        summary = list(csv.DictReader(f))
    with (out / "metrics/main.csv").open() as f:
        main = list(csv.DictReader(f))
    html = [
        """<!doctype html><html lang="id"><meta charset="utf-8">
    <meta name="viewport" content="width=device-width,initial-scale=1">
    <title>Visi Komputer · Hasil inpainting</title>
    <style>
    *{box-sizing:border-box}body{font:16px/1.5 system-ui;color:#172c40;background:#f8fafb;margin:0}
    main{max-width:1180px;margin:auto;padding:4vw 3vw}h1{font-size:clamp(2rem,5vw,3.8rem);line-height:1.06;letter-spacing:-.045em;margin:.3em 0}
    h2{margin:2em 0 .6em;letter-spacing:-.03em}b,a{color:#036c67}a{font-weight:600;text-underline-offset:.2em}
    table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums;background:white;font-size:.91rem}
    .scroll{overflow:auto;margin:1rem 0}th,td{padding:.6rem .8rem;white-space:nowrap;border-bottom:1px solid #dde5eb}
    th{background:#173956;color:white;text-align:center;font-size:.87rem}td{text-align:right}td:nth-child(2){text-align:left;font-weight:600}
    tr:nth-child(3n+1) td{border-top:2px solid #aebfce}td:nth-child(3),td:nth-child(4),td:nth-child(5){background:#eaf5f4}
    img{width:100%;display:block}summary{cursor:pointer;padding:1rem;font-size:1.05rem;font-weight:650}
    details{border-top:1px solid #becdd9;background:white}details[open]{padding-bottom:1rem}details[open] summary{background:#eaf5f4}
    p{max-width:78ch}nav{display:flex;gap:1.4rem;flex-wrap:wrap;margin:1.5rem 0}
    @media print{details:not([open]){display:none}table{font-size:9pt}th,td{padding:3pt;color:black}}
    </style><main><b>VISI KOMPUTER &nbsp; / &nbsp; CPMK 4</b>
    <h1>Perbandingan inpainting</h1>
    <p>10 foto · 3 ukuran mask · 90 rekonstruksi utama · 512 × 512 piksel</p>
    <nav><a href="#galeri">Lihat tiap foto</a><a href="#radius">Ablation Telea</a>
    <a href="metrics/main.csv">CSV pengukuran</a><a href="timing.csv">Waktu mentah</a></nav>
    <h2>Ringkasan pengukuran</h2>
    <p>Setiap foto memiliki bobot sama. Waktu adalah median detik per foto setelah pemanasan. Panah menunjukkan arah nilai yang lebih dekat dengan acuan. Geser tabel ke samping pada layar kecil.</p>"""
    ]
    html.append(table([r for r in summary if r["group"] == "semua"]))
    for group in ["tekstur", "struktur"]:
        html.append(
            f"<details><summary>Kelompok {group} · 3 foto</summary>"
            + table([r for r in summary if r["group"] == group])
            + "</details>"
        )
    html.append("""<h2 id="galeri">Foto dan detail batas mask</h2>
    <p>Buka satu foto untuk melihat tiga ukuran. Kotak kuning menandai potongan 128 × 128 yang diperbesar empat kali di bawahnya. Klik gambar untuk ukuran penuh.</p>""")
    for src in sorted((ROOT / "data/raw/01_asli").glob("*.heic")):
        ident = src.stem[:2]
        title = escape(src.stem[3:].replace("_", " ").capitalize())
        html.append(f"<details><summary>{ident} &nbsp; {title}</summary>")
        for pct in (10, 25, 40):
            path = f"grids/{ident}_{pct}.jpg"
            html.append(
                f'<h3>Mask {pct}%</h3><a href="{path}"><img loading="lazy" src="{path}" alt="{title}, mask {pct}%"></a>'
            )
            html.append(
                table(
                    [
                        r
                        for r in main
                        if r["photo"] == ident and int(r["percent"]) == pct
                    ]
                )
            )
        html.append("</details>")
    html.append("""<h2 id="radius">Ablation Telea</h2>
    <p>Radius 1, 3, 5, 7, dan 9 piksel pada mask 25%. <a href="metrics/ablation.csv">CSV per foto</a></p>
    <img src="plots/ablation.png" alt="Grafik tiga metrik terhadap radius Telea">
    <p><a href="#">Kembali ke atas</a></p></main></html>""")
    (out / "index.html").write_text("".join(html), encoding="utf8")
