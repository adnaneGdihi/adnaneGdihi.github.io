"""Drawing and GIF-writing helpers shared by the animation scripts."""

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
GIFS, POSTERS = ROOT / "assets/gifs", ROOT / "assets/posters"
W, H, S = 960, 540, 2  # logical size and supersampling
FPS = 12.5  # an 80 ms frame, a whole number of GIF ticks

BG, PANEL, EDGE = "#111111", "#1c1c1c", "#4a4a4a"
WHITE, GREY, DIM = "#ffffff", "#b4b4b4", "#707070"
BLUE, ORANGE, GREEN, VIOLET = "#5aa9ff", "#ff9149", "#33d38b", "#a78bfa"
YELLOW, PINK, CYAN, RED = "#ffd043", "#f47fb0", "#3fd3df", "#ff5d5d"

_FONTS: dict = {}


def font(size, bold=False, mono=False):
    key = (size, bold, mono)
    if key not in _FONTS:
        import matplotlib

        name = "DejaVuSans" + ("Mono" if mono else "") + ("-Bold" if bold else "")
        path = Path(matplotlib.get_data_path()) / "fonts/ttf" / f"{name}.ttf"
        _FONTS[key] = ImageFont.truetype(str(path), round(size * S))
    return _FONTS[key]


def ease(t):
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


def ramp(t, start, length):
    """0 before `start`, 1 after `start + length`, eased between."""
    return ease((t - start) / length)


def mix(a, b, t):
    pa, pb = (tuple(int(c[i : i + 2], 16) for i in (1, 3, 5)) for c in (a, b))
    return "#%02x%02x%02x" % tuple(round(x + (y - x) * t) for x, y in zip(pa, pb))


class Canvas:
    """A frame addressed in logical pixels."""

    def __init__(self, title=None, subtitle=None):
        self.im = Image.new("RGB", (W * S, H * S), BG)
        self.d = ImageDraw.Draw(self.im)
        if title:
            self.text(30, 24, title, 20, WHITE, bold=True)
        if subtitle:
            self.text(30, 53, subtitle, 12.5, GREY)

    def text(self, x, y, s, size=13, color=WHITE, bold=False, mono=False, anchor="la"):
        self.d.text((x * S, y * S), s, font=font(size, bold, mono), fill=color, anchor=anchor)

    def width(self, s, size=13, bold=False, mono=False):
        return self.d.textlength(s, font=font(size, bold, mono)) / S

    def box(self, x, y, w, h, fill=PANEL, edge=EDGE, lw=1.5, r=6):
        self.d.rounded_rectangle(
            [x * S, y * S, (x + w) * S, (y + h) * S], r * S, fill=fill, outline=edge, width=round(lw * S)
        )

    def rect(self, x, y, w, h, fill):
        if w > 0 and h > 0:
            self.d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=fill)

    def dot(self, x, y, r, fill):
        self.d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=fill)

    def line(self, pts, color=EDGE, lw=1.5):
        self.d.line([(x * S, y * S) for x, y in pts], fill=color, width=round(lw * S), joint="curve")

    def arrow(self, pts, color=GREY, lw=1.5, head=6):
        self.line(pts, color, lw)
        (x0, y0), (x1, y1) = pts[-2:]
        n = max(1e-6, ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5)
        ux, uy = (x1 - x0) / n, (y1 - y0) / n
        self.d.polygon(
            [
                (x1 * S, y1 * S),
                ((x1 - head * ux - head * 0.6 * uy) * S, (y1 - head * uy + head * 0.6 * ux) * S),
                ((x1 - head * ux + head * 0.6 * uy) * S, (y1 - head * uy - head * 0.6 * ux) * S),
            ],
            fill=color,
        )

    def image(self, x, y, w, h, img, edge=None, lw=1.5, smooth=True):
        if isinstance(img, np.ndarray):
            img = Image.fromarray(img)
        how = Image.BICUBIC if smooth else Image.NEAREST
        self.im.paste(img.convert("RGB").resize((round(w * S), round(h * S)), how), (round(x * S), round(y * S)))
        if edge:
            self.d.rectangle(
                [x * S, y * S, (x + w) * S, (y + h) * S], outline=edge, width=round(lw * S)
            )

    def frame(self):
        return self.im.resize((W, H), Image.LANCZOS)


def write_gif(name, frames, durations, colors=128, poster=None):
    """Write assets/gifs/<name>.gif with one global palette, and a still of one frame."""
    GIFS.mkdir(parents=True, exist_ok=True)
    POSTERS.mkdir(parents=True, exist_ok=True)
    picks = [frames[round(i)] for i in np.linspace(0, len(frames) - 1, 12)]
    sheet = Image.new("RGB", (picks[0].width, picks[0].height * len(picks)))
    for i, f in enumerate(picks):
        sheet.paste(f, (0, i * f.height))
    # Accent colours get their own palette entries; median cut would merge red into orange.
    accents = [WHITE, BLUE, ORANGE, GREEN, VIOLET, YELLOW, PINK, CYAN, RED, BG]
    base = sheet.quantize(colors - len(accents), method=Image.MEDIANCUT, kmeans=1).getpalette()[: 3 * (colors - len(accents))]
    palette = Image.new("P", (1, 1))
    palette.putpalette(base + [int(c[i : i + 2], 16) for c in accents for i in (1, 3, 5)])
    quantized = [f.quantize(palette=palette, dither=Image.Dither.NONE) for f in frames]
    ticks, spent, due = [], 0, 0.0
    for d in durations:
        due += d / 10
        n = max(2, round(due - spent))
        ticks.append(n * 10)
        spent += n
    out = GIFS / f"{name}.gif"
    quantized[0].save(
        out, save_all=True, append_images=quantized[1:], duration=ticks, loop=0, optimize=False, disposal=1
    )
    still = frames[len(frames) * 3 // 4 if poster is None else poster]
    still.save(POSTERS / f"{name}.webp", quality=86)
    print(f"{name}: {len(frames)} frames, {sum(durations) / 1000:.1f} s, {out.stat().st_size / 1e6:.2f} MB")


def render(name, draw, seconds, hold=1.5, poster=None, colors=200):
    """`draw(t)` returns a Canvas for time t in seconds; the last frame is held."""
    n = round(seconds * FPS)
    frames = [draw(i / FPS).frame() for i in range(n + 1)]
    durations = [1000 / FPS] * n + [hold * 1000]
    p = None if poster is None else min(n, round(poster * FPS))
    write_gif(name, frames, durations, colors, p)
