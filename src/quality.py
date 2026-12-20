import os
import numpy as np
from skimage.metrics import structural_similarity
from .engine import ROOT

os.environ["TORCH_HOME"] = str(ROOT / "models/torch")
import torch
import lpips


def load_model():
    torch.set_num_threads(2)
    # Only the pinned LPIPS package's legacy calibration file is allowed.
    from pathlib import Path
    from hashlib import sha256
    from io import BytesIO

    weights = (Path(lpips.__file__).parent / "weights/v0.1/squeeze.pth").read_bytes()
    if (
        sha256(weights).hexdigest()
        != "4a5350f23600cb79923ce65bb07cbf57dca461329894153e05a1346bd531cf76"
    ):
        raise ValueError("Kalibrasi LPIPS berbeda dari versi 0.1.4")
    net = lpips.LPIPS(
        net="squeeze", version="0.1", spatial=True, pretrained=False, verbose=False
    )
    params = torch.load(BytesIO(weights), map_location="cpu", weights_only=False)
    if set(params) != {f"lin{i}.model.1.weight" for i in range(7)}:
        raise ValueError("Invalid LPIPS layers")
    net.load_state_dict(params, strict=False)
    return net.eval()


@torch.inference_mode()
def scores(model, ref, pred, mask):
    # Preserve the real neighbourhood of each pixel at the mask boundary.
    err = np.square(ref.astype(np.float64) - pred).mean(axis=2)
    _, ssim = structural_similarity(
        ref,
        pred,
        channel_axis=2,
        full=True,
        data_range=255,
        gaussian_weights=True,
        sigma=1.5,
        use_sample_covariance=False,
    )

    def tensor(x):
        return torch.tensor(x).permute(2, 0, 1)[None].float() / 127.5 - 1

    perceptual = model(tensor(ref), tensor(pred))[0, 0].numpy()
    result = {}
    for region, idx in [("full", np.ones(mask.shape, bool)), ("mask", mask > 0)]:
        mse = err[idx].mean()
        result["psnr_" + region] = 10 * np.log10(255**2 / mse) if mse else float("inf")
        result["ssim_" + region] = ssim[idx].mean()
        result["lpips_" + region] = float(perceptual[idx].mean())
    return result


if __name__ == "__main__":
    load_model()
