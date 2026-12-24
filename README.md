# adnanegdihi.github.io

Website for [spectraMR](https://github.com/adnaneGdihi/spectraMR) and
[spectramr_io](https://github.com/adnaneGdihi/spectramr_io): plain HTML, CSS and JavaScript, with no build step.

    python -m http.server      # then open http://localhost:8000

| Path | What it is |
|---|---|
| `index.html`, `spectramr.html`, `spectramr-io.html` | the pages; the header and footer are repeated in each |
| `assets/gifs`, `assets/posters` | the animations, and the still shown when one is paused or motion is reduced |
| `assets/scanner.js` | the k-space demo on the first page |
| `tools/` | scripts that draw the GIFs; `tools/build_gifs.sh` rebuilds them all |

## Publishing

The site is served at <https://adnanegdihi.github.io/>. GitHub Pages publishes every push to `main`, from the root of
the branch. Page links are relative; only `og:image` in the three pages holds an absolute address.

## Updating the facts

The counts on `spectramr.html` were measured on spectraMR 1.4.1 with the `mri` extra. Count again for a new release:
the commands are in the spectraMR README. Loader timings come from the spectramr_io README.

## Credits

The scans come from [M4Raw](https://doi.org/10.5281/zenodo.8056074) (Lyu et al., Scientific Data 10, 264, 2023),
CC BY 4.0. They were averaged, combined, resized, degraded and reconstructed. Ten animations are converted from
`docs/images` in spectramr_io (Apache 2.0). Fonts: Familjen Grotesk and Atkinson Hyperlegible, SIL Open Font License,
with the licence texts in `assets/fonts`.
