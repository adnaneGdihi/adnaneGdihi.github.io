"""Contact sheet of evenly spaced frames:  python tools/sheet.py out.png frames-per-gif name [name ...]"""

import sys

from gifkit import GIFS
from PIL import Image

out, count, names = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
w, h = 540, 338
sheet = Image.new("RGB", (w * count, h * len(names)), "#ffffff")
for r, name in enumerate(names):
    im = Image.open(GIFS / f"{name}.gif")
    for i in range(count):
        im.seek(im.n_frames - 1 if i == count - 1 else round((i + 0.4) * im.n_frames / count))
        sheet.paste(im.convert("RGB").resize((w - 6, h - 6), Image.LANCZOS), (w * i, h * r))
sheet.save(out)
