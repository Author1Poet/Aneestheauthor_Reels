cd "$(dirname "$0")"
for ep in "$@"; do
  n=$(python3 -c "import film3;film3.load('$ep');print(int(film3.TOTAL*30))"); h=$((n/2))
  python3 film3.py $ep render out/${ep}_a.mp4 0 $h & python3 film3.py $ep render out/${ep}_b.mp4 $h $n & wait
  printf "file '${ep}_a.mp4'\nfile '${ep}_b.mp4'\n" > out/$ep.txt
  ffmpeg -y -loglevel error -f concat -safe 0 -i out/$ep.txt -c copy out/${ep}_raw.mp4
  python3 film_audio3.py $ep out/${ep}_sfx.wav 0 0
  python3 film_audio3.py $ep out/${ep}_music.wav 1 0
  slug=$(python3 -c "import importlib;print(importlib.import_module('$ep').EP['slug'])"); num=${ep#ep}
  for v in sfx:ReadyForTrendingAudio:0.35 music:WithOriginalMusic:1.0; do a=${v%%:*}; r=${v#*:}; nm=${r%%:*}; vol=${r##*:}
   ffmpeg -y -loglevel error -loop 1 -framerate 30 -t 0.7 -i out/Unsaid_Ep${num}_Cover.png -i out/${ep}_raw.mp4 -i out/${ep}_$a.wav \
    -i /tmp/claude-0/-home-claude/a278b336-c35c-5d80-b540-23aad7c40f22/scratchpad/w/wm.png -filter_complex "[0:v]scale=1080:1920,format=yuv420p,setsar=1[c];[1:v]format=yuv420p,setsar=1[v];[c][v]concat=n=2:v=1:a=0[o0];[o0][3:v]overlay=0:0:format=auto,format=yuv420p[o];[2:a]adelay=700|700,volume=$vol[a]" \
    -map "[o]" -map "[a]" -c:v libx264 -crf 27 -maxrate 4M -bufsize 8M -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart out/${slug}_WithCover_$nm.mp4
  done
  echo done $ep >> out/pipe5.log
done
