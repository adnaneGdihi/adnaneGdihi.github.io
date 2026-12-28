"""Write the four pages from the text in content.py:  python tools/build_pages.py

This file holds the layouts. Change words, captions and alt texts in content.py.
"""

import html

from content import ALT, FOOTER, NAV, PAGES
from gifkit import ROOT
from PIL import Image

BASE = "https://adnanegdihi.github.io/"


def film(name, caption):
    """One animation, clipped to the rail, with its caption and controls."""
    w, h = Image.open(ROOT / f"assets/gifs/{name}.gif").size
    return f"""<figure class="film">
<picture>
<source media="(prefers-reduced-motion: reduce)" srcset="assets/posters/{name}.webp">
<img src="assets/gifs/{name}.gif" width="{w}" height="{h}" loading="lazy" data-name="{name.replace("_", " ")}" alt="{html.escape(ALT[name])}">
</picture>
<figcaption><span>{caption}</span></figcaption>
</figure>"""


def shot(name, title, text, alt):
    """One gallery animation. It starts as its still; gallery.js plays it while it is on screen."""
    gif = f"assets/gifs/simulator/{name}.gif"
    w, h = Image.open(ROOT / gif).size
    words = html.escape(f"{title} {text} {name}".lower())
    return f"""<div class="scene" data-q="{words}">
<div class="text"><h3>{html.escape(title)}</h3></div>
<figure class="film shot">
<picture><img src="assets/posters/simulator/{name}.webp" data-gif="{gif}" width="{w}" height="{h}" loading="lazy" alt="{html.escape(alt)}"></picture>
<figcaption><span>{html.escape(text)}</span></figcaption>
</figure>
</div>"""


def gallery(shots):
    return '<div class="pair">\n' + "\n".join(shot(*s) for s in shots) + "\n</div>"


def code(text, cls=""):
    short = cls or ("" if "\n" in text else " short")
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


def cite(*items):
    """Citations as plain text and as BibTeX, each with its copy button."""
    out = []
    for theme, name, c in items:
        head = f'<h3 class="{theme}">{name}</h3>\n' if name else ""
        out.append(f"""<div>{head}{code(c["text"], " prose")}
<details><summary>BibTeX</summary>{code(c["bibtex"])}</details></div>""")
    return f'<div class="{"pair" if len(items) > 1 else "single"} cite">' + "\n".join(out) + "</div>"


def install(items):
    rows = "\n".join(f'<div><span class="{theme}">{name}</span>{code(cmd)}</div>' for theme, name, cmd in items)
    return f'<div class="install">{rows}</div>'


LAYOUTS = {"cite": cite, "wide": wide, "flipped": flipped, "pair": pair, "stepper": stepper, "gallery": gallery}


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
        links = ""
        for s in p["sections"]:
            if "id" not in s:
                continue
            count = sum(len(args[0]) for kind, *args in s["parts"] if kind == "gallery")
            links += f'<a href="#{s["id"]}">{s.get("short", s["title"])}{f" <span>{count}</span>" if count else ""}</a>'
        if "search" in p:  # hidden until gallery.js can answer it
            links += f'<input id="find" type="search" placeholder="{p["search"]}" aria-label="Search the animations" hidden>'
        toc = f'<nav class="toc" aria-label="On this page">{links}</nav>\n'
    scanner = '\n<script src="assets/scanner.js" defer></script>' if "kspace" in p["intro"] else ""
    if "script" in p:
        scanner += f'\n<script src="assets/{p["script"]}" defer></script>'
    intro = p["intro"]
    if "install" in p:
        intro = intro.replace("</div>", install(p["install"]) + "\n</div>", 1)
    body = "\n\n".join([*(section(s) for s in p["sections"]), *([p["outro"]] if "outro" in p else [])])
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
<meta name="theme-color" content="#18242c">
<link rel="icon" href="favicon.ico" sizes="32x32">
<link rel="icon" href="assets/img/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/img/touch-icon.png">
<link rel="preload" href="assets/fonts/familjen-grotesk-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/site.css">
<script src="assets/site.js" defer></script>{scanner}
</head>
<body class="{p["theme"]}">
<a class="skip" href="#main">Skip to content</a>
<header class="wrap top">
<a class="home" href="index.html"><img src="assets/img/icon.svg" width="40" height="40" alt="">spectraMR</a>
<nav aria-label="Main">{nav}</nav>
</header>
<main id="main" class="wrap">
{intro}
{toc}
{body}
</main>
{p.get("footer", FOOTER)}
</body>
</html>
"""
    (ROOT / p["file"]).write_text(out)


if __name__ == "__main__":
    for p in PAGES:
        page(p)
