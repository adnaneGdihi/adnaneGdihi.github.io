"""The picture shown when a link to the site is shared:  python tools/social.py"""

import gifkit
from gifkit import BLUE, GREY, ORANGE, ROOT, Canvas
from pictures import SLICE, show_k, to_gray

gifkit.W, gifkit.H = 600, 315  # logical size of a 1200 x 630 card

c = Canvas()
c.image(286, 0, 157, 315, show_k(color=BLUE)[:, :48], smooth=False)
c.image(443, 0, 157, 315, to_gray(SLICE)[:, 128:])
c.text(32, 78, "spectraMR", 30, BLUE, 650, "head")
c.text(32, 114, "spectramr_io", 30, ORANGE, 650, "head")
for i, s in enumerate(("Train MRI", "reconstruction models", "from raw scan files")):
    c.text(32, 196 + i * 30, s, 23, GREY if i > 2 else "#ffffff", 600, "head")
c.im.resize((1200, 630)).save(ROOT / "assets/img/social.png", optimize=True)
