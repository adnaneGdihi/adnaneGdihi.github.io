"""Schematic animations for spectramr_io.  python tools/gifs_io.py [io_layers partial_read]"""

import sys

from gifkit import BLUE, CYAN, EDGE, GREEN, GREY, ORANGE, PANEL, VIOLET, WHITE, YELLOW, Canvas, mix, ramp, render


def io_layers(t):
    c = Canvas("A Python call that runs in Rust", "Python describes the work. Rust threads or CUDA kernels do it.")
    call, core, fill, back = ramp(t, 0.5, 0.8), ramp(t, 1.6, 0.6), ramp(t, 2.4, 2.4), ramp(t, 5.0, 0.7)
    c.box(30, 88, 560, 86, mix(PANEL, BLUE, 0.2), BLUE)
    c.text(46, 98, "Python", 14, BLUE, bold=True)
    c.text(46, 128, 'sio.load("k.h5", key="kspace", selector=...)', 14, WHITE, mono=True)
    c.box(30, 206, 560, 62, mix(PANEL, YELLOW, 0.18 * call), mix(EDGE, YELLOW, call))
    c.text(46, 216, "Binding layer (PyO3)", 14, YELLOW, bold=True)
    c.text(46, 240, "checks the request, then releases the GIL", 12, GREY)
    c.box(30, 300, 560, 186, mix(PANEL, ORANGE, 0.14 * core), mix(EDGE, ORANGE, core))
    c.text(46, 310, "Core (pure Rust)", 14, ORANGE, bold=True)
    c.text(46, 334, "one Reader interface for every format", 12, GREY)
    for i in range(4):
        y = 362 + i * 28
        c.text(46, y + 9, f"thread {i + 1}", 11.5, GREY, anchor="lm")
        c.rect(116, y, 456, 18, "#000000")
        for j in range(8):
            f = min(1, max(0, fill * 8.6 - j - 0.15 * i))
            c.rect(117 + j * 57, y + 1, 54 * f, 16, (ORANGE, YELLOW, CYAN, VIOLET)[i])
    for a, b, v in ((174, 206, call), (268, 300, core)):
        c.arrow([(310, a + 2), (310, b - 2)], mix(EDGE, WHITE, v), 2)
    c.box(640, 88, 290, 398, PANEL, mix(EDGE, GREEN, fill))
    c.text(656, 98, "Output array", 14, GREEN, bold=True)
    c.text(656, 120, "allocated once, filled in place", 12, GREY)
    for i in range(4):
        for j in range(8):
            f = min(1, max(0, fill * 8.6 - j - 0.15 * i))
            col = (ORANGE, YELLOW, CYAN, VIOLET)[i]
            c.rect(658 + j * 32, 150 + i * 72, 29, 66, mix("#000000", col, 0.85 * f))
    if fill > 0:
        c.arrow([(592, 400), (636, 400)], GREEN, 2)
    if back > 0:
        c.text(785, 462, "returned to Python", 13, mix(PANEL, GREEN, back), bold=True, anchor="mm")
        c.arrow([(638, 131), (638 - 44 * back, 131)], GREEN, 2)
    return c


def partial_read(t):
    c = Canvas("Ask for eight slices, read eight slices", "The selector is applied while reading, not after the whole volume is in memory.")
    n, w = 64, 13.2
    a, b = ramp(t, 0.6, 3.6), ramp(t, 0.6, 0.45)
    size = n * 256 * 256 * 4 / 1e6
    for row, (y, title, code, col) in enumerate((
        (92, "Load everything, then slice", 'sio.load("big.npy").array[24:32]', GREY),
        (292, "Slice while loading", 'sio.load("big.npy", selector=(slice(24, 32),))', ORANGE),
    )):
        c.text(30, y, title, 16, WHITE, bold=True)
        c.text(30, y + 28, code, 13, col, mono=True)
        for i in range(n):
            want = 24 <= i < 32
            if row == 0:
                read = i < a * n
            else:
                read = want and i - 24 < b * 8
            color = (GREEN if want else "#8a5a3a") if read else "#2a2a2a"
            c.rect(30 + i * (w + 0.9), y + 62, w - 1, 58, color)
        mb = a * size if row == 0 else b * size / 8
        c.text(30, y + 134, f"{mb:.1f} MB read", 16, WHITE, bold=True)
        if (row == 0 and a >= 1) or (row == 1 and b >= 1):
            c.text(180, y + 136, "slices ready", 14, GREEN, bold=True)
    c.text(30, 484, "64 slices of 256 x 256 float32. Green: the slices you asked for. The bars show bytes, not measured time.", 12, GREY)
    return c


SCENES = {"io_layers": (io_layers, 5.9, 2.2, 5.9), "partial_read": (partial_read, 4.6, 2.5, 4.6)}
if __name__ == "__main__":
    for name in sys.argv[1:] or SCENES:
        fn, seconds, hold, poster = SCENES[name]
        render(name, fn, seconds, hold, poster)
