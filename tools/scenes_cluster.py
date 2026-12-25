"""Scenes about running spectraMR on clusters:  python tools/scenes_cluster.py [name ...]"""

import sys

from gifkit import BLUE, DIM, FILM, GREEN, GREY, MIN, ORANGE, RED, ROOT, VIOLET, WELL, WHITE, YELLOW, main, mix, ramp
from PIL import Image

# What `spectramr launch arm.yaml --gpus 2 --where ... --dry-run` prints in version 1.4.1, shortened.
TARGETS = [
    ("local", GREEN, ["spectramr train --config arm.yaml"]),
    ("docker", BLUE, ["docker run --gpus 2 ...", "  -v $PWD:/workspace", "  my-image", "  train --config arm.yaml"]),
    ("apptainer", VIOLET, ["apptainer run --nv ...", "  --bind $PWD:/workspace", "  spectramr.sif", "  train --config arm.yaml"]),
    ("slurm", ORANGE, ["#SBATCH --job-name=spectramr-train", "#SBATCH --gpus=2", "#SBATCH --mem=128G", "#SBATCH --time=24:00:00",
                       "python -m spectramr.cli train ..."]),
]
STEP = 2.4


def launch(c, t):
    k = min(int(t / STEP), 3)
    q = t - k * STEP
    name, col, lines = TARGETS[k]
    c.rect(28, 22, 664, 58, WELL, 6)
    lead = "spectramr launch arm.yaml --where "
    c.mono(46, 59, lead, 21, WHITE, 600)
    c.mono(46 + c.width(lead, 21, 600, "mono"), 59, name[: 1 + round(ramp(q, 0, 0.4) * len(name))], 21, col, 700)
    for i, (n, hue, _) in enumerate(TARGETS):
        x = 28 + i * 168
        c.rect(x, 96, 160, 58, mix(WELL, hue, 0.75 if i == k else 0.12), 6)
        c.text(x + 80, 132, {"local": "This machine", "docker": "Docker", "apptainer": "Apptainer", "slurm": "SLURM"}[n], 21,
               WHITE if i == k else GREY, 650, anchor="ms")
    c.rect(28, 170, 664, 192, mix(FILM, col, 0.14), 6)
    for j, line in enumerate(lines):
        if q > 0.5 + 0.16 * j:
            c.mono(46, 206 + j * 34, line, 21, WHITE if j else mix(col, WHITE, 0.4))


# (submitted at, seconds of work, ending); eight arms, four at a time. Invented, like the scores.
WORK = [2.0, 2.9, 2.4, 1.6, 2.3, 1.7, 2.2, 1.9]
SCORES = [31.2, 34.0, 33.1, 0, 32.4, 30.6, 33.6, 32.0]
CRASH, YIELD = 3, 1  # arm 4 fails; arm 2 reaches its time limit once and continues


def schedule():
    free, out = [1.5] * 4, []
    for w in WORK:
        slot = min(range(4), key=lambda i: free[i])
        start = free[slot]
        extra = 0.7 if len(out) == YIELD else 0
        free[slot] = start + w + extra
        out.append((start, start + w + extra))
    return out


PLAN = schedule()
END = max(b for _, b in PLAN)


def campaign(c, t):
    rank = ramp(t, END + 0.7, 0.8)
    order = sorted(range(8), key=lambda i: -SCORES[i])
    best = order[0]
    for i, (a, b) in enumerate(PLAN):
        if t < 0.15 * i:
            continue
        row = i + (order.index(i) - i) * rank
        y = 22 + row * 43
        f = max(0.0, min(1.0, (t - a) / (b - a)))
        crash, waiting = i == CRASH and f == 1, t < a
        paused = False
        if i == YIELD:
            cut = 0.45 * (b - a) / (b - a - 0.7) * (b - a - 0.7) / (b - a)
            hold = 0.7 / (b - a)
            paused = cut < f < cut + hold
            f = f if f <= cut else cut if paused else (f - hold) / (1 - hold)
        c.mono(28, y + 25, f"arm {i + 1}", MIN, WHITE if not waiting else DIM)
        c.rect(112, y + 2, 400, 34, WELL, 4)
        col = RED if crash else YELLOW if paused else GREEN if f == 1 else BLUE
        w = 400 * f * (1 - rank) + 400 * max(0, SCORES[i] - 28) / 6.5 * rank if f == 1 and not crash else 400 * f * (0.6 if i == CRASH else 1)
        if crash:
            w *= 1 - rank
        c.rect(112, y + 2, w, 34, mix(FILM, col, 0.8) if rank < 1 or i == best or crash else mix(FILM, col, 0.5), 4)
        if crash:
            label = "failed"
        elif waiting:
            label = "waiting"
        elif paused:
            label = "requeued"
        elif f < 1:
            label = "running"
        else:
            label = f"{SCORES[i]:.1f} dB" if rank == 1 else "done"
        c.text(530, y + 26, label, 20, col if not waiting else DIM, 650)


SHOTS = [(n, Image.open(ROOT / f"tools/hub/{n}.webp").convert("RGB")) for n in ("glance", "sweep", "curves", "slices", "images")]
LOOK = 2.6


def dashboard(c, t):
    k = min(int(t / LOOK), len(SHOTS) - 1)
    q = t - k * LOOK
    _, im = SHOTS[k]
    w, h = im.size
    c.rect(28, 22, 664, 340, "#151c26", 6)
    view = round(w * 324 / 640)
    top = round(max(0, h - view) * (ramp(q, 0.9, 1.1) if k == 2 else 0))
    part = Image.new("RGB", (w, view), "#151c26")
    part.paste(im.crop((0, top, w, min(h, top + view))), (0, 0))
    c.image(40, 30, 640, 324, part, alpha=ramp(q, 0, 0.25))


SCENES = {
    "launch": (launch, {"seconds": STEP * 4, "hold": 1.6, "fps": 15, "poster": 4.4, "says": [
        (0, "Run it here ..."), (STEP, "... or inside your Docker image"), (2 * STEP, "... or your Apptainer image"),
        (3 * STEP, "... or as a job on the cluster")]}),
    "campaign": (campaign, {"seconds": END + 1.6, "hold": 3, "fps": 15, "says": [
        (0, "One file lists every arm"), (1.5, "SLURM runs four at a time"), (3.2, "At the time limit, an arm resumes"),
        (END, "The finished arms are scored and ranked")]}),
    "dashboard": (dashboard, {"seconds": LOOK * 5, "hold": 0.6, "fps": 10, "colors": 200, "poster": 4.6, "says": [
        (0, "Every campaign and run at a glance"), (LOOK, "Score against acceleration"), (2 * LOOK, "Training and validation curves"),
        (3 * LOOK, "Scores slice by slice"), (4 * LOOK, "Images at every validation step")]}),
}
if __name__ == "__main__":
    main(SCENES, sys.argv[1:])
