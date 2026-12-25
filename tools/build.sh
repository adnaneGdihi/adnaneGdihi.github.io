#!/usr/bin/env bash
# Rebuild the pages, or with "gifs" every animation first:  tools/build.sh [gifs]
# Needs Python with pillow and numpy. The animations also need npx, a checkout of spectramr_io (IO=...) and, for the
# data-consistency and degradation-chain scenes, a Python that has spectramr (PY_SPECTRAMR=...).
set -euo pipefail
cd "$(dirname "$0")/.."
PY=${PY:-python}
export IO=${IO:-../spectramr_io}
GIFSICLE=${GIFSICLE:-npx --yes gifsicle}
if [[ ${1:-} == gifs ]]; then
  "$PY" tools/scenes_spectramr.py & a=$!
  "$PY" tools/scenes_io.py & b=$!
  "$PY" tools/scenes_scans.py & c=$!
  "${PY_SPECTRAMR:-$PY}" tools/scene_physics.py & d=$!
  "$PY" tools/scenes_cluster.py & e=$!
  "${PY_SPECTRAMR:-$PY}" tools/scene_chain.py & f=$!
  for job in $a $b $c $d $e $f; do wait "$job"; done
  $GIFSICLE -b -O3 assets/gifs/*.gif
  "$PY" tools/social.py
fi
"$PY" tools/build_pages.py
