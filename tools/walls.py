"""A wall of small squares, one per registered name, that fills up family by family."""

from gifkit import BLUE, CYAN, FILM, GREEN, GREY, ORANGE, RED, VIOLET, WELL, WHITE, YELLOW, mix, ramp

HUES = [GREEN, ORANGE, VIOLET, BLUE, CYAN, YELLOW, RED, "#ff8fd0", "#9be15d", "#8fb8ff"]


def wall(c, families, k, q, columns, pitch, noun):
    """Families before `k` are lit, family `k` is filling (`q` is 0..1); past the last one, everything shines."""
    last = k == len(families)
    lit = done = 0
    for i, (_, _, names) in enumerate(families):
        on = len(names) if i < k else round(len(names) * ramp(q, 0, 0.45)) if i == k else 0
        for j in range(len(names)):
            n = done + j
            shade = HUES[i] if i == k or last else mix(FILM, HUES[i], 0.5)
            x, y = 360 + (n % columns) * pitch, 24 + (n // columns) * pitch
            c.rect(x, y, pitch * 0.83, pitch * 0.83, shade if j < on else WELL, 3)
        done += len(names)
        lit += on
    c.head(692, 340, str(lit), 70, WHITE, anchor="rs")
    for line, y in zip(noun, (312, 340), strict=True):
        c.text(360, y, line, 22, GREY)
    if last:
        gap = 334 / len(families)
        for i, (name, _, names) in enumerate(families):
            c.text(28, 42 + i * gap, name, 21, HUES[i], 600)
            c.text(330, 42 + i * gap, str(len(names)), 21, WHITE, 600, anchor="rs")
