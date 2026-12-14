f="$1"; src=/home/claude/ar/reels/unsaid/$f
ffmpeg -y -loglevel error -i "$src" -i /tmp/wm/wm.png -filter_complex "[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v]" -map "[v]" -map 0:a -c:v libx264 -crf 27 -maxrate 4M -bufsize 8M -preset veryfast -c:a copy -movflags +faststart "/tmp/wm/out_$f" && echo ok $f
