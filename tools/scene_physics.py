"""Data consistency with spectraMR's own operators (needs spectramr installed):  python tools/scene_physics.py

The "estimate" is a blurred copy of the scan. It stands in for a network output.
"""

import numpy as np
import torch
from gifkit import BLUE, FILM, GREEN, GREY, MIN, ORANGE, ROOT, WHITE, main, mix, ramp
from PIL import Image, ImageFilter
from spectramr.infrastructure.physics.data_consistency import HardDataConsistency
from spectramr.infrastructure.physics.fft_ops import fft2c, ifft2c

scan = Image.open(ROOT / "assets/img/slice.png").convert("L")
N = scan.width
M = 80  # the centre of k-space that is shown, so that single lines stay visible
VIEW = slice(N // 2 - M // 2, N // 2 + M // 2)
truth = torch.from_numpy(np.asarray(scan, np.float32) / 255).to(torch.complex64)[None, None]
rows = np.arange(N)
measured = (rows % 4 == 0) | (abs(rows - N // 2) < N * 0.04)
mask = torch.from_numpy(measured.astype(np.float32))[None, None, :, None].expand(1, 1, N, N)
kspace = fft2c(truth) * mask
blurred = np.asarray(scan.filter(ImageFilter.GaussianBlur(2.2)), np.float32) / 255
estimate = torch.from_numpy(blurred).to(torch.complex64)[None, None]
result = HardDataConsistency().eval()(estimate, kspace_obs=kspace, mask=mask, is_kspace_domain=False)
images = (ifft2c(kspace), estimate, result)
PSNR = [10 * np.log10(1 / float(((x.abs() - truth.abs()) ** 2).mean())) for x in images]
GRAY = [np.clip(x[0, 0].abs().numpy() * 255, 0, 255).astype(np.uint8) for x in images]
TOP = np.log1p(200 * fft2c(truth).abs().numpy()).max()


def tint(k, col):
    a = np.clip(np.log1p(200 * k[0, 0, VIEW, VIEW].abs().numpy()) / TOP, 0, 1)[..., None] ** 0.8
    rgb = np.array([int(col[i : i + 2], 16) for i in (1, 3, 5)], np.float32)
    return np.clip(a * rgb * 1.35, 0, 255).astype(np.uint8)


KM, KE = tint(kspace, BLUE), tint(fft2c(estimate), ORANGE)


def data_consistency(c, t):
    lines = np.arange(M)[:, None, None]
    k1 = np.where(lines < M * (0.35 + 0.65 * ramp(t, 0.2, 1.6)), KM, 0).astype(np.uint8)
    est, move, done = ramp(t, 2.2, 0.8), ramp(t, 4.0, 2.2), ramp(t, 6.4, 0.6)
    k3 = np.where(lines < M * move, np.where(measured[VIEW][:, None, None], KM, KE), 0).astype(np.uint8)
    show = (ramp(t, 1.7, 0.4), est, done)
    for i, (name, col, k, on) in enumerate((("Measured", BLUE, k1, 1), ("Estimate", ORANGE, KE, est), ("Combined", GREEN, k3, ramp(t, 3.7, 0.4)))):
        x = 28 + i * 228
        c.head(x, 44, name, 24, mix(FILM, col, on))
        c.rect(x, 56, 150, 150, "#000000")
        c.rect(x, 212, 150, 150, "#000000")
        c.image(x, 56, 150, 150, k, alpha=on, smooth=False)
        c.image(x, 212, 150, 150, GRAY[i], alpha=show[i])
        c.head(x + 158, 338, f"{PSNR[i]:.1f}", 26, mix(FILM, WHITE, show[i]))
        c.text(x + 158, 360, "dB", MIN, mix(FILM, GREY, show[i]))
    if 0 < move < 1:
        c.arrow([(412, 56 + 150 * move), (478, 56 + 150 * move)], ORANGE, 4, 13)


SCENES = {"data_consistency": (data_consistency, {"seconds": 7.2, "hold": 3, "colors": 200, "fps": 15, "says": [
    (0, "The scanner measures some lines"), (2.1, "A network estimates the rest"),
    (3.9, "Measured lines always win"), (6.3, "Better than either one alone")]})}
if __name__ == "__main__":
    print("PSNR", PSNR)
    main(SCENES, [])
