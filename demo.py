"""Single image demo with a binary mask. White = hole."""

import argparse
import numpy as np
from PIL import Image, ImageOps
from src.engine import Engine, ROOT, METHODS, square
from time import perf_counter


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--image", required=True)
    arg = parser.add_mutually_exclusive_group(required=True)
    arg.add_argument("--mask")
    arg.add_argument("--percent", type=int, choices=(10, 25, 40))
    parser.add_argument("--radius", type=float, default=3)
    a = parser.parse_args()
    if not 0 < a.radius <= 100:
        parser.error("Gunakan radius 0 < r <= 100")
    with Image.open(a.image) as raw:
        original = ImageOps.exif_transpose(raw).convert("RGB")
    if a.mask:
        with Image.open(a.mask) as raw:
            m = ImageOps.exif_transpose(raw).convert("L")
        if m.size != original.size:
            parser.error("Dimensi mask harus sama dengan foto setelah orientasi")
        # Preserve the whole frame for an unseen, off-centre mask.
        image = np.array(
            ImageOps.pad(original, (512, 512), method=Image.Resampling.LANCZOS)
        )
        mask = (
            np.array(ImageOps.pad(m, (512, 512), method=Image.Resampling.NEAREST)) > 127
        ).astype("uint8") * 255
    else:
        image = np.array(
            ImageOps.fit(original, (512, 512), method=Image.Resampling.LANCZOS)
        )
        mask = square(a.percent)
    if not mask.any() or mask.all():
        parser.error("Perlu piksel putih dan hitam")
    folder = ROOT / "results/demo"
    folder.mkdir(exist_ok=True, parents=True)
    image[mask > 0] = 0
    engine = Engine()
    frames = [image]
    for method in METHODS:
        t = perf_counter()
        result = engine.predict(method, image, mask, a.radius)
        print(method, round(perf_counter() - t, 3), "detik")
        frames.append(result)
        Image.fromarray(result).save(folder / f"{method}.png")
    Image.fromarray(np.hstack(frames)).save(folder / "comparison.png")
    print(folder / "comparison.png")


if __name__ == "__main__":
    main()
