"""The template every animation is drawn with.

A frame is 720 x 450 logical pixels: the picture above, one sentence that says what is happening now, and a
progress bar with a tick where each sentence starts. Text is never smaller than MIN, so it can be read when a phone
shows the frame 390 pixels wide. Titles live on the page, not in the frame.
"""

from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
GIFS, POSTERS, FONTS = ROOT / "assets/gifs", ROOT / "assets/posters", ROOT / "tools/fonts"
W, H, S = 720, 450, 4  # logical size; frames are drawn at S times that and reduced
MIN = 19

# Same tokens as assets/site.css. Orange is always spectramr_io, blue is always spectraMR.
FILM, WELL, LINE = "#101010", "#1e2326", "#3a4449"
WHITE, GREY, DIM = "#ffffff", "#b9c4c9", "#6d7a80"
BLUE, ORANGE, GREEN, RED = "#5aa9ff", "#ff9149", "#33d38b", "#ff5d5d"
YELLOW, VIOLET, CYAN = "#ffd043", "#a78bfa", "#3fd3df"
ACCENTS = [WHITE, GREY, BLUE, ORANGE, GREEN, RED, YELLOW, VIOLET, CYAN, FILM, WELL, "#000000"]


@lru_cache(None)
def font(size, weight, face):
    name = {"head": "familjen-grotesk", "body": "atkinson-hyperlegible-next", "mono": "atkinson-hyperlegible-mono"}[face]
    f = ImageFont.truetype(str(FONTS / f"{name}.ttf"), round(size * S))
    f.set_variation_by_axes([weight])
    return f


def ease(t):
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


def ramp(t, start, length):
    """0 before `start`, 1 after `start + length`, eased between."""
    return ease((t - start) / length)


def mix(a, b, t):
    pa, pb = ([int(c[i : i + 2], 16) for i in (1, 3, 5)] for c in (a, b))
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(pa, pb, strict=True))


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b, strict=True))


class Canvas:
    def __init__(self):
        self.im = Image.new("RGB", (W * S, H * S), FILM)
        self.d = ImageDraw.Draw(self.im)

    def text(self, x, y, s, size=MIN, color=WHITE, weight=400, face="body", anchor="ls"):
        assert size >= MIN, f"{s!r} is too small to read on a phone"
        self.d.text((x * S, y * S), s, font=font(size, weight, face), fill=color, anchor=anchor)

    def head(self, x, y, s, size=22, color=WHITE, anchor="ls"):
        self.text(x, y, s, size, color, 650, "head", anchor)

    def mono(self, x, y, s, size=MIN, color=WHITE, weight=450, anchor="ls"):
        self.text(x, y, s, size, color, weight, "mono", anchor)

    def width(self, s, size=MIN, weight=400, face="body"):
        return self.d.textlength(s, font=font(size, weight, face)) / S

    def rect(self, x, y, w, h, fill, r=0):
        if w > 0 and h > 0:
            r = min(r, w / 2, h / 2)
            self.d.rounded_rectangle([x * S, y * S, (x + w) * S, (y + h) * S], r * S, fill=fill)

    def frame_box(self, x, y, w, h, color, lw=2, r=0):
        self.d.rounded_rectangle(
            [x * S, y * S, (x + w) * S, (y + h) * S], r * S, outline=color, width=round(lw * S)
        )

    def dot(self, x, y, r, fill):
        self.d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=fill)

    def line(self, pts, color=LINE, lw=2):
        self.d.line([(x * S, y * S) for x, y in pts], fill=color, width=round(lw * S), joint="curve")

    def arrow(self, pts, color=DIM, lw=2.5, head=10):
        (x0, y0), (x1, y1) = pts[-2:]
        n = max(1e-6, ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5)
        ux, uy = (x1 - x0) / n, (y1 - y0) / n
        self.line([*pts[:-1], (x1 - ux * head * 0.8, y1 - uy * head * 0.8)], color, lw)
        a = (x1 - head * ux - head * 0.55 * uy, y1 - head * uy + head * 0.55 * ux)
        b = (x1 - head * ux + head * 0.55 * uy, y1 - head * uy - head * 0.55 * ux)
        self.d.polygon([(p * S, q * S) for p, q in ((x1, y1), a, b)], fill=color)

    def cross(self, x, y, r=11, color=RED):
        self.line([(x - r, y - r), (x + r, y + r)], color, 5)
        self.line([(x - r, y + r), (x + r, y - r)], color, 5)

    def tick(self, x, y, color=GREEN):
        self.line([(x - 9, y), (x - 2, y + 7), (x + 10, y - 8)], color, 4)

    def image(self, x, y, w, h, img, edge=None, alpha=1.0, smooth=True, lw=2):
        if alpha <= 0:
            return
        if isinstance(img, np.ndarray):
            img = Image.fromarray(img)
        size = (round(w * S), round(h * S))
        img = img.convert("RGB").resize(size, Image.BICUBIC if smooth else Image.NEAREST)
        at = (round(x * S), round(y * S))
        if alpha < 1:
            img = Image.blend(self.im.crop((*at, at[0] + size[0], at[1] + size[1])), img, alpha)
        self.im.paste(img, at)
        if edge:
            self.frame_box(x, y, w, h, edge, lw)

    def network(self, x, y, w, h, color=BLUE, phase=None):
        """Three layers of dots; `phase` 0..1 sends a wave through them."""
        layers = (3, 4, 3)
        pts = [[(x + w * (0.12 + 0.38 * i), y + h * (j + 0.5) / n) for j in range(n)] for i, n in enumerate(layers)]
        for a, b in zip(pts, pts[1:], strict=False):
            for p in a:
                for q in b:
                    self.line([p, q], mix(FILM, color, 0.35), 1.2)
        for i, col in enumerate(pts):
            lit = 0 if phase is None else max(0, 1 - abs(phase * 3 - i - 0.5))
            for p in col:
                self.dot(*p, h * 0.075, mix(color, WHITE, lit))


