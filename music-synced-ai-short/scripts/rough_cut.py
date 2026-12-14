"""Rough cut for Desi Iron Man Part 1: trim each clip to its beat slot, lay the track under it."""
import subprocess, sys
from pathlib import Path

SRC = Path.home() / "flow-mcp-out/DesiIronMan"
OUT = SRC / "rough-cut"
TRACK = Path(sys.argv[1])
FPS = 24
CLIP_FRAMES = 72  # every clip is 3.03 s at 24 fps; use the first 72 frames

# (shot, scene, slot_start, slot_end, in_point_s or None=centre, reverse)
SHOTS = [
    (1, 23, 0.00, 3.07, 0, False), (2, 24, 3.07, 5.99, None, False),
    (3, 25, 5.99, 8.92, None, False), (4, 26, 8.92, 11.82, None, False),
    (5, 27, 11.82, 14.77, None, False), (6, 28, 14.77, 17.69, None, False),
    (7, 29, 17.69, 20.60, None, False), (8, 30, 20.60, 23.55, None, False),
    (9, 31, 23.55, 26.49, None, False), (10, 32, 26.49, 29.40, None, False),
    (11, 33, 29.40, 32.28, None, True), (12, 34, 32.28, 35.22, None, False),
    (13, 63, 35.22, 36.02, 2.2, False),   # helmet settles right on the cut to the drop
    (14, 64, 36.02, 37.50, 1.375, False),   # filament switches on on the drop
    (15, 38, 37.50, 39.00, 0.7, False),   # goggles light up
    (16, 65, 39.00, 40.44, 1.0, False),   # the rise
    (17, 40, 40.44, 42.56, 0.375, False),   # shutter burst on the hit
    (18, 41, 42.56, 44.05, 0.5, False),
    (19, 66, 44.05, 46.97, None, False),
    (20, 67, 46.97, 48.44, 0.6, False),   # wobble
    (21, 68, 48.44, 49.90, 0.8, False),   # steam whistle
    (22, 69, 49.90, 52.83, None, False),
    (23, 70, 52.83, 55.09, 0.7, False),
    (24, 71, 55.09, 56.60, 0, False),     # punch lands on the hit
    (25, 83, 56.60, 58.68, 0.5, False),
    (26, 73, 58.68, 61.60, None, False), (27, 74, 61.60, 64.53, None, False),
    (28, 75, 64.53, 67.45, None, False), (29, 76, 67.45, 70.38, None, False),
    (30, 77, 70.38, 73.31, None, False), (31, 78, 73.31, 76.23, None, False),
    (32, 79, 76.23, 80.05, 0, False),     # 3.82 s slot: slowed to fit
    (33, 80, 80.05, 82.08, 0.96, False),   # core flare on the hit
    (34, 81, 82.08, 85.01, None, False), (35, 82, 85.01, 88.00, None, False),
]


def run(cmd):
    subprocess.run(cmd, check=True)


def segment(shot, scene, start, end, in_s, reverse, path):
    frames = round(end * FPS) - round(start * FPS)
    vf = []
    if frames > CLIP_FRAMES:  # slot longer than the clip: slow it down
        vf.append(f"setpts=PTS*{frames / CLIP_FRAMES:.4f}")
        in_f = 0
    else:
        in_f = round((CLIP_FRAMES - frames) / 2) if in_s is None else round(in_s * FPS)
        in_f = min(in_f, CLIP_FRAMES - frames)
        vf.append(f"trim=start_frame={in_f}:end_frame={in_f + frames},setpts=PTS-STARTPTS")
    if reverse:
        vf.append("reverse")
    vf += [f"fps={FPS}", "setsar=1", "format=yuv420p"]
    run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(SRC / f"scene-{scene}.mp4"), "-an",
         "-vf", ",".join(vf), "-frames:v", str(frames),
         "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-r", str(FPS), str(path)])
    return frames


def main():
    seg_dir = OUT / "segments"
    seg_dir.mkdir(parents=True, exist_ok=True)
    lines, total = [], 0
    for s in SHOTS:
        p = seg_dir / f"shot{s[0]:02d}.mp4"
        total += segment(*s, p)
        lines.append(f"file '{p}'")
    concat = seg_dir / "list.txt"
    concat.write_text("\n".join(lines) + "\n")
    video = seg_dir / "video.mp4"
    run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(concat),
         "-c", "copy", str(video)])
    final = OUT / "DesiIronMan_Part1_roughcut.mp4"
    run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(video), "-i", str(TRACK),
         "-filter_complex", "[1:a]atrim=0:88,afade=t=out:st=86.5:d=1.5[a]",
         "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k",
         "-shortest", str(final)])
    print(f"{len(SHOTS)} shots, {total} frames = {total / FPS:.2f} s -> {final}")


if __name__ == "__main__":
    main()
