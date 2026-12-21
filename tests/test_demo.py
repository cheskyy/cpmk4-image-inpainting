import tempfile
import unittest
from pathlib import Path

import numpy as np
from PIL import Image

from demo import prepare_input
from src.engine import square


class TestDemo(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.photo = Path(tmp.name) / "photo.png"
        self.mask = Path(tmp.name) / "mask.png"
        Image.new("RGB", (256, 128), "white").save(self.photo)

    def test_alignment_and_inverted_mask(self):
        mask = np.zeros((128, 256), np.uint8)
        mask[8:24, 208:240] = 1
        Image.fromarray(mask).save(self.mask)
        photo, actual = prepare_input(self.photo, self.mask)
        self.assertEqual(photo.shape, (512, 512, 3))
        expected = np.zeros((512, 512), np.uint8)
        expected[144:176, 416:480] = 255
        np.testing.assert_array_equal(actual, expected)
        Image.fromarray(255 - 255 * mask).save(self.mask)
        _, inverted = prepare_input(self.photo, self.mask, invert=True)
        np.testing.assert_array_equal(inverted, expected)

    def test_invalid_mask(self):
        for size, value in [((256, 128), 255), ((256, 128), 0), ((32, 32), 0)]:
            Image.new("L", size, value).save(self.mask)
            with self.assertRaises(ValueError):
                prepare_input(self.photo, self.mask)

    def test_square(self):
        for p in (10, 25, 40):
            _, mask = prepare_input(self.photo, percent=p)
            np.testing.assert_array_equal(mask, square(p))
