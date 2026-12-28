# adnanegdihi.github.io

Website for [spectraMR](https://github.com/adnaneGdihi/spectraMR) and
[spectramr_io](https://github.com/adnaneGdihi/spectramr_io): plain HTML, CSS and JavaScript. The built pages are
committed, so GitHub Pages serves the repository as it is.

    python -m http.server      # then open http://localhost:8000

| Path | What it is |
|---|---|
| `tools/content.py` | every heading, text, caption and alt text. **Edit this, not the HTML.** |
| `tools/build_pages.py` | the page layouts; writes `index.html`, `spectramr.html`, `spectramr-io.html` and `simulator.html` |
| `tools/gifkit.py` | the animation template: size, fonts, colours, sentence and progress bar |
| `tools/scenes_*.py`, `tools/scene_*.py` | the animations, one function each |
| `assets/gifs`, `assets/posters` | the animations, and the still shown when one is paused or motion is reduced |
| `tools/strategies.py` | the strategy names in the strategies animation; run it with spectramr installed to check them |
| `tools/solver_names.py` | the solver names in the solver animation; run it with spectramr_io installed to check them |
| `tools/hub/` | photographs of spectraMR's dashboard for its animation. `tools/demo_hub.py` builds the dashboard from invented runs and `tools/photograph_hub.mjs` takes the pictures |
| `assets/img/icon.svg` | the icon; `favicon.ico` and `assets/img/touch-icon.png` are drawn from it by `tools/draw_icons.mjs` |
| `assets/scanner.js` | the k-space demo on the first page |
| `tools/gallery.py` | the titles, descriptions and alt texts of the simulator page |
| `assets/gifs/simulator`, `assets/posters/simulator` | its animations and stills. They were made outside this repository: `tools/build.sh` does not redraw them |
| `assets/gallery.js` | playing, search and the enlarged view on the simulator page |

    tools/build.sh                                # pages only
    python tools/scenes_io.py speedup             # one animation
    tools/build.sh gifs                           # all animations, then the pages
    python tools/sheet.py sheet.png 4 speedup     # four frames of an animation side by side

Text inside an animation is at least 19 units high on a 720-unit frame, and `gifkit.py` refuses anything smaller, so
that it can be read on a phone. The dashboard photographs are the exception: their small print is not needed to follow them. So are the simulator animations, which do not use
`gifkit.py`: on a phone, enlarge one to read it.

## Publishing

The site is served at <https://adnanegdihi.github.io/>. GitHub Pages publishes every push to `main`, from the root of
the branch. Page links are relative; only `og:image` in the four pages holds an absolute address.

## Updating the facts

The counts on `spectramr.html` were measured on spectraMR 1.4.1 with the `mri` extra. Count again for a new release:
the commands are in the spectraMR README. The version in the citations of `tools/content.py` follows `CITATION.cff` in each project. Loader timings come from the spectramr_io README.

## Credits

The scans come from [M4Raw](https://doi.org/10.5281/zenodo.8056074) (Lyu et al., Scientific Data 10, 264, 2023),
CC BY 4.0. They were averaged, combined, cropped, resized, degraded and reconstructed. The scan pictures and measured values
in the loading and operations animations come from `docs/images` in spectramr_io (Apache 2.0). Fonts: Familjen Grotesk and Atkinson Hyperlegible, SIL Open Font License,
with the licence texts in `assets/fonts`.
