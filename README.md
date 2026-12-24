# adnanegdihi.github.io

Website for [spectraMR](https://github.com/adnaneGdihi/spectraMR) and
[spectramr_io](https://github.com/adnaneGdihi/spectramr_io): plain HTML, CSS and JavaScript. The built pages are
committed, so GitHub Pages serves the repository as it is.

    python -m http.server      # then open http://localhost:8000

| Path | What it is |
|---|---|
| `tools/content.py` | every heading, text, caption and alt text. **Edit this, not the HTML.** |
| `tools/build_pages.py` | the page layouts; writes `index.html`, `spectramr.html` and `spectramr-io.html` |
| `tools/gifkit.py` | the animation template: size, fonts, colours, sentence and progress bar |
| `tools/scenes_*.py`, `tools/scene_physics.py` | the animations, one function each |
| `assets/gifs`, `assets/posters` | the animations, and the still shown when one is paused or motion is reduced |
| `assets/scanner.js` | the k-space demo on the first page |

    tools/build.sh                                # pages only
    python tools/scenes_io.py speedup             # one animation
    tools/build.sh gifs                           # all animations, then the pages
    python tools/sheet.py sheet.png 4 speedup     # four frames of an animation side by side

Text inside an animation is at least 19 units high on a 720-unit frame, and `gifkit.py` refuses anything smaller, so
that it can be read on a phone.

## Publishing

The site is served at <https://adnanegdihi.github.io/>. GitHub Pages publishes every push to `main`, from the root of
the branch. Page links are relative; only `og:image` in the three pages holds an absolute address.

## Updating the facts

The counts on `spectramr.html` were measured on spectraMR 1.4.1 with the `mri` extra. Count again for a new release:
the commands are in the spectraMR README. Loader timings come from the spectramr_io README.

## Credits

The scans come from [M4Raw](https://doi.org/10.5281/zenodo.8056074) (Lyu et al., Scientific Data 10, 264, 2023),
CC BY 4.0. They were averaged, combined, cropped, resized, degraded and reconstructed. The scan pictures and measured values
in the loading and operations animations come from `docs/images` in spectramr_io (Apache 2.0). Fonts: Familjen Grotesk and Atkinson Hyperlegible, SIL Open Font License,
with the licence texts in `assets/fonts`.
