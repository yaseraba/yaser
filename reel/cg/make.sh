#!/bin/bash
# usage: make.sh PYTHON_WITH_BPY FRAMES_DIR OUT.mp4   (renders missing frames, ~1 h on 4 cores)
set -e; cd "$(dirname "$0")"; "$1" film.py "$2" 720 12 0:119; W=$(mktemp -d); python3 film_audio.py "$W/a.wav"
ffmpeg -v error -y -framerate 24 -i "$2/%04d.png" -i "$W/a.wav" -filter_complex "[0:v]format=gbrp,scale=1080:1920:flags=lanczos,split[a][b];[b]gblur=sigma=22[g];[a][g]blend=all_mode=screen:all_opacity=0.13,unsharp=5:5:0.45,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]" -map "[v]" -map 1:a \
 -c:v libx264 -preset slow -crf 14 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -t 5 -movflags +faststart "$W/o.mp4"; mv "$W/o.mp4" "$3"
