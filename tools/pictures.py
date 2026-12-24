"""Pictures shared by the scenes: one M4Raw slice, its k-space, and crops of the spectramr_io animations."""

import os
from functools import lru_cache
from pathlib import Path

import numpy as np
from gifkit import ROOT
from PIL import Image

SOURCE = Path(os.environ.get("IO", ROOT.parent / "spectramr_io")) / "docs/images"
SLICE = np.asarray(Image.open(ROOT / "assets/img/slice.png").convert("L"), np.float32)
N = SLICE.shape[0]


def fft(x):
    return np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(x), norm="ortho"))


def ifft(k):
    return np.fft.fftshift(np.fft.ifft2(np.fft.ifftshift(k), norm="ortho"))


KSPACE = fft(SLICE)
_LOG = np.log1p(np.abs(KSPACE))


def to_gray(x):
    return np.clip(np.abs(x), 0, 255).astype(np.uint8)


def show_k(mask=None, color="#ffffff", half=48):
    """The centre of log k-space, tinted; `mask` hides samples that were not measured."""
    v = (_LOG / _LOG.max()) ** 1.1 * (1 if mask is None else mask)
    a, b = N // 2 - half, N // 2 + half
    rgb = np.array([int(color[i : i + 2], 16) for i in (1, 3, 5)], np.float32)
    return np.clip(v[a:b, a:b, None] * rgb * 1.35, 0, 255).astype(np.uint8)


def rows_mask(rows):
    m = np.zeros((N, N), np.float32)
    m[list(rows)] = 1
    return m


@lru_cache(4)
def _frames(name):
    im = Image.open(SOURCE / f"{name}.webp")
    out = []
    for i in range(im.n_frames):
        im.seek(i)
        im.load()
        out.append(im.convert("RGB"))
    return out


def crop(name, frame, box):
    """A picture out of one frame of a spectramr_io animation, in its 960 x 540 pixels."""
    return _frames(name)[frame].crop(tuple(round(v) for v in box))


def count(name):
    return len(_frames(name))


def subject(i):
    y = (118, 253, 388)[i]
    return crop("patch_queue", 0, (33, y + 3, 141, y + 111))
