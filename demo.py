"""Single image demo with a binary mask. White = hole."""

import argparse
from pathlib import Path
import numpy as np
from PIL import Image, ImageOps
from src.engine import Engine, ROOT, METHODS, square, read
from time import perf_counter


def prepare_input(photo, mask_path=None, percent=25, *, invert=False):
    """Use the experiment crop for practice or preserve the supplied mask's frame."""
    photo = Path(photo).expanduser()
    if not mask_path:
        if percent not in (10, 25, 40):
            raise ValueError("Pilih mask 10, 25, atau 40 persen.")
        return read(photo), square(percent)

    with Image.open(photo) as raw:
        original = ImageOps.exif_transpose(raw).convert("RGB")
    with Image.open(Path(mask_path).expanduser()) as raw:
        m = ImageOps.exif_transpose(raw).convert("L")
    if m.size != original.size:
        raise ValueError(f"Ukuran mask {m.size} dan foto {original.size} harus sama setelah orientasi EXIF.")

    # Accept both 0/1 masks and ordinary 0/255 masks. Keep padding outside the hole.
    binary = np.asarray(m) > (0 if m.getextrema()[1] == 1 else 127)
    if invert:
        binary = ~binary
    if not binary.any() or binary.all():
        raise ValueError("Mask harus memuat area yang diisi dan area yang dipertahankan.")
    m = Image.fromarray(binary.astype("uint8") * 255)
    image = np.array(ImageOps.pad(original, (512, 512), method=Image.Resampling.LANCZOS))
    mask = np.array(ImageOps.pad(m, (512, 512), method=Image.Resampling.NEAREST))
    if not mask.any() or mask.all():
        raise ValueError("Mask tidak valid setelah penyesuaian ke 512 piksel.")
    return image, mask


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--image", required=True)
    arg = parser.add_mutually_exclusive_group(required=True)
    arg.add_argument("--mask")
    arg.add_argument("--percent", type=int, choices=(10, 25, 40))
    parser.add_argument("--radius", type=float, default=3)
    parser.add_argument("--invert", action="store_true", help="Mask eksternal hitam menandai lubang")
    a = parser.parse_args()
    if a.invert and not a.mask:
        parser.error("--invert hanya untuk --mask")
    if not 0 < a.radius <= 100:
        parser.error("Gunakan radius 0 < r <= 100")
    try:
        image, mask = prepare_input(a.image, a.mask, a.percent, invert=a.invert)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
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
