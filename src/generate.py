import csv, time, statistics, subprocess
from PIL import Image
from .engine import ROOT, read, square, Engine, METHODS
import numpy as np


def generate(out):
    subprocess.run(["shasum", "-a", "256", "-c", "data.sha256"], cwd=ROOT, check=True)
    subprocess.run(["shasum", "-a", "256", "-c", "checksums.txt"], cwd=ROOT, check=True)
    photos = sorted((ROOT / "data/raw/01_asli").glob("*.heic"))
    if len(photos) != 10:
        raise ValueError("Periksa 10 foto asli")
    engine = Engine()
    folder = out / "images"
    folder.mkdir(exist_ok=True, parents=True)
    with (out / "timing.csv").open("w") as file:
        writer = csv.writer(file)
        writer.writerow(
            [
                "photo",
                "percent",
                "actual_percent",
                "method",
                "radius",
                "median_s",
                *[f"t{i}_s" for i in range(1, 6)],
            ]
        )
        for photo in photos:
            im = read(photo)
            ident = photo.stem[:2]
            Image.fromarray(im).save(folder / f"{ident}_ref.png")
            for percent in [25, 40, 10]:
                prefix = f"{ident}_{percent}"
                mask = square(percent)
                damaged = im.copy()
                damaged[mask > 0] = 0
                Image.fromarray(damaged).save(folder / f"{prefix}_input.png")
                Image.fromarray(mask).save(folder / f"mask_{percent}.png")
                configs = [(n, 3 if n == "telea" else 0) for n in METHODS]
                if percent == 25:
                    configs.extend(("telea", r) for r in [1, 5, 7, 9])
                for name, radius in configs:
                    timings = []
                    for iteration in range(6):
                        t = time.perf_counter()
                        result = engine.predict(name, damaged, mask, radius)
                        timings.append(time.perf_counter() - t)
                        if iteration == 0:
                            sample = result
                    if not np.array_equal(sample[mask == 0], im[mask == 0]):
                        raise ValueError(prefix)
                    key = name if radius in [0, 3] else name + str(radius)
                    Image.fromarray(sample).save(folder / f"{prefix}_{key}.png")
                    writer.writerow(
                        [
                            ident,
                            percent,
                            (mask > 0).mean() * 100,
                            name,
                            radius,
                            statistics.median(timings[1:]),
                            *timings[1:],
                        ]
                    )
                    file.flush()
                print(prefix, "selesai", flush=True)


if __name__ == "__main__":
    generate(ROOT / "results")
