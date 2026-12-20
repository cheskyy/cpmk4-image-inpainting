from pathlib import Path
import numpy as np
import cv2 as cv
import onnxruntime as ort
from PIL import Image, ImageOps
import pillow_heif

pillow_heif.register_heif_opener()
ROOT = Path(__file__).resolve().parents[1]
METHODS = ("telea", "lama", "migan")
SEED = 1010


def read(path):
    with Image.open(path) as im:
        return np.array(
            ImageOps.fit(
                ImageOps.exif_transpose(im).convert("RGB"),
                (512, 512),
                method=Image.Resampling.LANCZOS,
            )
        )


def square(percent):
    side = round(512 * np.sqrt(percent / 100))
    lo = (512 - side) // 2
    m = np.zeros((512, 512), np.uint8)
    m[lo : lo + side, lo : lo + side] = 255
    return m


class Engine:
    def __init__(self):
        ort.disable_telemetry_events()
        ort.set_seed(SEED)
        options = ort.SessionOptions()
        options.intra_op_num_threads = 4
        options.add_session_config_entry("session.intra_op.allow_spinning", "0")
        self.models = {
            name: ort.InferenceSession(
                str(ROOT / "models" / (name + ".onnx")),
                options,
                providers=["CPUExecutionProvider"],
            )
            for name in METHODS[1:]
        }

    def predict(self, name, image, m, radius=3):
        src = image.copy()
        src[m > 0] = 0
        if name == "telea":
            return cv.inpaint(src, m, radius, cv.INPAINT_TELEA)
        x = np.ascontiguousarray(src.transpose(2, 0, 1)[None])
        mask = m[None, None]
        if name == "lama":
            x = x.astype("float32") / 255
            mask = mask.astype("float32") / 255
        else:
            mask = 255 - mask
        y = (
            self.models[name]
            .run(None, {"image": x, "mask": mask})[0][0]
            .transpose(1, 2, 0)
        )
        if not np.isfinite(y).all():
            raise ValueError("Output tidak valid")
        return np.where(m[:, :, None] > 0, y.clip(0, 255).astype("uint8"), src)
