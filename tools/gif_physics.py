"""Data consistency with spectraMR's own operators. Needs spectramr installed:

    python tools/gif_physics.py

The "estimate" is a blurred copy of the scan that stands in for a network output.
"""

import numpy as np
import torch
from gifkit import BLUE, GREEN, GREY, ORANGE, ROOT, WHITE, Canvas, mix, ramp, render
from PIL import Image, ImageFilter
from spectramr.infrastructure.physics.data_consistency import HardDataConsistency
from spectramr.infrastructure.physics.fft_ops import fft2c, ifft2c

scan = Image.open(ROOT / "assets/img/slice.png").convert("L")
N = scan.width
truth = torch.from_numpy(np.asarray(scan, np.float32) / 255).to(torch.complex64)[None, None]
rows = np.arange(N)
measured = (rows % 4 == 0) | (abs(rows - N // 2) < N * 0.04)
mask = torch.from_numpy(measured.astype(np.float32))[None, None, :, None].expand(1, 1, N, N)
kspace = fft2c(truth) * mask
zero_filled = ifft2c(kspace)
blurred = np.asarray(scan.filter(ImageFilter.GaussianBlur(2.2)), np.float32) / 255
estimate = torch.from_numpy(blurred).to(torch.complex64)[None, None]
result = HardDataConsistency().eval()(estimate, kspace_obs=kspace, mask=mask, is_kspace_domain=False)


def psnr(x):
    return 10 * np.log10(1 / float(((x.abs() - truth.abs()) ** 2).mean()))


def gray(x):
    return np.clip(x[0, 0].abs().numpy() * 255, 0, 255).astype(np.uint8)


VIEW = slice(N // 2 - 48, N // 2 + 48)  # the centre of k-space, where single lines stay visible
ROWS = rows[VIEW]
SCALE = np.log1p(200 * fft2c(truth).abs().numpy()).max()


def tint(k, col):
    a = np.clip(np.log1p(200 * k[0, 0, VIEW, VIEW].abs().numpy()) / SCALE, 0, 1)[..., None]
    rgb = np.array([int(col[i : i + 2], 16) for i in (1, 3, 5)], np.float32)
    return (a**0.75 * np.minimum(255, rgb * 1.25)).astype(np.uint8)


KM, KE = tint(kspace, BLUE), tint(fft2c(estimate), ORANGE)
IM = [gray(zero_filled), gray(estimate), gray(result)]
DB = [psnr(zero_filled), psnr(estimate), psnr(result)]
print("PSNR zero-filled %.1f, estimate %.1f, after data consistency %.1f dB" % tuple(DB))
P, X, Y1, Y2 = 160, (110, 408, 706), 112, 304
M = 96


def draw(t):
    c = Canvas("The scan has the last word", "Data consistency puts the measured lines back after every estimate, so the network cannot overwrite them.")
    seen = int(ramp(t, 0.3, 1.8) * M)
    k1 = np.where((np.arange(M) < seen)[:, None, None], KM, 0).astype(np.uint8)
    a2, move, done = ramp(t, 2.5, 0.8), ramp(t, 4.0, 2.2), ramp(t, 6.4, 0.7)
    heads = ("1. Measured", "2. Estimate", "3. Combined")
    cols = (BLUE, ORANGE, GREEN)
    on = (1, a2, ramp(t, 3.8, 0.4))
    for x, h, col, o in zip(X, heads, cols, on):
        c.text(x, 88, h, 15, mix("#111111", col, o), bold=True)
    c.image(X[0], Y1, P, P, k1, BLUE, smooth=False)
    c.image(X[1], Y1, P, P, (KE * a2).astype(np.uint8), mix("#222222", ORANGE, a2), smooth=False)
    front = int(move * M)
    k3 = np.where(measured[VIEW][:, None, None], KM, KE)
    k3 = np.where((np.arange(M) < front)[:, None, None], k3, 0).astype(np.uint8)
    c.image(X[2], Y1, P, P, k3, mix("#222222", GREEN, on[2]), smooth=False)
    if 0 < move < 1:
        y = Y1 + P * move
        c.arrow([(X[1] + P + 8, y), (X[2] - 8, y)], ORANGE, 2)
        mid = Y1 + P + 15
        c.arrow([(X[0] + P / 2, Y1 + P + 3), (X[0] + P / 2, mid), (X[2] + P / 2, mid), (X[2] + P / 2, Y1 + P + 4)], BLUE, 2)
    vis = (ramp(t, 2.0, 0.4), a2, done)
    for x, im, db, v, name in zip(X, IM, DB, vis, ("measured lines only", "stand-in: a blurred copy", "after data consistency")):
        c.image(x, Y2, P, P, (im * v).astype(np.uint8), mix("#222222", WHITE, 0.5 * v))
        c.text(x, Y2 + P + 26, f"{db:.1f} dB", 15, mix("#111111", WHITE, v), bold=True)
        c.text(x, Y2 + P + 7, name, 12, mix("#111111", GREY, v))
    c.text(30, Y1 + P / 2 - 8, "k-space", 13, GREY, anchor="lm")
    c.text(30, Y1 + P / 2 + 9, "(centre)", 11, GREY, anchor="lm")
    c.text(30, Y2 + P / 2, "image", 13, GREY, anchor="lm")
    return c


if __name__ == "__main__":
    render("data_consistency", draw, 7.4, 3, 7.4, colors=256)
