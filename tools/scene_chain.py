"""Compounded artefacts, computed with spectramr_io itself (needs spectramr_io):  python tools/scene_chain.py"""

from functools import lru_cache

import numpy as np
from gifkit import CYAN, FILM, GREY, LINE, MIN, ORANGE, RED, VIOLET, WELL, WHITE, YELLOW, main, mix, ramp
from pictures import SLICE
from spectramr_io.degradation_chain import ChainLink, DegradationChain

LINKS = [
    ("bias", 0.45, "coil shading", YELLOW), ("susceptibility", 0.45, "signal loss near air", CYAN),
    ("emi", 0.35, "radio interference", VIOLET), ("respiratory_motion", 0.12, "breathing", ORANGE), ("complex_gaussian", 0.75, "noise", RED),
]
CLEAN = (SLICE / 255).astype(np.complex64)[None, None]
EACH = 1.7


@lru_cache(None)
def picture(thetas):
    if not thetas:
        return SLICE.astype(np.uint8)
    chain = DegradationChain([ChainLink(name, theta) for (name, *_), theta in zip(LINKS, thetas, strict=False)])
    return np.clip(chain.apply(CLEAN, seed=11)[0, 0] * 255, 0, 255).astype(np.uint8)


def degradation_chain(c, t):
    k = min(int(t / EACH), len(LINKS))
    q = ramp(t / EACH - k, 0.1, 0.6)
    thetas = [link[1] for link in LINKS[:k]]
    if k < len(LINKS) and q > 0:
        thetas.append(round(LINKS[k][1] * round(q * 12) / 12, 4))
    c.image(28, 22, 340, 340, picture(tuple(v for v in thetas)))
    for i, (name, theta, what, col) in enumerate(LINKS):
        y = 22 + i * 69
        now = theta if i < k else theta * round(q * 12) / 12 if i == k else 0
        on = i < k or (i == k and q > 0)
        c.rect(388, y, 304, 62, mix(WELL, col, 0.25 if on else 0), 6)
        c.mono(402, y + 25, name, MIN, col if on else GREY, 600)
        c.text(402, y + 49, what, MIN, WHITE if on else mix(FILM, GREY, 0.7))
        c.rect(602, y + 38, 78, 10, LINE, 3)
        c.rect(602, y + 38, 78 * now, 10, col, 3)


SAYS = ["The coil sees one side better", "Air cavities bend the field", "A radio signal leaks in", "The patient breathes", "The receiver adds noise"]
SCENES = {"degradation_chain": (degradation_chain, {
    "seconds": EACH * len(LINKS) + 0.1, "hold": 3, "fps": 12.5, "scale": 1.75, "colors": 220,
    "says": [(i * EACH, s) for i, s in enumerate(SAYS)] + [(EACH * len(LINKS), "Same seed, same image, every time")]})}
if __name__ == "__main__":
    main(SCENES, [])
