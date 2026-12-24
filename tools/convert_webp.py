"""Convert the animated WebPs of spectramr_io/docs/images to GIF plus a still poster.

    python tools/convert_webp.py ../spectramr_io/docs/images [name ...]

Per-frame durations are kept (one animation is documented as real time), rounded to the 10 ms GIF tick
without letting the error add up.
"""

import sys
from pathlib import Path

from gifkit import write_gif
from PIL import Image

WIDTH = 800


def frames_of(path: Path):
    im = Image.open(path)
    frames, durations = [], []
    for i in range(im.n_frames):
        im.seek(i)
        im.load()
        frame = im.convert("RGB")
        frames.append(frame.resize((WIDTH, frame.height * WIDTH // frame.width), Image.LANCZOS))
        durations.append(im.info["duration"])
    return frames, durations


if __name__ == "__main__":
    src, names = Path(sys.argv[1]), sys.argv[2:]
    for path in sorted(src.glob("*.webp")):
        if names and path.stem not in names:
            continue
        frames, durations = frames_of(path)
        write_gif(path.stem, frames, durations, colors=128)
