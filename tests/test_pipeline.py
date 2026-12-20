import unittest, tempfile, csv
from pathlib import Path
import numpy as np
from src.engine import square, ROOT, METHODS, Engine
from count_votes import count


class TestPipeline(unittest.TestCase):
    def test_masks(self):
        for p, side in [(10, 162), (25, 256), (40, 324)]:
            m = square(p)
            self.assertEqual(np.count_nonzero(m), side**2)
            self.assertTrue(np.array_equal(m, m[::-1, ::-1]))

    def test_source(self):
        for sub in ["01_asli", "02_5054241010"]:
            items = sorted((ROOT / "data/raw" / sub).glob("*.heic"))
            self.assertEqual(
                [p.name[:2] for p in items], [f"{i:02}" for i in range(1, 11)]
            )

    def test_votes(self):
        with tempfile.TemporaryDirectory() as tmp:
            a, b = Path(tmp) / "key.csv", Path(tmp) / "response.csv"
            headers = [f"Q{i:02}" for i in range(1, 11)]
            with a.open("w") as f:
                w = csv.writer(f)
                w.writerow(["question", "A", "B", "C"])
                for q in headers:
                    w.writerow([q, *METHODS])
            b.write_text(",".join(headers) + "\n" + ",".join("ABCABCABCA") + "\n")
            n, result = count(b, a)
            self.assertEqual(n, 1)
            self.assertEqual(result["Q02"]["lama"], 1)
            with b.open("a") as f:
                f.write("X\n")
            self.assertRaises(ValueError, count, b, a)

    def test_no_leak(self):
        m = square(25)
        a = np.full((512, 512, 3), 127, np.uint8)
        b = a.copy()
        b[m > 0] = 255
        engine = Engine.__new__(Engine)
        self.assertTrue(
            np.array_equal(engine.predict("telea", a, m), engine.predict("telea", b, m))
        )

    def test_quality(self):
        from src.quality import scores, load_model

        im = np.full((512, 512, 3), 128, np.uint8)
        model = load_model()
        v = scores(model, im, im, square(25))
        self.assertEqual(v["lpips_mask"], 0)
        self.assertAlmostEqual(v["ssim_full"], 1)
        self.assertTrue(np.isinf(v["psnr_mask"]))
        other = im.copy()
        other[square(25) > 0] = 127
        v = scores(model, im, other, square(25))
        self.assertAlmostEqual(v["psnr_mask"], 20 * np.log10(255))
        self.assertGreater(v["lpips_full"], 0)
