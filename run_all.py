"""Reproduce the entire experiment or refresh reports on a completed run."""

import argparse
from src.engine import ROOT, SEED
from src.generate import generate
import random
import numpy as np


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--reports-only",
        action="store_true",
        help="Pakai hasil inferensi lengkap sebelumnya",
    )
    args = parser.parse_args()
    out = ROOT / "results"
    random.seed(SEED)
    np.random.seed(SEED)
    if not args.reports_only:
        generate(out)
    from src.grids import make_grids
    from src.evaluate import evaluate

    print("Menyiapkan grid dan bahan survei...", flush=True)
    make_grids(out)
    print("Mengukur PSNR, SSIM dan LPIPS...", flush=True)
    evaluate(out)
    from src.report import build

    build(out)
    print("Hasil tersimpan di", out)


if __name__ == "__main__":
    main()
