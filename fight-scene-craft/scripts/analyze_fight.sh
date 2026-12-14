#!/usr/bin/env bash
# Frame-by-frame breakdown of a reference fight scene.
# Usage: analyze_fight.sh <youtube-url|video-file> <out-dir> [end-seconds] [burst-start] [burst-len]
#   end-seconds : trim end cards (default: full length)
#   burst-start : start of a 12 fps strip for the densest action (default: none)
#   burst-len   : length of that strip in seconds (default 12)
# Output in <out-dir>: video.mp4, cuts.txt, shots.txt (stats), sheets/ (4 fps, 7.5 s per sheet),
#   burst/ (12 fps), rms.txt (loudness every 0.5 s, dB).
# Read sheets/ with the Read tool; they are the "frame by frame" view.
set -euo pipefail

SRC=${1:?source url or file}; OUT=${2:?out dir}; END=${3:-}; BURST=${4:-}; BLEN=${5:-12}
mkdir -p "$OUT/sheets" "$OUT/burst"
V="$OUT/video.mp4"

if [[ -f "$SRC" ]]; then cp "$SRC" "$V"
else yt-dlp -q -f "bv*[height<=720]+ba/b[height<=720]" --merge-output-format mp4 --no-playlist -o "$V" "$SRC"
fi

if [[ -z "$END" ]]; then END=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V"); fi

# Cuts. Do NOT add -v error: it hides showinfo and returns zero cuts.
# Threshold 0.15 catches fast action cuts; motion blur adds some false positives.
ffmpeg -hide_banner -t "$END" -i "$V" -vf "select='gt(scene,0.15)',showinfo" -f null - 2>&1 \
  | grep -o 'pts_time:[0-9.]*' | cut -d: -f2 > "$OUT/cuts.txt"

python3 -I - "$OUT/cuts.txt" "$END" > "$OUT/shots.txt" <<'EOF'
import sys
end = float(sys.argv[2])
cuts = [0.0] + [float(x) for x in open(sys.argv[1]) if x.strip()] + [end]
merged = [cuts[0]]
for t in cuts[1:]:
    if t - merged[-1] > 0.15:  # merge flash-frame doubles
        merged.append(t)
lens = [b - a for a, b in zip(merged, merged[1:])]
print(f"{len(lens)} shots, avg {sum(lens)/len(lens):.2f}s, min {min(lens):.2f}s, max {max(lens):.2f}s")
print("per 10 s window (shots / avg length) - fast windows are the fights:")
for w in range(0, int(end) + 1, 10):
    seg = [l for a, l in zip(merged, lens) if w <= a < w + 10]
    if seg:
        print(f"  {w:>4}-{w+10:<4} n={len(seg):>2} avg={sum(seg)/len(seg):.2f}s")
print("cut times:", " ".join(f"{t:.2f}" for t in merged))
EOF

ffmpeg -v error -t "$END" -i "$V" -vf "fps=4,scale=320:-1,drawtext=text='%{pts\:hms}':x=4:y=4:fontsize=18:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=6x5" "$OUT/sheets/s_%02d.jpg"

if [[ -n "$BURST" ]]; then
  ffmpeg -v error -ss "$BURST" -t "$BLEN" -i "$V" -vf "fps=12,scale=240:-1,drawtext=text='%{pts\:hms}':x=3:y=3:fontsize=13:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=8x6" "$OUT/burst/b_%02d.jpg"
fi

# Loudness every 0.5 s (assumes 48 kHz audio). Look for near-silence dips (< -30 dB) in action: they mark phase changes.
ffmpeg -hide_banner -t "$END" -i "$V" -af "aresample=48000,asetnsamples=24000,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level" -f null - 2>&1 \
  | grep -E 'pts_time|RMS_level' | paste - - \
  | awk '{split($0,a,"pts_time:"); split(a[2],b," "); split($0,c,"RMS_level="); printf "%.1f %.0f\n", b[1], c[2]}' > "$OUT/rms.txt"

cat "$OUT/shots.txt"
echo "quiet dips (< -30 dB):"; awk '$2 < -30 {printf "  %ss %sdB\n", $1, $2}' "$OUT/rms.txt"
echo "sheets: $(ls "$OUT/sheets" | wc -l | tr -d ' ')  burst: $(ls "$OUT/burst" | wc -l | tr -d ' ')"
