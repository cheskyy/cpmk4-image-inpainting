"""Build annotated grids and blind, reproducible comparisons."""

import random
import numpy as np
import cv2 as cv
from PIL import Image
from .engine import METHODS, SEED
from .evaluate import write_csv

# One question per photo. Include 25% texture and 40% structure cases.
PCTS = [10, 25, 25, 10, 40, 25, 10, 40, 40, 25]


def label(canvas, title, center, y, scale=0.9):
    font = cv.FONT_HERSHEY_SIMPLEX
    width = cv.getTextSize(title, font, scale, 2)[0][0]
    cv.putText(
        canvas,
        title,
        (center - width // 2, y),
        font,
        scale,
        (25, 45, 65),
        2,
        cv.LINE_AA,
    )


def load_frames(folder, photo, pct):
    return [
        np.asarray(Image.open(folder / f"{photo}_{pct}_{name}.png"))
        for name in ("input", *METHODS)
    ] + [np.asarray(Image.open(folder / f"{photo}_ref.png"))]


def comparison(frames, pct, labels):
    # Same window for every method. Cross the top edge of the hole.
    edge = (512 - round(512 * np.sqrt(pct / 100))) // 2
    y = edge - 64
    canvas = np.full((1090, 5 * 524, 3), 255, np.uint8)
    for i, (frame, title) in enumerate(zip(frames, labels)):
        x = 6 + i * 524
        label(canvas, title, x + 256, 39)
        canvas[52:564, x : x + 512] = frame
        canvas[574:1086, x : x + 512] = cv.resize(
            frame[y : y + 128, 192:320], (512, 512), interpolation=cv.INTER_CUBIC
        )
        cv.rectangle(
            canvas, (x + 192, 52 + y), (x + 319, 52 + y + 127), (255, 193, 19), 3
        )
    return Image.fromarray(canvas)


def blind(frames, order, pct):
    # Two columns for phone screens, no names or metadata.
    width = 440
    canvas = np.full((1470, 920, 3), 248, np.uint8)
    label(canvas, "Foto", 235, 38)
    label(canvas, "Detail tengah", 685, 38)
    side = round(512 * np.sqrt(pct / 100)) + 48
    start = (512 - side) // 2
    for i, method in enumerate(order):
        frame = frames[1 + METHODS.index(method)]
        top = 53 + i * 472
        canvas[top : top + width, 15:455] = cv.resize(
            frame, (width, width), interpolation=cv.INTER_AREA
        )
        crop = frame[start : start + side, start : start + side]
        canvas[top : top + width, 465:905] = cv.resize(
            crop, (width, width), interpolation=cv.INTER_CUBIC
        )
        cv.rectangle(canvas, (15, top), (74, top + 59), (13, 45, 69), -1)
        cv.putText(
            canvas,
            "ABC"[i],
            (31, top + 43),
            cv.FONT_HERSHEY_SIMPLEX,
            1.15,
            (255, 255, 255),
            3,
            cv.LINE_AA,
        )
    return Image.fromarray(canvas)


def make_grids(out):
    folder = out / "images"
    grids = out / "grids"
    survey = out / "survey"
    public = survey / "google_forms"
    grids.mkdir(exist_ok=True)
    public.mkdir(exist_ok=True, parents=True)
    rng = random.Random(SEED)
    key = []
    for i, selected in enumerate(PCTS, 1):
        photo = f"{i:02}"
        for pct in (10, 25, 40):
            frames = load_frames(folder, photo, pct)
            comparison(frames, pct, ["Input", "Telea", "LaMa", "MI-GAN", "Acuan"]).save(
                grids / f"{photo}_{pct}.jpg", quality=96
            )
            if pct == selected:
                order = rng.sample(METHODS, 3)
                blind(frames, order, pct).save(
                    public / f"Q{photo}.jpg", quality=96, subsampling=0
                )
                key.append(
                    dict(
                        question="Q" + photo,
                        photo=photo,
                        percent=pct,
                        **dict(zip("ABC", order)),
                    )
                )
    write_csv(survey / "kunci_privat.csv", key)
    # Only the ten anonymised JPEGs belong in the respondent-facing bundle.
    from zipfile import ZipFile

    with ZipFile(survey / "gambar_google_forms.zip", "w") as z:
        for row in key:
            name = row["question"] + ".jpg"
            z.write(public / name, name)
