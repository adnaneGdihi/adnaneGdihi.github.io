"""Scenes built from the scans in the spectramr_io animations:  python tools/scenes_scans.py [name ...]

The pictures and the dB values are the ones in spectramr_io/docs/images, made with the library from M4Raw scans.
Only the layout and the lettering are new. IO=/path/to/spectramr_io selects another checkout.
"""

import math
import sys

from gifkit import BLUE, CYAN, FILM, GREEN, GREY, LINE, MIN, ORANGE, VIOLET, WHITE, YELLOW, lerp, main, mix, ramp
from pictures import crop


def step_of(t, start, each, count):
    return max(0, min(count - 1, int((t - start) / each)))


# (name, column, row) in the ten families of the source
FAMILIES = [("lines", 0, 0), ("dense centre", 1, 0), ("random", 3, 0), ("Gaussian", 4, 0), ("Poisson disk", 0, 1),
            ("radial", 1, 1), ("golden angle", 2, 1), ("spiral", 3, 1)]
FEWER = [1.0, 2.2, 3.3, 4.5, 5.6, 6.8, 7.9, 9.1, 10.2, 11.4, 12.5, 13.7, 14.8, 16.0]


def acceleration_masks(c, t):
    k = step_of(t, 0.4, 0.45, 14)
    for i, (name, col, row) in enumerate(FAMILIES):
        x, y = 28 + (i % 4) * 168, 22 + (i // 4) * 174
        sx, sy = 30 + 181.5 * col, 104 + 227 * row
        c.text(x, y + 18, name, MIN, WHITE, 600)
        c.image(x, y + 28, 78, 138, crop("acceleration_masks", k, (sx + 2, sy + 12, sx + 83, sy + 162)), smooth=False)
        c.image(x + 82, y + 28, 78, 138, crop("acceleration_masks", k, (sx + 91, sy + 12, sx + 172, sy + 162)))
    return f"{FEWER[k]:.0f}"


# (name, page, column, row); each page of the source is 16 frames, severity rising over the first nine
ARTEFACTS = [("noise", 1, 1, 0), ("rigid motion", 0, 3, 1), ("Nyquist ghost", 0, 0, 0), ("fold-over", 0, 4, 0),
             ("susceptibility", 1, 4, 0), ("interference", 1, 1, 2), ("off-resonance", 1, 2, 2), ("B0 distortion", 1, 3, 2)]


def degradations(c, t):
    k = step_of(t, 0.8, 0.5, 9)
    for i, (name, page, col, row) in enumerate(ARTEFACTS):
        x, y = 28 + (i % 4) * 168, 22 + (i // 4) * 174
        sx, sy = 30 + 181.5 * col, 78 + 153 * row
        c.text(x, y + 18, name, MIN, WHITE, 600)
        c.image(x, y + 28, 160, 138, crop("degradations", page * 16 + k, (sx + 12, sy + 1, sx + 163, sy + 131)))
    c.rect(200, 390, 492, 16, LINE, 4)
    c.rect(200, 390, 492 * k / 8, 16, ORANGE, 4)


SPOKES = [3, 5, 8, 11, 15, 20, 26, 34, 44, 55, 70, 89, 115, 144, 185, 233]
GRID_DB = [19.4, 20.2, 21.1, 21.8, 23.0, 24.0, 25.2, 26.9, 28.1, 29.8, 31.1, 33.0, 34.3, 36.4, 37.7, 39.5]
WAVE_DB = [20.9, 21.9, 23.0, 23.9, 25.4, 26.8, 28.6, 30.5, 31.7, 33.3, 34.5, 36.3, 37.4, 39.2, 40.1, 41.1]


def radial(c, t):
    k = step_of(t, 0.3, 0.45, 16)
    n, old = SPOKES[k], SPOKES[k - 1] if k else 0
    c.head(28, 52, f"{n} spokes", 24, YELLOW)
    c.rect(28, 68, 212, 224, "#000000")
    for i in range(n):
        a = math.radians(i * 111.246117975)
        dx, dy = 104 * math.cos(a), 104 * math.sin(a)
        c.line([(134 - dx, 180 - dy), (134 + dx, 180 + dy)], YELLOW if i >= old and k < 15 else mix(FILM, BLUE, 0.7), 1.4)
    for x, sx, name, db, col in ((254, 335, "gridding", GRID_DB, ORANGE), (480, 638, "L1 wavelet", WAVE_DB, GREEN)):
        c.head(x, 52, name, 24, col)
        c.image(x, 68, 212, 224, crop("radial", k, (sx + 10, 95 + 3, sx + 274, 95 + 281)))
        c.head(x, 346, f"{db[k]:.1f} dB", 36)


SOLVERS = [("CG-SENSE", BLUE), ("L1 wavelet", GREEN), ("Total variation", ORANGE), ("Condat-Vũ TV", VIOLET)]
ITERATIONS = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 16, 20, 24]
SOLVER_DB = [
    [27.6, 27.2, 29.7, 30.0, 29.9, 29.7, 29.6, 29.5, 29.4, 29.3, 29.3, 29.3, 29.3, 29.3, 29.3, 29.3, 29.3],
    [27.6, 29.5, 30.4, 31.0, 31.3, 31.6, 31.7, 31.8, 31.7, 31.7, 31.7, 31.6, 31.5, 31.4, 31.2, 31.0, 30.8],
    [27.6, 31.0, 32.2, 32.6, 32.7, 32.7, 32.6, 32.6, 32.5, 32.5, 32.5, 32.4, 32.4, 32.4, 32.4, 32.4, 32.4],
    [27.6, 22.1, 27.7, 29.6, 30.4, 30.9, 31.3, 31.6, 31.8, 31.9, 32.1, 32.2, 32.3, 32.4, 32.5, 32.6, 32.7],
]


def reconstruction(c, t):
    k = step_of(t, 1.0, 0.45, 17)
    for i, (name, col) in enumerate(SOLVERS):
        x, sx = 28 + i * 168, 30 + 227.7 * i
        c.text(x, 40, name, MIN, col, 650)
        c.image(x, 50, 160, 144, crop("reconstruction", k, (sx + 3, 91 + 8, sx + 215, 91 + 199)))
        c.image(x, 198, 160, 132, crop("reconstruction", k, (sx + 2, 314 + 4, sx + 141, 314 + 119)))
        c.head(x, 362, f"{SOLVER_DB[i][k]:.1f} dB", 25)
    return ITERATIONS[k]


COILS = [(435, 113), (675, 113), (435, 278), (675, 278)]
MAPS = [(591, 195), (831, 195), (591, 360), (831, 360)]
SUMS = [48, 58, 68, 83]


def coils(c, t):
    maps = ramp(t, 1.6, 0.8)
    c.rect(364, 24, 328, 336, "#000000")
    done = 0
    if t < 3.6:
        c.text(528, 200, "combined image", MIN, GREY, anchor="ms")
    for i, (sx, sy) in enumerate(COILS):
        x, y = 28 + (i % 2) * 166, 24 + (i // 2) * 172
        go = ramp(t, 3.6 + i * 1.2, 0.8)
        im = crop("coils", 40, (sx + 2, sy + 2, sx + 148, sy + 148))
        c.image(x, y, 160, 164, im, alpha=1 - 0.65 * (go >= 1))
        if maps > 0 and go < 1:
            mx, my = MAPS[i]
            c.image(x + 96, y + 100, 64, 64, crop("coils", 40, (mx, my, mx + 68, my + 68)), CYAN, alpha=maps)
        if go >= 1:
            done = i + 1
    if done:
        c.image(364, 24, 328, 336, crop("coils", SUMS[done - 1], (47, 115, 358, 426)), GREEN, lw=3)
    for i, (sx, sy) in enumerate(COILS):
        go = ramp(t, 3.6 + i * 1.2, 0.8)
        if 0 < go < 1:
            x, y = lerp((28 + (i % 2) * 166, 24 + (i // 2) * 172), (448, 110), go)
            im = crop("coils", 40, (sx + 2, sy + 2, sx + 148, sy + 148))
            c.image(x, y, 160, 164, im, CYAN, alpha=1 - 0.6 * go, lw=3)
    return done


SCENES = {
    "acceleration_masks": (acceleration_masks, {"seconds": 6.8, "scale": 1.75, "fps": 10, "says": [
        (0, "Acceleration {}\u00d7: points measured, and the image")]}),
    "degradations": (degradations, {"seconds": 5.4, "hold": 3, "scale": 1.75, "fps": 10, "says": [(0, "Severity")]}),
    "radial": (radial, {"seconds": 7.6, "hold": 2.6, "scale": 1.75, "fps": 10, "says": [(0, "More spokes, sharper image")]}),
    "reconstruction": (reconstruction, {"seconds": 8.8, "hold": 2.6, "scale": 1.75, "fps": 10, "colors": 200, "says": [
        (0, "Iteration {}. Below: what is still wrong")]}),
    "coils": (coils, {"seconds": 8.6, "hold": 2.4, "scale": 1.75, "fps": 15, "says": [
        (0, "Four coils see the same head"), (1.6, "A map says how well each coil sees"),
        (3.4, "Weight and add: {} of 4")]}),
}
if __name__ == "__main__":
    main(SCENES, sys.argv[1:])
