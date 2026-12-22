"""Validate a complete experiment when a report is present."""

import csv, math, re, statistics, unittest
from pathlib import Path
from urllib.parse import urlsplit
from PIL import Image
import numpy as np
from src.engine import ROOT, METHODS, square
from src.evaluate import METRICS

OUT = ROOT / "results"


def rows(name):
    with (OUT / name).open() as f:
        return list(csv.DictReader(f))


@unittest.skipUnless((OUT / "index.html").exists(), "Run python run_all.py first")
class TestOutputs(unittest.TestCase):
    def test_matrix(self):
        main = rows("metrics/main.csv")
        ablation = rows("metrics/ablation.csv")
        photos = [f"{i:02}" for i in range(1, 11)]
        self.assertEqual(len(main), 90)
        self.assertEqual(len(ablation), 50)
        self.assertEqual(
            {(r["photo"], int(r["percent"]), r["method"]) for r in main},
            {(p, k, m) for p in photos for k in [10, 25, 40] for m in METHODS},
        )
        self.assertEqual(
            {
                (r["photo"], int(r["radius"]))
                for r in ablation
                if r["percent"] == "25" and r["method"] == "telea"
            },
            {(p, r) for p in photos for r in [1, 3, 5, 7, 9]},
        )
        for r in main + ablation:
            self.assertTrue(all(math.isfinite(float(r[k])) for k in METRICS))
            self.assertGreater(float(r["median_s"]), 0)
        timings = rows("timing.csv")
        self.assertEqual(len(timings), 130)
        for r in timings:
            self.assertEqual(
                float(r["median_s"]),
                statistics.median(float(r[f"t{i}_s"]) for i in range(1, 6)),
            )

    def test_survey(self):
        key = rows("survey/kunci_privat.csv")
        self.assertEqual(len(key), 10)
        for r in key:
            self.assertEqual({r[k] for k in "ABC"}, set(METHODS))
            with Image.open(
                OUT / "survey/google_forms" / (r["question"] + ".jpg")
            ) as im:
                self.assertFalse(im.getexif())
                im.verify()

    def test_input_mask(self):
        for i in range(1, 11):
            ref = np.asarray(Image.open(OUT / f"images/{i:02}_ref.png"))
            for k in [10, 25, 40]:
                mask = square(k) > 0
                input_image = np.asarray(
                    Image.open(OUT / f"images/{i:02}_{k}_input.png")
                )
                self.assertFalse(input_image[mask].any())
                self.assertTrue(np.array_equal(input_image[~mask], ref[~mask]))

class TestGallery(unittest.TestCase):
    def check_page(self, folder, images):
        html = (folder / "index.html").read_text(encoding="utf-8")
        links = re.findall(r'(?:src|href)="([^"]+)"', html)
        anchors = set(re.findall(r'id="([^"]+)"', html))
        expected = {
            f"{images}/{i:02}_{pct}.jpg"
            for i in range(1, 11)
            for pct in (10, 25, 40)
        }
        self.assertEqual({link for link in links if link.startswith(images + "/")}, expected)
        for link in links:
            url = urlsplit(link)
            if url.path:
                self.assertTrue((folder / url.path).is_file(), link)
            else:
                self.assertIn(url.fragment, anchors)
        for image in expected:
            self.assertIn("foto-" + Path(image).stem.replace("_", "-"), anchors)
        self.assertEqual(html.count("<article "), 30)
        self.assertEqual(html.count("<li><b>H"), 5)

        # Setiap panel harus memuat seluruh baris dan kolom CSV yang bisa diunduh.
        datasets = html.split('<div class="dataset"')[1:]
        self.assertEqual(len(datasets), 6)
        for panel in datasets:
            link = re.search(r'<a href="([^"]+)" download>', panel)
            self.assertIsNotNone(link)
            with (folder / link.group(1)).open(encoding="utf-8", newline="") as stream:
                header, *data = csv.reader(stream)
            table = panel.split("</table>", 1)[0]
            self.assertEqual(table.count('<th scope="col">'), len(header))
            self.assertEqual(table.count('<th scope="row">'), len(data))
            self.assertEqual(table.count("<td>"), len(data) * (len(header) - 1))

    def test_archive(self):
        self.check_page(ROOT / "laporan", "galeri")

    @unittest.skipUnless((OUT / "index.html").exists(), "Run python run_all.py first")
    def test_local(self):
        self.check_page(OUT, "grids")