def write_gif(name, frames, durations, colors=128, poster=-1, dither=False):
    """Write assets/gifs/<name>.gif with one global palette, and a still of one frame."""
    GIFS.mkdir(parents=True, exist_ok=True)
    POSTERS.mkdir(parents=True, exist_ok=True)
    picks = [frames[round(i)].resize((360, 225)) for i in np.linspace(0, len(frames) - 1, 12)]
    sheet = Image.new("RGB", (360, 225 * len(picks)))
    for i, f in enumerate(picks):
        sheet.paste(f, (0, i * 225))
    # Accent colours get their own entries; median cut would merge red into orange.
    n = colors - len(ACCENTS)
    base = sheet.quantize(n, method=Image.MEDIANCUT, kmeans=1).getpalette()[: 3 * n]
    palette = Image.new("P", (1, 1))
    palette.putpalette(base + [int(c[i : i + 2], 16) for c in ACCENTS for i in (1, 3, 5)])
    how = Image.Dither.FLOYDSTEINBERG if dither else Image.Dither.NONE
    quantized = [f.quantize(palette=palette, dither=how) for f in frames]
    ticks, spent, due = [], 0, 0.0
    for d in durations:  # GIF time runs in 10 ms ticks; carry the rounding so it does not add up
        due += d / 10
        k = max(2, round(due - spent))
        ticks.append(k * 10)
        spent += k
    out = GIFS / f"{name}.gif"
    quantized[0].save(out, save_all=True, append_images=quantized[1:], duration=ticks, loop=0, disposal=1)
    frames[poster].save(POSTERS / f"{name}.webp", quality=88)
    print(f"{name}: {len(frames)} frames, {sum(durations) / 1000:.1f} s, {out.stat().st_size / 1e6:.2f} MB")


def render(name, draw, seconds, says, hold=2.0, scale=2.0, fps=20, poster=None, colors=128):
    """Draw `draw(canvas, t)` for `seconds`, then hold the last frame.

    `says` is [(start, sentence), ...]; a `{}` in a sentence becomes what `draw` returns. `hold=0` is for a scene that ends where it starts.
    """
    n = round(seconds * fps)
    total = seconds + hold
    frames = []
    for i in range(n + (hold > 0)):
        t = i / fps
        c = Canvas()
        value = draw(c, t)
        c.head(28, 407, [s for a, s in says if t >= a][-1].replace("{}", str(value)), 23)
        c.rect(28, 427, 664, 5, LINE, 2.5)
        shown = t if t < seconds else total
        c.rect(28, 427, 664 * shown / total, 5, WHITE, 2.5)
        for a, _ in says[1:]:
            c.rect(28 + 664 * a / total - 2, 424, 4, 11, FILM)
        frames.append(c.im.resize((round(W * scale), round(H * scale)), Image.LANCZOS))
    durations = [1000 / fps] * n + ([hold * 1000] if hold else [])
    write_gif(name, frames, durations, colors, -1 if poster is None else round(poster * fps))


def main(scenes, argv):
    for name in argv or scenes:
        draw, kw = scenes[name]
        render(name, draw, **kw)
