#!/usr/bin/env bash
# Rebuild every GIF. Needs Python with pillow, numpy and matplotlib, npx, and a checkout of spectramr_io.
# The data-consistency scene also needs spectramr:  PY_SPECTRAMR=/path/to/venv/bin/python
set -euo pipefail
cd "$(dirname "$0")/.."
PY=${PY:-python}
IO=${IO:-../spectramr_io}
"$PY" tools/gifs_spectramr.py
"$PY" tools/gifs_io.py
"${PY_SPECTRAMR:-$PY}" tools/gif_physics.py
"$PY" tools/convert_webp.py "$IO/docs/images"
scans=(acceleration_masks coils data_path degradations patch_queue prefetch radial reconstruction speedup staging)
for name in "${scans[@]}"; do npx --yes gifsicle -b -O3 --lossy=80 "assets/gifs/$name.gif"; done
for name in system layers registry audit strategies plugins data_consistency io_layers partial_read; do
  npx --yes gifsicle -b -O3 "assets/gifs/$name.gif"
done
