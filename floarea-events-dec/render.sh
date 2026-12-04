#!/bin/bash
# Render the 20 tiles from index.html?tile=N into tiles/NN.png
cd "$(dirname "$0")"
for n in $(seq 1 20); do "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --disable-gpu --hide-scrollbars --user-data-dir="${TMPDIR:-/tmp}/fl-chr" --window-size=648,810 --virtual-time-budget=6000 --screenshot="tiles/$(printf %02d $n).png" "file://$PWD/index.html?tile=$n" 2>/dev/null; done
