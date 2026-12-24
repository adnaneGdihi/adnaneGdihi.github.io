"""Schematic animations for spectraMR and for the two projects together.

    python tools/gifs_spectramr.py [system layers registry audit strategies plugins]
"""

import sys

from gifkit import (
    BG,
    BLUE,
    CYAN,
    DIM,
    EDGE,
    GREEN,
    GREY,
    ORANGE,
    PANEL,
    PINK,
    RED,
    VIOLET,
    WHITE,
    YELLOW,
    Canvas,
    mix,
    ramp,
    render,
)


def along(pts, t):
    """Point at fraction t of a polyline."""
    seg = [((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5 for a, b in zip(pts, pts[1:])]
    left = max(0.0, min(1.0, t)) * sum(seg)
    for (a, b), n in zip(zip(pts, pts[1:]), seg):
        if left <= n:
            f = left / n if n else 0
            return a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
        left -= n
    return pts[-1]


# ---------------------------------------------------------------- the two projects
def system(t):
    c = Canvas("Two packages, one run", "spectramr_io moves the data. spectraMR trains and evaluates the model.")
    c.box(30, 92, 900, 176, BG, ORANGE)
    c.text(46, 104, "spectramr_io", 15, ORANGE, bold=True)
    c.text(168, 106, "Rust and CUDA", 12, GREY)
    c.box(30, 326, 900, 176, BG, BLUE)
    c.text(46, 338, "spectraMR", 15, BLUE, bold=True)
    c.text(146, 340, "Python and PyTorch", 12, GREY)

    top = [("Files", "HDF5, NIfTI, DICOM", 46), ("Read", "decode on threads", 222),
           ("Transform", "coils, masks, noise", 398), ("Patch queue", "mix subjects", 574), ("Write", "NIfTI, npy, PNG", 750)]
    low = [("Training step", "strategy", 574), ("Model", "from the registry", 398),
           ("Losses", "and physics", 222), ("Outputs", "weights, metrics", 750)]
    pulse = (t * 0.2) % 1.0
    order = [0, 1, 2, 3]
    stage = pulse * 7
    for i, (a, b, x) in enumerate(top):
        on = i in order and abs(stage - i) < 0.5
        c.box(x, 142, 164, 104, mix(PANEL, ORANGE, 0.22 if on else 0), ORANGE if on else EDGE)
        c.text(x + 82, 178, a, 15, WHITE, bold=True, anchor="mm")
        c.text(x + 82, 206, b, 11.5, GREY, anchor="mm")
    for i, (a, b, x) in enumerate(low):
        on = i < 3 and abs(stage - 4 - i) < 0.5
        c.box(x, 372, 164, 92, mix(PANEL, BLUE, 0.25 if on else 0), BLUE if on else EDGE)
        c.text(x + 82, 404, a, 15, WHITE, bold=True, anchor="mm")
        c.text(x + 82, 432, b, 11.5, GREY, anchor="mm")
    for x in (210, 386, 562):
        c.arrow([(x + 1, 194), (x + 11, 194)], GREY)
    c.arrow([(656, 248), (656, 370)], GREEN, 2)
    c.text(668, 298, "batches", 13, GREEN, bold=True, anchor="lm")
    c.arrow([(573, 416), (564, 416)], GREY)
    c.arrow([(397, 416), (388, 416)], GREY)
    c.arrow([(304, 465), (304, 485), (690, 485), (690, 466)], VIOLET, 1.5)
    c.text(497, 480, "gradients", 11, VIOLET, bold=True, anchor="ms")
    c.arrow([(739, 416), (749, 416)], GREY)
    c.arrow([(832, 371), (832, 248)], GREEN, 2)
    c.text(844, 298, "results", 13, GREEN, bold=True, anchor="lm")
    for k in range(3):
        p = (t * 0.2 + k / 3) % 1
        x, y = along([(656, 250), (656, 366)], p)
        c.rect(x - 5, y - 5, 10, 10, GREEN)
    p = (t * 0.2 + 0.5) % 1
    x, y = along([(832, 372), (832, 258)], p)
    c.rect(x - 5, y - 5, 10, 10, GREEN)
    return c


# ---------------------------------------------------------------- package layers
LAYERS = [
    ("cli", "reads the command and the YAML", BLUE),
    ("pipelines", "one per verb: train, infer, report", CYAN),
    ("application", "use cases that connect the parts", GREEN),
    ("infrastructure", "strategies, physics, checkpoints, reporting", YELLOW),
    ("models, domain", "networks, losses, imaging regimes", ORANGE),
    ("core, config", "metrics, devices, the frozen configuration", PINK),
]


def layers(t):
    c = Canvas("Imports point one way", "A layer uses the layers below it. Shared physics code is the one exception. CI checks it.")
    c.text(30, 88, "$ spectramr train --config arm.yaml", 14, WHITE, mono=True)
    reach = ramp(t, 0.6, 4.2) * 5.0001
    for i, (name, what, col) in enumerate(LAYERS):
        y = 124 + i * 54
        on = reach >= i and t > 0.5
        c.box(30, y, 610, 44, mix(PANEL, col, 0.24 if on else 0), col if on else EDGE)
        c.text(48, y + 22, name, 14.5, WHITE if on else GREY, bold=True, anchor="lm")
        c.text(214, y + 22, what, 12, GREY if on else DIM, anchor="lm")
    y = 146 + reach * 54
    c.line([(670, 146), (670, 416)], EDGE, 2)
    c.dot(670, y, 7, GREEN)
    c.text(686, y, "allowed", 13, GREEN, bold=True, anchor="lm")
    bad = ramp(t, 5.6, 0.7)
    if bad > 0:
        y1 = 362 - 162 * bad
        c.arrow([(800, 362), (800, max(y1, 200))], RED, 3, 10)
        c.text(816, 362, "models", 13, GREY, anchor="lm")
        if bad >= 1:
            c.text(816, 200, "pipelines", 13, GREY, anchor="lm")
            c.line([(788, 270), (812, 294)], RED, 4)
            c.line([(812, 270), (788, 294)], RED, 4)
            c.text(826, 282, "rejected", 13, RED, bold=True, anchor="lm")
    c.text(30, 478, "spectramr_io sits beside these layers: the data package calls it to read, transform and write.", 12.5, GREY)
    return c


# ---------------------------------------------------------------- YAML to components
ARMS = [
    ("toeplitz_attention_unet", "reconstruction", "charbonnier", BLUE, GREEN, YELLOW),
    ("swinir", "reconstruction", "charbonnier", VIOLET, GREEN, YELLOW),
    ("swinir", "reconstruction", "ssim", VIOLET, GREEN, PINK),
]


def registry(t):
    c = Canvas("Change a line, change the experiment", "Names in the YAML are looked up in registries. No Python is edited.")
    step = 2.6
    k = min(int(t / step), 3)
    local = t - k * step
    c.box(30, 92, 380, 330)
    c.text(46, 104, "arm.yaml", 12, GREY, mono=True)
    model, mode, loss, cm, cs, cl = ARMS[min(k, 2)]
    bad = k == 3
    if bad:
        model, cm = "swinnir", RED
    prev = ARMS[k - 1] if 0 < k < 3 else ARMS[2] if bad else (None,) * 6
    rows = [("config_version: '1.0'", None, None, False), ("model:", None, None, False),
            ("  model_type: ", model, cm, model != prev[0]), ("training:", None, None, False),
            ("  training_mode: ", mode, cs, mode != prev[1]), ("losses:", None, None, False),
            ("  image_losses:", None, None, False), ("    - name: ", loss, cl, loss != prev[2])]
    ys = {}
    for i, (key, val, col, changed) in enumerate(rows):
        y = 134 + i * 35
        if changed and k and local < 0.9:
            c.rect(38, y - 7, 364, 30, mix(PANEL, col, 0.35))
        c.text(46, y, key, 13, GREY, mono=True)
        if val:
            c.text(46 + c.width(key, 13, mono=True), y, val, 13, col, bold=True, mono=True)
            ys[val] = y + 8
    regs = [("model registry", model, cm, "network"), ("strategy map", mode, cs, "training step"), ("loss registry", loss, cl, "loss term")]
    for i, (name, val, col, what) in enumerate(regs):
        y = 92 + i * 112
        found = ramp(local, 0.4 + 0.25 * i, 0.4) if not (bad and i) else 1
        c.line([(410, ys[val]), (450, ys[val]), (450, y + 48), (478, y + 48)], mix(EDGE, col, found), 1.5 + found)
        c.box(480, y, 200, 98, mix(PANEL, col, 0.16 * found), mix(EDGE, col, found))
        c.text(496, y + 12, name, 13, WHITE, bold=True)
        c.text(496, y + 40, val, 11.5 if len(val) < 20 else 10, col, mono=True)
        if bad and i == 0:
            c.text(496, y + 68, "not registered", 12, RED, bold=True)
        else:
            c.text(496, y + 68, "found", 12, mix(PANEL, GREY, found))
        if not bad:
            built = ramp(local, 0.9 + 0.25 * i, 0.4)
            c.arrow([(682, y + 48), (712, y + 48)], mix(BG, col, built))
            c.box(716, y, 214, 98, mix(BG, col, 0.3 * built), mix(BG, col, built))
            c.text(823, y + 48, what, 14, mix(BG, WHITE, built), bold=True, anchor="mm")
    if bad:
        c.box(716, 92, 214, 98, mix(BG, RED, 0.22), RED)
        c.text(823, 124, "Error", 16, RED, bold=True, anchor="mm")
        c.text(823, 156, "nothing is built", 12, WHITE, anchor="mm")
    msg = ["The first arm.", "Another network, the same training.", "The same network, scored by another loss.",
           "A misspelled name stops the run. There is no silent default."][k]
    c.text(30, 452, msg, 15, RED if bad else WHITE, bold=True)
    return c


# ---------------------------------------------------------------- audit ladder
TIERS = [
    ("Tier 0", "schema", "about 1 ms", BLUE),
    ("Tier 1", "cross-checks", "10 to 100 ms", CYAN),
    ("Tier 2", "one synthetic forward pass", "10 to 30 s", YELLOW),
    ("Tier 3", "ten real iterations", "minutes to hours", ORANGE),
]
CONFIGS = [  # name, tier that stops it (4 = none), reason
    ("text where a number goes", 0, "wrong type"),
    ("2 channels in, model expects 1", 1, "channel mismatch"),
    ("layer sizes that do not fit", 2, "shape error"),
    ("a sound configuration", 4, "ready to train"),
]


def audit(t):
    c = Canvas("Find the mistake before the GPU does", "Each tier is slower than the one before. A configuration stops at the first failure.")
    xs = [262, 412, 562, 712]
    for (name, what, cost, col), x in zip(TIERS, xs):
        c.box(x, 92, 138, 358, PANEL, EDGE)
        c.text(x + 69, 112, name, 15, col, bold=True, anchor="mm")
        words = what.split(" ")
        lines = [what] if len(what) < 18 else [" ".join(words[:2]), " ".join(words[2:])]
        for i, l in enumerate(lines):
            c.text(x + 69, 134 + i * 15, l, 11, GREY, anchor="mm")
        c.text(x + 69, 432, cost, 12, WHITE, bold=True, anchor="mm")
    c.text(30, 432, "time per configuration", 12, GREY, anchor="lm")
    for i, (name, stop, why) in enumerate(CONFIGS):
        y = 192 + i * 56
        start, speed = 0.5 + i * 1.6, 0.55
        go = max(0.0, t - start)
        pos = min(go / speed, stop + (0 if stop < 4 else 0.0001))
        done = go / speed >= stop and go > 0
        ok = stop == 4
        c.text(30, y, name, 12, WHITE if go > 0 else DIM, anchor="lm")
        for j in range(4):
            if (go > 0 and pos >= j + 1) or (ok and done):
                c.text(xs[j] + 69, y, "pass", 12, GREEN, bold=True, anchor="mm")
        if go > 0 and not done:
            j = int(pos)
            c.dot(xs[min(j, 3)] + 20 + 98 * (pos - j), y, 7, WHITE)
        if done:
            if ok:
                c.text(862, y, "ready", 14, GREEN, bold=True, anchor="lm")
            else:
                c.box(xs[stop] + 6, y - 19, 126, 38, mix(BG, RED, 0.3), RED)
                c.text(xs[stop] + 69, y, why, 11.5, WHITE, bold=True, anchor="mm")
    c.text(30, 484, "In one full smoke run, 24 of 31 failures could have been found by reading the configuration.", 13, GREY)
    return c


# ---------------------------------------------------------------- strategies
def node(c, x, y, w, h, s, col, on=1.0, sub=None):
    c.box(x, y, w, h, mix(PANEL, col, 0.22 * on), mix(EDGE, col, on))
    c.text(x + w / 2, y + h / 2 - (8 if sub else 0), s, 14, WHITE, bold=True, anchor="mm")
    if sub:
        c.text(x + w / 2, y + h / 2 + 13, sub, 11, GREY, anchor="mm")


ORDER = sorted(range(24), key=lambda r: (abs(r - 11.5) > 2.6, (r * 7) % 24 + abs(r - 11.5)))
STRATS = [
    ("Reconstruction", "reconstruction", "Compare the output with a fully sampled image.", GREEN),
    ("Adversarial", "gan", "A second network judges whether the output looks like a real scan.", PINK),
    ("Cold diffusion", "diffusion", "Remove measurements step by step, and learn to put them back.", VIOLET),
    ("Self-supervised", "ssdu", "Split the measured lines: one part goes in, the other part is the target.", YELLOW),
]


def strategies(t):
    c = Canvas("One framework, many ways to train", "The strategy decides what a training step does. Four of the registered ones:")
    step = 3.2
    k = min(int(t / step), 3)
    p = (t - k * step) / step
    for i, (name, mode, _, col) in enumerate(STRATS):
        x = 30 + i * 228
        c.box(x, 88, 216, 44, mix(PANEL, col, 0.3 if i == k else 0), col if i == k else EDGE)
        c.text(x + 108, 110, name, 13.5, WHITE if i == k else GREY, bold=True, anchor="mm")
    name, mode, line, col = STRATS[k]
    dot = lambda pts, a, b, cc=WHITE: a <= p < b and c.dot(*along(pts, (p - a) / (b - a)), 6, cc)
    if k in (0, 1):
        node(c, 60, 210, 170, 76, "k-space", BLUE, sub="undersampled")
        node(c, 330, 210, 170, 76, "network", ORANGE)
        node(c, 600, 210, 150, 76, "image", WHITE, 0.4, sub="output")
        c.arrow([(232, 248), (326, 248)]); c.arrow([(502, 248), (596, 248)])
        node(c, 600, 338, 150, 76, "image", GREEN, sub="fully sampled")
        dot([(232, 248), (326, 248)], 0, 0.2); dot([(502, 248), (596, 248)], 0.2, 0.4)
        lab = "loss" if k == 0 else "discriminator"
        node(c, 806, 262, 124, 98, lab, col, sub=None if k == 0 else "real or not?")
        c.arrow([(752, 248), (778, 248), (778, 296), (803, 296)])
        c.arrow([(752, 376), (778, 376), (778, 326), (803, 326)])
        dot([(752, 248), (778, 248), (778, 296), (803, 296)], 0.4, 0.55)
        dot([(752, 376), (778, 376), (778, 326), (803, 326)], 0.4, 0.55)
        back = [(868, 362), (868, 440), (415, 440), (415, 289)]
        c.arrow(back, col, 1.5)
        c.text(640, 432, "update the network", 12, col, bold=True, anchor="ms")
        dot(back, 0.55, 0.95, col)
    elif k == 2:
        n = 6
        for i in range(n):
            x = 60 + i * 146
            c.box(x, 236, 100, 100, "#000000", EDGE)
            for r in range(24):
                if ORDER.index(r) < 24 - i * 3.4:  # nested: a removed line stays removed
                    c.rect(x + 8, 243 + r * 3.6, 84, 2.2, GREY)
            c.text(x + 50, 354, ["all lines", "", "", "", "", "few lines"][i], 11.5, GREY, anchor="mm")
        fwd, bwd = ramp(p, 0.02, 0.4), ramp(p, 0.5, 0.42)
        c.arrow([(110, 216), (112 + 726 * max(fwd, 0.01), 216)], RED, 2.5, 9)
        c.text(110, 200, "remove lines (fixed rule)", 12.5, RED, bold=True, anchor="lm")
        if bwd > 0:
            c.arrow([(840, 386), (838 - 726 * max(bwd, 0.01), 386)], col, 2.5, 9)
            c.text(840, 408, "restore them (learned)", 12.5, col, bold=True, anchor="rm")
    else:
        for r in range(24):
            y = 186 + r * 9.6
            kept = r % 3 == 0 or abs(r - 12) < 3
            inp = kept and (r % 6 != 3 and r != 11)
            s = ramp(p, 0.1, 0.25)
            base = GREY if kept else "#262626"
            c.rect(60, y, 170, 5, base)
            if kept:
                tx = 300
                if inp:
                    c.rect(60 + (tx - 60) * s, y, 170, 5, mix(GREY, BLUE, s))
                else:
                    c.rect(60 + (640 - 60) * s, y, 170, 5, mix(GREY, YELLOW, s))
        c.text(145, 434, "measured lines", 12, GREY, anchor="mm")
        c.text(385, 434, "input", 13, BLUE, bold=True, anchor="mm")
        c.text(725, 434, "target", 13, YELLOW, bold=True, anchor="mm")
        node(c, 494, 262, 122, 76, "network", ORANGE)
        dot([(472, 300), (492, 300)], 0.4, 0.5); dot([(618, 300), (638, 300)], 0.5, 0.62)
        c.text(836, 290, "no fully", 12.5, GREY, anchor="lm"); c.text(836, 308, "sampled scan", 12.5, GREY, anchor="lm")
        c.text(836, 326, "needed", 12.5, GREY, anchor="lm")
    c.text(30, 478, line, 14.5, WHITE, bold=True)
    c.text(930, 480, f"training_mode: {mode}", 12, col, mono=True, anchor="ra")
    return c


# ---------------------------------------------------------------- plugins
def plugins(t):
    c = Canvas("Bring your own model", "Your code stays in your package. Nothing is forked.")
    a, b, d = ramp(t, 0.3, 1.2), ramp(t, 2.4, 0.9), ramp(t, 4.6, 0.8)
    c.box(30, 92, 420, 212, mix(PANEL, VIOLET, 0.10), VIOLET)
    c.text(46, 104, "my_pkg/models/my_unet.py", 12, GREY, mono=True)
    code = [('@register_model("my_unet", "reconstruction")', VIOLET), ("class MyUNet(nn.Module):", WHITE),
            ("    def forward(self, x):", WHITE), ("        return self.body(x)", WHITE)]
    chars = int(a * sum(len(s) for s, _ in code))
    for i, (s, col) in enumerate(code):
        c.text(46, 140 + i * 34, s[: max(0, chars)], 13, col, bold=i == 0, mono=True)
        chars -= len(s)
    c.box(530, 92, 400, 330, PANEL, BLUE)
    c.text(546, 104, "spectraMR model registry", 14, BLUE, bold=True)
    names = ["swinir", "restormer", "transformer_unet", "swin_v2_unet", "diffusion_unet", "hat"]
    for i, s in enumerate(names):
        c.text(546, 142 + i * 34, s, 13, GREY, mono=True)
    if b > 0:
        path = [(452, 162), (490, 162), (490, 358), (536, 358)]
        c.line(path, mix(BG, VIOLET, 0.5), 1.5)
        if b < 1:
            c.dot(*along(path, b), 8, VIOLET)
        else:
            c.box(538, 342, 380, 34, mix(PANEL, VIOLET, 0.35), VIOLET)
            c.text(546, 350, "my_unet", 13, WHITE, bold=True, mono=True)
    c.box(30, 330, 420, 92, PANEL, mix(EDGE, GREEN, d))
    c.text(46, 340, "arm.yaml", 12, GREY, mono=True)
    c.text(46, 366, "model:", 13, GREY, mono=True)
    if t > 3.7:
        s = "  model_type: my_unet"
        c.text(46, 390, s[: int(ramp(t, 3.7, 0.9) * len(s))], 13, GREEN, bold=True, mono=True)
    if d > 0:
        c.arrow([(452, 398), (452 + 74 * d, 398)], GREEN, 2)
    msgs = [(0, "1. Mark your class with the decorator."), (2.3, "2. spectraMR imports it when it starts."),
            (3.7, "3. Select it by name, like any built-in model."), (6.4, "A plugin never silently replaces a built-in model.")]
    c.text(30, 460, [m for s, m in msgs if t >= s][-1], 15, WHITE, bold=True)
    return c


SCENES = {
    "system": (system, 5 - 0.08, 0.08, 1.7), "layers": (layers, 7.2, 2.5, 7.0), "registry": (registry, 10.2, 2.5, 7.4),
    "audit": (audit, 8.0, 3, 8.0), "strategies": (strategies, 12.72, 1.0, 1.4), "plugins": (plugins, 7.4, 2.5, 6.0),
}
if __name__ == "__main__":
    for name in sys.argv[1:] or SCENES:
        fn, seconds, hold, poster = SCENES[name]
        render(name, fn, seconds, hold, poster)
