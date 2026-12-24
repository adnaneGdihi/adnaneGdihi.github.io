"""Write the three pages from the text in content.py:  python tools/build_pages.py

This file holds the layouts. Change words, captions and alt texts in content.py.
"""

import html

from content import ALT, FOOTER, NAV, PAGES
from gifkit import ROOT
from PIL import Image

BASE = "https://adnanegdihi.github.io/"


def film(name, caption):
    """One animation, clipped to the lightbox, with its caption and controls."""
    w, h = Image.open(ROOT / f"assets/gifs/{name}.gif").size
    return f"""<figure class="film">
<picture>
<source media="(prefers-reduced-motion: reduce)" srcset="assets/posters/{name}.webp">
<img src="assets/gifs/{name}.gif" width="{w}" height="{h}" loading="lazy" data-name="{name.replace("_", " ")}" alt="{html.escape(ALT[name])}">
</picture>
<figcaption><span>{caption}</span></figcaption>
</figure>"""


def code(text):
    short = "" if "\n" in text else " short"
    return f'<div class="code{short}"><pre tabindex="0"><code>{html.escape(text)}</code></pre></div>'


def scene(s, tag="div", cls=""):
    """A heading, its text and its animation. The class decides how they are placed."""
    return f"""<{tag} class="scene{cls}">
<div class="text"><h3>{s["title"]}</h3>
{s["text"]}</div>
{film(s["film"], s["caption"])}
</{tag}>"""


def wide(s):
    return scene(s, cls=" wide")


def flipped(s):
    return scene(s, cls=" wide flip")


def pair(*scenes):
    return '<div class="pair">\n' + "\n".join(scene(s) for s in scenes) + "\n</div>"


def stepper(*scenes):
    """All steps are plain list items; site.js turns them into one stage with a list of steps beside it."""
    return '<ol class="steps">\n' + "\n".join(scene(s, "li") for s in scenes) + "\n</ol>"


LAYOUTS = {"wide": wide, "flipped": flipped, "pair": pair, "stepper": stepper}


def section(s):
    ident = f' id="{s["id"]}"' if "id" in s else ""
    parts = [f"<section{ident}>", f"<h2>{s['title']}</h2>"]
    for kind, *args in s["parts"]:
        if kind == "html":
            parts.append(args[0])
        elif kind == "code":
            parts.append(code(args[0]))
        else:
            parts.append(LAYOUTS[kind](*args))
    return "\n".join([*parts, "</section>"])


def page(p):
    here = ' aria-current="page"'
    nav = "".join(f'<a href="{url}"{here if url == p["file"] else ""}>{name}</a>' for url, name in NAV)
    toc = ""
    if p["toc"]:
        links = "".join(f'<a href="#{s["id"]}">{s.get("short", s["title"])}</a>' for s in p["sections"] if "id" in s)
        toc = f'<nav class="toc" aria-label="On this page">{links}</nav>\n'
    scanner = '\n<script src="assets/scanner.js" defer></script>' if "kspace" in p["intro"] else ""
    body = "\n\n".join(section(s) for s in p["sections"])
    out = f"""<!doctype html>
<!-- Written by tools/build_pages.py. Edit tools/content.py instead. -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{p["title"]}</title>
<meta name="description" content="{p["description"]}">
<meta property="og:title" content="{p["title"]}">
<meta property="og:description" content="{p["description"]}">
<meta property="og:image" content="{BASE}assets/img/social.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#e3ecef">
<link rel="icon" href="assets/img/icon.svg">
<link rel="preload" href="assets/fonts/familjen-grotesk-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/site.css">
<script src="assets/site.js" defer></script>{scanner}
</head>
<body class="{p["theme"]}">
<a class="skip" href="#main">Skip to content</a>
<header class="wrap top">
<a class="home" href="index.html">spectraMR</a>
<nav aria-label="Main">{nav}</nav>
</header>
<main id="main" class="wrap">
{p["intro"]}
{toc}
{body}
</main>
{FOOTER}
</body>
</html>
"""
    (ROOT / p["file"]).write_text(out)


if __name__ == "__main__":
    for p in PAGES:
        page(p)
