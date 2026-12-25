"""Scenes about spectraMR and about both projects:  python tools/scenes_spectramr.py [name ...]"""

import math
import sys

import numpy as np
from gifkit import (
    BLUE,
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
from pictures import KSPACE, SLICE, N, ifft, rows_mask, show_k, subject, to_gray
from strategies import FAMILIES
from walls import HUES, wall

K_FULL = show_k()
FULL = to_gray(SLICE)
KEPT = [y for y in range(N) if y % 4 == 0 or abs(y - N // 2) < 10]
ALIASED = to_gray(ifft(KSPACE * rows_mask(KEPT)) * 1.15)


# ------------------------------------------------------------------ system
STOPS = {"Read": (244, 114), "Transform": (376, 114), "Queue": (508, 114), "Train": (508, 262), "Score": (634, 262), "Save": (634, 114)}
ROUTE = list(STOPS)


def patches(c, x, y, size, alpha=1.0):
    half = size / 2
    for i, (s, cx, cy) in enumerate(((0, 30, 20), (1, 50, 45), (2, 20, 50), (0, 55, 60))):
        im = subject(s).crop((cx, cy, cx + 36, cy + 36))
        c.image(x - half + (i % 2) * half, y - half + (i // 2) * half, half - 2, half - 2, im, alpha=alpha)


def system(c, t):
    step = t / 1.7
    k = min(int(step), 5)
    f = ease((step - k - 0.62) / 0.38)  # rest at a stop, then travel
    c.rect(28, 24, 664, 158, mix(FILM, ORANGE, 0.17), 10)
    c.rect(28, 204, 664, 158, mix(FILM, BLUE, 0.17), 10)
    c.head(46, 62, "spectramr_io", 24, ORANGE)
    c.text(46, 90, "Rust and CUDA", MIN, GREY)
    c.head(46, 242, "spectraMR", 24, BLUE)
    c.text(46, 270, "PyTorch", MIN, GREY)
    path = [(244, 114), (508, 114), (508, 262), (634, 262), (634, 114)]
    c.line(path, LINE, 4)
    for i, (name, (x, y)) in enumerate(STOPS.items()):
        here = i == k and f < 0.3
        c.rect(x - 41, y - 41, 82, 82, mix(FILM, ORANGE if y < 200 else BLUE, 0.42 if here else 0.12), 8)
        c.text(x, y - 53 if y < 200 else y + 68, name, MIN, WHITE if here or i < k else GREY, 600 if here else 400, anchor="ms")
    a, b = STOPS[ROUTE[k]], STOPS[ROUTE[min(k + 1, 5)]]
    x, y = lerp(a, b, f)
    if k == 0:
        c.image(x - 32, y - 32, 64, 64, K_FULL)
    elif k == 1:
        c.image(x - 32, y - 32, 64, 64, K_FULL)
        c.image(x - 32, y - 32, 64, 64, FULL, alpha=ramp(step - k, 0.1, 0.35))
    elif k == 2:
        patches(c, x, y, 64)
    elif k == 3:
        if step - k < 0.25:
            patches(c, x, y, 64)
        else:
            c.network(x - 36, y - 32, 72, 64, BLUE, ((step - k) * 2.2) % 1.2)
    elif k == 4:
        c.image(x - 32, y - 32, 64, 64, FULL)
        if f == 0:
            c.tick(x + 20, y + 20)
    else:
        c.image(x - 32, y - 32, 64, 64, FULL, GREEN)


# ------------------------------------------------------------------ layers
LAYERS = [
    ("cli", "the command line"), ("pipelines", "train, infer, report"), ("application", "connects the parts"),
    ("infrastructure", "strategies, physics, checkpoints"), ("models, domain", "networks, losses, regimes"),
    ("core, config", "metrics, devices, settings"),
]


def layers(c, t):
    reach = ramp(t, 0.4, 3.2) * 5
    for i, (name, what) in enumerate(LAYERS):
        y = 22 + i * 57
        lit = max(0.0, min(1.0, reach - i + 1)) if t > 0.3 else 0
        c.rect(28, y, 560, 49, mix(WELL, BLUE, lit * (0.62 - 0.07 * i)), 6)
        c.head(46, y + 32, name, 22, WHITE)
        c.text(222, y + 31, what, MIN, mix(DIM, WHITE, 0.35 + 0.65 * lit))
    if t < 4.6:
        c.arrow([(622, 40), (622, 46 + reach * 57 + 4)], GREEN, 5, 16)
        c.dot(622, 40, 7, GREEN)
    bad, ok = ramp(t, 4.6, 0.7), ramp(t, 8.0, 0.7)
    if bad and not ok:  # models -> pipelines
        c.arrow([(592, 274), (622, 274), (622, 274 - 171 * bad), (594, 274 - 171 * bad)], RED, 5, 14)
        if bad == 1:
            c.dot(622, 188, 21, FILM)
            c.cross(622, 188)
    if ok:  # models -> the physics code in infrastructure
        c.arrow([(592, 280), (622, 280), (622, 280 - 62 * ok), (594, 280 - 62 * ok)], GREEN, 5, 14)
        if ok == 1:
            c.text(640, 256, "fft2c", MIN, GREEN, 600)


# ------------------------------------------------------------------ registry
ARMS = [
    ("toeplitz_attention_unet", "reconstruction", "charbonnier"),
    ("swinir", "reconstruction", "charbonnier"),
    ("swinir", "reconstruction", "ssim"),
    ("swinnir", "reconstruction", "ssim"),
]


def registry(c, t):
    step = 2.8
    k = min(int(t / step), 3)
    q = t - k * step
    keys = ("model_type", "strategy_class", "image_losses: name")
    builds = ("network", "training step", "loss")
    for i, (key, what) in enumerate(zip(keys, builds, strict=True)):
        val, old = ARMS[k][i], ARMS[max(k - 1, 0)][i]
        y = 24 + i * 118
        changed = k > 0 and val != old
        bad = k == 3 and i == 0
        col = RED if bad else (BLUE, GREEN, YELLOW)[i]
        c.rect(28, y, 390, 100, mix(WELL, col, 0.28 * (1 - ramp(q, 0.9, 0.8)) if changed else 0), 6)
        c.mono(46, y + 36, key + ":", MIN, GREY)
        typed = ramp(q, 0.15, 0.6) if changed else 1
        c.mono(46, y + 74, val[: max(1, round(typed * len(val)))], 23, col, 650)
        on = 1.0 if not changed else ramp(q, 0.9, 0.4)
        if k == 0:
            on = ramp(q, 0.3 + 0.4 * i, 0.4)
        c.arrow([(424, y + 50), (462, y + 50)], mix(FILM, col, on), 4, 13)
        c.rect(470, y, 222, 100, mix(FILM, col, 0.22 * on), 6)
        if bad and on > 0:
            c.cross(496, y + 50, 10)
            c.text(520, y + 57, "not registered", MIN + 1, WHITE, 600)
            continue
        ink = mix(FILM, WHITE, on)
        if i == 0:
            hue = (BLUE, VIOLET, VIOLET, BLUE)[k]
            if on > 0.05:
                c.network(478, y + 14, 88, 72, mix(FILM, hue, on))
        elif i == 1:
            c.d.arc([v * 4 for v in (496, y + 24, 548, y + 76)], 40, 330, fill=mix(FILM, col, on), width=20)
            c.dot(548, y + 45, 7, mix(FILM, col, on))
        else:
            for r, s in ((26, 1), (17, 0), (8, 1)):
                c.dot(522, y + 50, r, mix(FILM, col, on) if s else mix(FILM, col, 0.22 * on))
        c.text(570, y + 57, what, MIN, ink, 600)


# ------------------------------------------------------------------ audit
GATES = [("Tier 0", "schema", "about 1 ms"), ("Tier 1", "cross-checks", "10\u2013100 ms"), ("Tier 2", "one test pass", "10\u201330 s"),
         ("Tier 3", "short run", "min to hours")]
FILES = [(0, "wrong type"), (1, "channel mismatch"), (2, "shape error"), (4, "ready to train")]


def audit(c, t):
    xs = [28 + i * 168 for i in range(4)]
    for (a, b, cost), x in zip(GATES, xs, strict=True):
        c.rect(x, 22, 160, 340, WELL, 6)
        c.head(x + 14, 54, a, 23)
        c.text(x + 14, 80, b, MIN, GREY)
        c.text(x + 14, 346, cost, MIN, YELLOW, 600)
    for i, (stop, why) in enumerate(FILES):
        y = 124 + i * 54
        go = (t - 0.3 - i * 1.7) / 0.6
        if go <= 0:
            continue
        pos = min(go, stop + 0.0)
        for j in range(4):
            if pos >= j + 1:
                c.tick(xs[j] + 80, y)
        if go >= stop:
            w = c.width(why, MIN, 650) + 30
            x = 692 - w if stop == 4 else min(xs[stop] + 6, 692 - w)
            c.rect(x, y - 20, w, 40, mix(FILM, GREEN if stop == 4 else RED, 0.75), 6)
            c.text(x + 15, y + 7, why, MIN, WHITE, 650)
        else:
            x = xs[0] + 20 + pos * 168
            c.rect(x, y - 17, 27, 34, WHITE, 3)
            for r in range(3):
                c.rect(x + 5, y - 9 + r * 8, 17 - 4 * (r == 2), 3, BLUE)


# ------------------------------------------------------------------ strategies
FADE = [rows_mask([y for y in range(N) if abs(y - N // 2) < (128, 34, 16, 6)[i] or y % (1, 2, 4, 8)[i] == 0]) for i in range(4)]
FADE_IM = [to_gray(ifft(KSPACE * m)) for m in FADE]
_noise = np.random.default_rng(1).normal(0, 38, (2, N, N))
LOW_FIELD = to_gray(np.hypot(SLICE * 0.75 + _noise[0], _noise[1]))
EACH = 1.8  # seconds per family


def sketch(c, k, q, col):
    """What makes family `k` different, in a 300 x 92 box; `q` runs from 0 to 1."""
    x, y, h = 28, 70, 92
    if k == 0:  # input, network, reference
        c.image(x, y, h, h, ALIASED)
        c.network(x + 100, y, 100, h, col, q * 1.4)
        c.image(x + 208, y, h, h, FULL, col)
    elif k == 1:  # generator against discriminator
        c.network(x, y, 110, h, BLUE, (q * 2) % 1.2)
        c.arrow([(x + 116, y + 28), (x + 184, y + 28)], WHITE, 4, 13)
        c.arrow([(x + 184, y + 64), (x + 116, y + 64)], col, 4, 13)
        c.network(x + 190, y, 110, h, col, (q * 2 + 0.6) % 1.2)
    elif k == 2:  # forwards, then backwards
        n = 3 - abs(3 - 6 * q)
        for i in range(4):
            c.image(x + i * 76, y + 10, 72, 72, FADE_IM[i], col if round(n) == i else None, lw=3)
    elif k == 3:  # scattered points flow onto a ring
        for i in range(60):
            a = i * 2.399963
            start = (x + 40 + 34 * math.sin(i * 7.1), y + 46 + 40 * math.cos(i * 3.7))
            end = (x + 254 + 40 * math.cos(a), y + 46 + 40 * math.sin(a))
            px, py = lerp(start, end, ramp(q, 0.1 + 0.2 * (i % 7) / 7, 0.55))
            c.dot(px, py, 3.2, col)
    elif k == 4:  # encoder, code, decoder
        for i, frac in enumerate((1, 0.7, 0.45, 0.2, 0.45, 0.7, 1)):
            lit = max(0, 1 - abs(q * 8 - 0.5 - i))
            c.rect(x + 6 + i * 43, y + h * (1 - frac) / 2, 30, h * frac, mix(mix(FILM, col, 0.55), WHITE, lit), 4)
    elif k == 5:  # hidden patches are filled in
        c.image(x, y, h, h, FULL)
        c.image(x + 208, y, h, h, FULL)
        for i in range(16):
            if (i * 7) % 16 < 9:
                bx, by = (i % 4) * 23, (i // 4) * 23
                c.rect(x + bx, y + by, 23, 23, WELL)
                if q < 0.25 + 0.5 * ((i * 7) % 16) / 9:
                    c.rect(x + 208 + bx, y + by, 23, 23, WELL)
        c.network(x + 100, y, 100, h, col, (q * 2) % 1.2)
    elif k == 6:  # sites around one model
        for i in range(3):
            sx, sy = x + 30, y + 14 + i * 32
            f = (q * 2 + i / 3) % 1
            c.line([(sx, sy), (x + 190, y + 46)], LINE, 3)
            c.rect(sx - 24, sy - 12, 48, 24, mix(FILM, col, 0.6), 5)
            c.dot(*lerp((sx + 24, sy), (x + 190, y + 46), f), 5, WHITE)
        c.network(x + 190, y, 110, h, col)
    elif k == 7:  # noisy low field to high field
        c.image(x, y, h, h, LOW_FIELD)
        c.arrow([(x + 104, y + 46), (x + 104 + 92 * max(0.2, ramp(q, 0.05, 0.6)), y + 46)], col, 5, 15)
        c.image(x + 208, y, h, h, FULL, col)
    elif k == 8:  # relaxation curves
        c.line([(x, y), (x, y + h), (x + 300, y + h)], LINE, 3)
        for rate, hue in ((5, WHITE), (2.2, col), (1.1, GREY)):
            n = max(2, round(60 * ramp(q, 0, 0.8)))
            c.line([(x + 5 * i, y + h - 84 * (1 - math.exp(-rate * i / 60))) for i in range(n)], hue, 4)
    else:  # spokes chosen one by one
        c.rect(x, y, h, h, "#000000")
        for i in range(1 + round(12 * q)):
            a = math.radians(i * 111.246)
            dx, dy = 44 * math.cos(a), 44 * math.sin(a)
            c.line([(x + 46 - dx, y + 46 - dy), (x + 46 + dx, y + 46 + dy)], col, 2.5)
        c.arrow([(x + 104, y + 46), (x + 196, y + 46)], WHITE, 4, 13)
        c.image(x + 208, y, h, h, FULL, alpha=0.25 + 0.75 * q)


def strategies(c, t):
    k = min(int(t / EACH), len(FAMILIES))
    q = t / EACH - k
    wall(c, FAMILIES, k, q, 15, 22.3, ("training", "strategies"))
    if k == len(FAMILIES):
        return
    name, _, names = FAMILIES[k]
    c.head(28, 50, name, 28, HUES[k])
    sketch(c, k, q, HUES[k])
    c.mono(28, 206, "strategy_class:", MIN, GREY)
    for j, s in enumerate(names[:5]):
        if q > 0.06 * j:
            c.mono(28, 236 + j * 30, s, MIN, WHITE)


# ------------------------------------------------------------------ plugins
NAMES = ["swinir", "restormer", "hat", "transformer_unet", "swin_v2_unet", "diffusion_unet"]


def plugins(c, t):
    a, b, d = ramp(t, 0.2, 1.4), ramp(t, 2.6, 1.0), ramp(t, 4.6, 0.9)
    c.rect(28, 22, 664, 108, mix(FILM, VIOLET, 0.22), 6)
    code = [('@register_model("my_unet", "reconstruction")', VIOLET), ("class MyUNet(nn.Module): ...", WHITE)]
    left = round(a * sum(len(s) for s, _ in code))
    for i, (s, col) in enumerate(code):
        c.mono(46, 66 + i * 38, s[: max(0, left)], 21, col, 600)
        left -= len(s)
    c.rect(28, 148, 664, 134, WELL, 6)
    c.text(46, 178, "spectraMR model registry", MIN, BLUE, 600)
    x, y = 46, 190
    for s in NAMES:
        w = c.width(s, MIN, 450, "mono") + 22
        if x + w > 680:
            x, y = 46, y + 42
        c.rect(x, y, w, 34, mix(WELL, WHITE, 0.09), 5)
        c.mono(x + 11, y + 23, s, MIN, GREY)
        x += w + 8
    w = c.width("my_unet", MIN, 700, "mono") + 22
    if b > 0:
        px, py = lerp((330, 60), (x, y), b)
        c.rect(px, py, w, 34, VIOLET, 5)
        c.mono(px + 11, py + 23, "my_unet", MIN, FILM, 700)
    c.rect(28, 300, 664, 62, mix(WELL, GREEN, 0.18 * d), 6)
    s = "model_type: my_unet"
    c.mono(46, 339, s[: round(d * len(s))], 21, GREEN, 650)
    if d == 1:
        c.arrow([(x + w / 2, 298), (x + w / 2, y + 38)], GREEN, 4, 13)


SCENES = {
    "system": (system, {"seconds": 10.2, "hold": 0.4, "poster": 5.6, "says": [
        (0, "Read k-space from the scan file"), (1.7, "Combine coils, add noise, normalize"),
        (3.4, "Cut patches and mix subjects"), (5.1, "Train the network on each batch"),
        (6.8, "Score the result"), (8.5, "Write the images")]}),
    "layers": (layers, {"seconds": 9.4, "says": [
        (0, "A command travels down six layers"), (4.4, "An import that points up is rejected"),
        (7.8, "Shared physics code is the exception")]}),
    "registry": (registry, {"seconds": 10.6, "hold": 2.4, "poster": 4.6, "says": [
        (0, "Every part is chosen by name"), (2.8, "Another network: one line"), (5.6, "Another loss: one line"),
        (8.4, "A typo stops the run. Nothing is guessed.")]}),
    "audit": (audit, {"seconds": 8.6, "hold": 2.8, "says": [
        (0, "Cheap checks run first"), (3.5, "A bad file stops at the first failure"),
        (7.2, "Only a sound file goes on to training")]}),
    "strategies": (strategies, {
        "seconds": EACH * len(FAMILIES) + 0.1, "hold": 3.6, "fps": 15,
        "says": [(i * EACH, says) for i, (_, says, _) in enumerate(FAMILIES)] + [(EACH * len(FAMILIES), "One line of YAML picks any of them")]}),
    "plugins": (plugins, {"seconds": 6.2, "hold": 2.6, "says": [
        (0, "Mark your class with a decorator"), (2.4, "spectraMR imports it at start-up"),
        (4.4, "Select it by name, like any other")]}),
}
if __name__ == "__main__":
    main(SCENES, sys.argv[1:])
