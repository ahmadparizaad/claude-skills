#!/usr/bin/env bash
# Turn one YouTube video into things an agent can "watch and hear":
#   sheets/sheet_NN.jpg  contact sheets, 2 frames/sec, timestamp burned in (12 frames per sheet = 6s)
#   cuts.txt             scene-cut timestamps
#   transcript.txt       whisper speech/vocalisation with timestamps
#   loudness.txt         loudness per 0.5s + silences (spikes = hits/SFX, music beds = steady level)
# Usage: watch.sh <url> <outdir>
set -euo pipefail
url="$1"; out="$2"
mkdir -p "$out/frames" "$out/sheets"
cd "$out"

yt-dlp -q --no-warnings -f "bv*[height<=720]+ba/b[height<=720]/b" --merge-output-format mp4 \
  --print-to-file "%(title)s | %(channel)s | %(duration)ss | %(view_count)s views" meta.txt \
  -o video.mp4 "$url"

ffmpeg -loglevel error -y -i video.mp4 \
  -vf "fps=2,scale=320:-2,drawtext=text='%{pts\:hms}':x=6:y=6:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.7" \
  frames/f_%04d.jpg
ffmpeg -loglevel error -y -pattern_type glob -i 'frames/f_*.jpg' -vf "tile=6x2" sheets/sheet_%02d.jpg

ffmpeg -hide_banner -i video.mp4 -vf "select='gt(scene,0.2)',showinfo" -f null - 2>&1 \
  | grep -o 'pts_time:[0-9.]*' | cut -d: -f2 | awk '{printf "cut at %.2fs\n",$1}' > cuts.txt || true

ffmpeg -loglevel error -y -i video.mp4 -vn -ac 1 -ar 16000 audio.wav
{
  echo "# loudness (dB RMS) every 0.5s; a jump of 10+ dB = impact/SFX/sting"
  ffmpeg -hide_banner -i audio.wav -af "asetnsamples=8000,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level" -f null - 2>&1 \
    | awk '/pts_time/{split($0,a,"pts_time:");t=a[2]} /RMS_level/{split($0,b,"=");printf "%6.1fs %6.1f dB\n",t,b[2]}'
  echo "# silences"
  ffmpeg -hide_banner -i audio.wav -af silencedetect=n=-40dB:d=0.3 -f null - 2>&1 | grep -o 'silence_[a-z]*: [0-9.]*' || true
} > loudness.txt

whisper audio.wav --model base --language en --output_format txt --output_dir whisper --verbose True --fp16 False 2>/dev/null \
  | grep -E '^\[' > transcript.txt || true

echo "done: $(cat meta.txt) | $(ls sheets | wc -l | tr -d ' ') sheets, $(wc -l < cuts.txt | tr -d ' ') cuts"
