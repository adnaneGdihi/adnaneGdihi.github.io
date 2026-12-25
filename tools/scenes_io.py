"""Scenes about spectramr_io:  python tools/scenes_io.py [name ...]"""

import random
import sys

from gifkit import (
    BLUE,
    CYAN,
    DIM,
    FILM,
    GREEN,
    GREY,
    LINE,
    MIN,
    ORANGE,
    RED,
    VIOLET,
    WELL,
    WHITE,
    YELLOW,
    ease,
    lerp,
    main,
    mix,
    ramp,
)
from pictures import SLICE, show_k, subject, to_gray
from solver_names import SOLVERS
from walls import HUES as WALL_HUES
from walls import wall

FULL = to_gray(SLICE)
K_FULL = show_k()
HUES = (ORANGE, YELLOW, CYAN, VIOLET)


def io_layers(c, t):
    call, work, back = ramp(t, 0.2, 0.8), max(0.0, min(1.0, (t - 2.6) / 3.2)), ramp(t, 6.2, 0.6)
    c.rect(28, 22, 664, 58, mix(FILM, BLUE, 0.28), 6)
    s = 'array, attrs = sio.load("scan.h5", key="image")'
    c.mono(46, 59, s[: round(call * len(s))], 21, WHITE, 600)
    gate = ramp(t, 1.3, 0.5)
    c.rect(28, 92, 664, 46, mix(WELL, YELLOW, 0.22 * gate), 6)
    c.text(46, 122, "binding layer", MIN, mix(DIM, YELLOW, gate), 600)
    c.text(680, 122, "releases the GIL", MIN, mix(WELL, WHITE, gate), anchor="rs")
    c.rect(28, 150, 398, 212, mix(WELL, ORANGE, 0.10), 6)
    order = list(range(16))
    random.Random(4).shuffle(order)
    x0, y0, s = 480, 150, 53
    c.rect(x0, y0, 4 * s, 4 * s, "#000000")
    for th in range(4):
        y = 162 + th * 49
        c.text(46, y + 27, f"thread {th + 1}", MIN, GREY)
        for j in range(4):
            f = max(0.0, min(1.0, work * 4.5 - j - 0.12 * th))
            x = 142 + j * 68
            c.rect(x, y + 6, 62, 28, FILM, 3)
            c.rect(x, y + 6, 62 * f, 28, HUES[th], 3)
            if f == 1:
                i = order[j * 4 + th]
                bx, by = x0 + (i % 4) * s, y0 + (i // 4) * s
                part = FULL[(i // 4) * 64 : (i // 4) * 64 + 64, (i % 4) * 64 : (i % 4) * 64 + 64]
                c.image(bx, by, s, s, part)
                fresh = 1 - min(1.0, (work * 4.5 - j - 0.12 * th - 1) * 1.6 + 3 * back)
                if fresh > 0:
                    c.frame_box(bx + 1, by + 1, s - 2, s - 2, mix(FILM, HUES[th], fresh), 3)
    c.arrow([(434, 256), (470, 256)], mix(LINE, WHITE, 1 if 0 < work < 1 else 0), 4, 13)
    if back > 0:
        c.frame_box(x0, y0, 4 * s, 4 * s, mix(FILM, GREEN, back), 4)


def partial_read(c, t):
    a, b = ramp(t, 0.5, 4.0), ramp(t, 0.5, 0.5)
    mb = 64 * 256 * 256 * 4 / 1e6
    for row, (y, code, col) in enumerate(((22, "sio.load(path).array[24:32]", GREY), (202, "sio.load(path, selector=(slice(24, 32),))", ORANGE))):
        c.rect(28, y, 664, 160, WELL, 6)
        c.mono(46, y + 34, code, 20, col, 600)
        for i in range(64):
            want = 24 <= i < 32
            read = i < a * 64 if row == 0 else want and i - 24 < b * 8
            c.rect(46 + i * 9.84, y + 52, 8, 50, (GREEN if want else "#8d6346") if read else FILM, 1)
        done = a if row == 0 else b
        c.head(46, y + 142, f"{done * mb / (1 if row == 0 else 8):.1f} MB", 28)
        if done == 1:
            c.text(674, y + 140, "your 8 slices are ready", MIN, GREEN, 600, anchor="rs")


def data_path(c, t):
    period = 1.2
    c.rect(28, 22, 370, 340, mix(FILM, ORANGE, 0.14), 8)
    c.rect(410, 22, 282, 340, mix(FILM, GREEN, 0.16), 8)
    c.head(46, 56, "CPU", 24, ORANGE)
    c.head(428, 56, "GPU", 24, GREEN)
    for th in range(4):  # each thread needs four periods for a volume
        y = 84 + th * 62
        f = ((t / period + th) % 4) / 4
        c.rect(46, y, 208, 50, FILM, 4)
        c.rect(46, y, 208 * f, 50, mix(FILM, HUES[th], 0.75), 4)
        c.text(58, y + 32, f"thread {th + 1}", MIN, WHITE, 600)
    c.text(150, 352, "decode", MIN, GREY, anchor="ms")
    c.text(336, 352, "memory", MIN, GREY, anchor="ms")
    c.text(480, 352, "transform", MIN, GREY, anchor="ms")
    c.text(620, 352, "train", MIN, GREY, anchor="ms")
    q = (t / period) % 1
    move = ease(q / 0.45)
    n = int(t / period)
    hue = lambda i: HUES[-i % 4]
    slots = [(200, 0), (300, 84), (300, 168), (300, 252), (444, 168)]
    y_from = 84 + (-n % 4) * 62
    c.image(*lerp((190, y_from - 10), (300, 84), move), 72, 72, K_FULL, hue(n), lw=3)
    for i in (1, 2):
        c.image(*lerp(slots[i], slots[i + 1], move), 72, 72, K_FULL, hue(n - i), lw=3)
    x, y = lerp(slots[3], slots[4], move)
    c.image(x, y, 72, 72, K_FULL, hue(n - 3), lw=3)
    clean = ramp(q, 0.45, 0.4)
    c.image(x, y, 72, 72, FULL, hue(n - 3), alpha=clean, lw=3)
    if move < 1:
        c.image(*lerp((444, 168), (584, 168), move), 72, 72, FULL, hue(n - 4), alpha=1 - move, lw=3)
    c.network(566, 144, 108, 120, GREEN, (q * 1.3) if q < 0.8 else None)


ROWS = [("Transforms on the CPU", 300, RED), ("Transforms and queue on the GPU", 123, ORANGE), ("Coil combination on the GPU too", 110, YELLOW),
        ("Eight loader threads, not four", 81, GREEN)]


def speedup(c, t):
    for i, (name, ms, col) in enumerate(ROWS):
        y = 24 + i * 87
        n = int(min(t, 9) * 1000 / ms)
        c.text(28, y + 20, name, 20, WHITE, 600)
        c.text(574, y + 20, f"{ms} ms", 20, GREY, anchor="rs")
        c.rect(28, y + 32, 546, 36, WELL, 4)
        c.rect(28, y + 32, 546 * n / 111, 36, col, 4)
        c.head(692, y + 66, str(n), 44, col, anchor="rs")


COPY, TRAIN = 25, 45  # ms, from the spectramr_io animation


def prefetch(c, t):
    now = t * 385 / 8
    sx = 664 / 385
    for row, name in enumerate(("Copy, then train", "Copy the next batch while training")):
        y = 24 + row * 176
        c.text(28, y + 22, name, 21, WHITE, 650)
        done = wait = 0
        for i in range(9):
            c0 = i * 70 if row == 0 else (0 if i == 0 else 25 + (i - 1) * 45)
            t0 = c0 + COPY if row == 0 else 25 + i * 45
            for start, length, yy, col, lab in ((c0, COPY, y + 38, CYAN, ""), (t0, TRAIN, y + 74, VIOLET, str(i + 1))):
                w = min(now, start + length, 385) - start
                if w > 0:
                    c.rect(28 + start * sx, yy, w * sx - 2, 30 if yy < y + 60 else 42, col, 3)
                    if lab and w * sx > 40:
                        c.head(28 + (start + TRAIN / 2) * sx, yy + 29, lab, 22, FILM, anchor="ms")
            if row == 0 or i == 0:
                w = min(now, t0, 385) - (t0 - COPY)
                if w > 0:
                    wait += w
                    c.rect(28 + (t0 - COPY) * sx, y + 74, w * sx - 2, 42, "#7a2c2c", 3)
            done += now >= t0 + TRAIN - 0.01
        c.text(28, y + 144, f"{done} batches", 21, WHITE, 650)
        c.text(692, y + 144, f"GPU waited {wait:.0f} ms", 21, RED if row == 0 else GREEN, 650, anchor="rs")


rng = random.Random(3)
PATCHES = [(s, rng.randint(8, 58), rng.randint(8, 58)) for s in (0, 1, 2) for _ in range(4)]
CELLS = list(range(12))
rng.shuffle(CELLS)
SUBJ = (BLUE, ORANGE, GREEN)


def patch_queue(c, t):
    out = ramp(t, 6.0, 1.2)
    for s in range(3):
        y = 24 + s * 116
        c.image(28, y, 104, 104, subject(s), SUBJ[s], lw=3)
    c.text(306, 44, "queue", 20, GREY, 600, anchor="ms")
    c.text(604, 44, "batch", 20, GREY, 600, anchor="ms")
    cell = lambda k: (192 + (k % 3) * 78, 58 + (k // 3) * 78)
    slot = lambda k: (516 + (k % 2) * 90, 122 + (k // 2) * 90)
    for k in range(12):
        c.rect(*cell(k), 70, 70, WELL, 3)
    for k in range(4):
        c.rect(*slot(k), 82, 82, WELL, 3)
    first = [CELLS.index(k) for k in (0, 1, 2, 3)]
    for i, (s, px, py) in enumerate(PATCHES):
        go = ramp(t, 2.0 + (i % 4) * 0.8 + s * 0.12, 0.7)
        yv = 24 + s * 116
        src = (28 + px * 104 / 108, yv + py * 104 / 108)
        if ramp(t, 0.9 + (i % 4) * 0.2, 0.2) == 0:
            continue
        im = subject(s).crop((px, py, px + 42, py + 42))
        if go == 0:
            c.frame_box(*src, 40, 40, SUBJ[s], 2.5)
            continue
        x, y = lerp(src, cell(CELLS[i]), go)
        size = 40 + 30 * go
        if i in first and out > 0:
            x, y = lerp((x, y), slot(first.index(i)), out)
            size += 12 * out
        c.image(x, y, size, size, im, SUBJ[s], lw=3)


COPIED = [[(0, 0), (11, 4.6), (21, 9.1), (32, 13.7), (42, 18.3), (50, 21.6)], [(0, 0), (11, 3.8), (21, 7.9), (32, 12.1), (42, 16.2), (53, 20.4), (56, 21.6)]]
SERVED = [[(0, 0), (51.5, 0), (53, 41), (64, 341), (74, 639), (85, 936), (95, 1233), (106, 1530), (116, 1826), (123, 2000)],
          [(0, 0), (5, 77), (11, 192), (21, 423), (32, 701), (42, 1002), (53, 1304), (64, 1606), (74, 1908), (77, 2000)]]


def at(points, x):
    for (a, u), (b, v) in zip(points, points[1:], strict=False):
        if x <= b:
            return u + (v - u) * (x - a) / (b - a)
    return points[-1][1]


def staging(c, t):
    now = t * 123 / 9
    c.head(692, 50, f"{now:.0f} s", 32, anchor="rs")
    for i, (name, col) in enumerate((("Copy everything, then train", RED), ("Train while the files copy", GREEN))):
        y = 24 + i * 178
        gb, n = at(COPIED[i], now), at(SERVED[i], now)
        c.text(28, y + 22, name, 22, WHITE, 650)
        for j, (lab, frac, color, value) in enumerate((("copied", gb / 21.6, ORANGE, f"{gb:.1f} GB"), ("batches", n / 2000, VIOLET, f"{n:,.0f}"))):
            yy = y + 40 + j * 46
            c.text(28, yy + 25, lab, MIN, GREY)
            c.rect(108, yy, 474, 36, WELL, 4)
            c.rect(108, yy, 474 * frac, 36, color, 4)
            c.text(692, yy + 25, value, 20, WHITE, 600, anchor="rs")
        if i == 0 and n == 0 and now > 3:
            c.text(120, y + 111, "waiting for the copy", MIN, col, 600)
        if n >= 2000:
            c.tick(596 - 34, y + 104, WHITE)


EACH = 1.9


def solver_wall(c, t):
    k = min(int(t / EACH), len(SOLVERS))
    q = t / EACH - k
    wall(c, SOLVERS, k, q, 13, 25.8, ("reconstruction", "methods"))
    if k == len(SOLVERS):
        return
    name, _, names = SOLVERS[k]
    c.head(28, 50, name, 27, WALL_HUES[k])
    c.mono(28, 88, "solvers.solve(", MIN, GREY)
    for j, s in enumerate(names[:8]):
        if q > 0.05 * j:
            c.mono(52, 120 + j * 31, f'"{s}"', 20, WHITE)


SCENES = {
    "solver_wall": (solver_wall, {
        "seconds": EACH * len(SOLVERS) + 0.1, "hold": 3.4, "fps": 15,
        "says": [(i * EACH, says) for i, (_, says, _) in enumerate(SOLVERS)] + [(EACH * len(SOLVERS), "All behind one call: solve")]}),
    "io_layers": (io_layers, {"seconds": 6.9, "hold": 2, "poster": 4.6, "says": [
        (0, "Python says what to read"), (1.2, "The request is checked once"),
        (2.6, "Rust threads decode into one array"), (6.1, "Python gets the finished array")]}),
    "partial_read": (partial_read, {"seconds": 4.8, "hold": 2.4, "says": [
        (0, "Ask for eight slices of 64 ..."), (2.4, "... and only those bytes are read")]}),
    "data_path": (data_path, {"seconds": 9.6, "hold": 0, "fps": 12.5, "scale": 1.5, "poster": 4.0, "says": [
        (0, "Threads decode volumes ahead of time"), (3.2, "The next batches wait in memory"),
        (6.4, "Transforms and training share the GPU")]}),
    "speedup": (speedup, {"seconds": 9, "hold": 3, "fps": 20, "says": [
        (0, "Training steps finished, in real time")]}),
    "prefetch": (prefetch, {"seconds": 8, "hold": 3, "says": [
        (0, "Eight steps, about 20 times slower than real"), (4.6, "Red: the GPU has nothing to do")]}),
    "patch_queue": (patch_queue, {"seconds": 7.4, "hold": 2.4, "says": [
        (0, "Read each volume once"), (1.0, "Pick random patches"), (2.2, "Shuffle them into a queue"),
        (5.9, "Every batch mixes subjects")]}),
    "staging": (staging, {"seconds": 9, "hold": 2.6, "says": [
        (0, "Two ways to load 21.6 GB onto a node"), (1.5, "Copying first keeps the GPU waiting"), (5.4, "Training during the copy finishes sooner")]}),
}
if __name__ == "__main__":
    main(SCENES, sys.argv[1:])
