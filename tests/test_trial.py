"""Periksa jalur foto baru tanpa mengubah hasil eksperimen."""

import unittest
from io import BytesIO

import numpy as np
from PIL import Image

from src.engine import ROOT, read, square
from uji_foto import decode, public_files, settings


class TestTrial(unittest.TestCase):
    def test_center_matches_notebook(self):
        for area, offset in ((10, 175), (25, 128), (40, 94)):
            mask, radius = settings(f"percent={area}&radius=3&x={offset}&y={offset}")
            np.testing.assert_array_equal(mask, square(area))
            self.assertEqual(radius, 3)

    def test_moved_mask_and_limits(self):
        mask, radius = settings("percent=25&radius=9&x=256&y=0")
        self.assertTrue(np.all(mask[:256, 256:] == 255))
        self.assertEqual(np.count_nonzero(mask), 256 * 256)
        self.assertEqual(radius, 9)
        for args in ("", "percent=40&radius=1&x=189&y=0",
                     "percent=10&radius=0&x=0&y=0", "percent=30&radius=3&x=0&y=0"):
            with self.assertRaises(ValueError):
                settings(args)

    def test_new_photo(self):
        data = BytesIO()
        Image.new("RGB", (740, 500), "teal").save(data, "JPEG")
        prepared = decode(data.getvalue())
        np.testing.assert_array_equal(prepared, read(BytesIO(data.getvalue())))
        self.assertEqual(prepared.shape, (512, 512, 3))
        with self.assertRaises(ValueError):
            decode(b"invalid image")

    def test_only_gallery_files_are_linked(self):
        files = public_files()
        self.assertIn("/laporan/index.html", files)
        self.assertIn("/laporan/galeri/01_25.jpg", files)
        for path in files.values():
            self.assertFalse(path.is_relative_to(ROOT / "data"))
            self.assertFalse(path.is_relative_to(ROOT / "models"))
            self.assertNotIn("kunci_privat", path.name)
        for path in (ROOT / "laporan/index.html", ROOT / "results/index.html"):
            if path.exists():
                html = path.read_text(encoding="utf-8")
                for element in ("upload", "mask-preview", "run", "live-scores"):
                    self.assertEqual(html.count(f'id="{element}"'), 1)
