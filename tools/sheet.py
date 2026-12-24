"""Contact sheet of evenly spaced frames of one GIF: python tools/sheet.py out.png name [count]"""

import sys

from gifkit import GIFS
from PIL import Image

out, name, count = sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 6
im = Image.open(GIFS / f"{name}.gif")
w, h = im.size
sheet = Image.new("RGB", (w * 2, h * ((count + 1) // 2)))
for i in range(count):
    im.seek(round((i + 0.5) * im.n_frames / count))
    sheet.paste(im.convert("RGB"), (w * (i % 2), h * (i // 2)))
sheet.save(out)
