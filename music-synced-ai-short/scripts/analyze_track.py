"""Timing analysis for a music track. Usage: python -I analyze_track.py <track.wav> <out.json>"""
import json
import sys

import numpy as np
import librosa
import scipy.signal as sig

wav_path, out_path = sys.argv[1], sys.argv[2]
SR = 22050
y, sr = librosa.load(wav_path, sr=SR, mono=True)
duration = len(y) / sr
hop = 512
fps = sr / hop

# Tempo and beats
onset_env = librosa.onset.onset_strength(y=y, sr=sr, hop_length=hop)
tempo, beat_frames = librosa.beat.beat_track(onset_envelope=onset_env, sr=sr, hop_length=hop, units="frames")
tempo_val = float(np.atleast_1d(tempo)[0])
beat_times = librosa.frames_to_time(beat_frames, sr=sr, hop_length=hop)
bar_starts = beat_times[::4]

# Onset peaks (strong transients)
onset_frames = librosa.onset.onset_detect(onset_envelope=onset_env, sr=sr, hop_length=hop, backtrack=False)
onset_times = librosa.frames_to_time(onset_frames, sr=sr, hop_length=hop)
env_norm = onset_env / (onset_env.max() + 1e-9)
peak_idx, _ = sig.find_peaks(env_norm, height=0.5, distance=int(0.4 * fps))
onset_peaks = [{"t": round(float(librosa.frames_to_time(i, sr=sr, hop_length=hop)), 2),
                "strength": round(float(env_norm[i]), 3)} for i in peak_idx]

# RMS per second (full band and bass band)
rms = librosa.feature.rms(y=y, frame_length=2048, hop_length=hop)[0]
rms_t = librosa.frames_to_time(np.arange(len(rms)), sr=sr, hop_length=hop)
sos_lo = sig.butter(4, 150, btype="lowpass", fs=sr, output="sos")
y_bass = sig.sosfiltfilt(sos_lo, y)
rms_bass = librosa.feature.rms(y=y_bass, frame_length=2048, hop_length=hop)[0]
rms_db = librosa.amplitude_to_db(rms, ref=np.max)
per_sec = []
for s in range(int(duration)):
    m = (rms_t >= s) & (rms_t < s + 1)
    if m.any():
        per_sec.append({"s": s, "rms_db": round(float(rms_db[m].mean()), 1),
                        "bass_rms": round(float(rms_bass[m].mean()), 5)})

# Section boundaries: agglomerative clustering on chroma + MFCC
chroma = librosa.feature.chroma_cqt(y=y, sr=sr, hop_length=hop)
mfcc = librosa.feature.mfcc(y=y, sr=sr, hop_length=hop, n_mfcc=20)
feat = np.vstack([librosa.util.normalize(chroma, axis=0), librosa.util.normalize(mfcc, axis=0)])
feat = librosa.feature.stack_memory(feat, n_steps=8)
n_segments = 9
bound_frames = librosa.segment.agglomerative(feat, n_segments)
bound_times = librosa.frames_to_time(bound_frames, sr=sr, hop_length=hop)
edges = [0.0] + [float(t) for t in bound_times[1:]] + [duration]
edges = sorted(set(round(e, 2) for e in edges))
sections = []
for a, b in zip(edges[:-1], edges[1:]):
    m = (rms_t >= a) & (rms_t < b)
    seg_db = float(rms_db[m].mean()) if m.any() else float("nan")
    seg_bass = float(rms_bass[m].mean()) if m.any() else 0.0
    # trend: slope of rms_db across section
    if m.sum() > 4:
        slope = float(np.polyfit(rms_t[m] - a, rms_db[m], 1)[0]) * (b - a)
    else:
        slope = 0.0
    sections.append({"start": a, "end": b, "len": round(b - a, 2),
                     "rms_db": round(seg_db, 1), "bass_rms": round(seg_bass, 5),
                     "change_db": round(slope, 1),
                     "bars": round((b - a) / (60.0 / tempo_val * 4), 1)})

# Hit moments: sharp rise in bass+full energy over a 60 ms window
win = int(0.06 * sr)
e_full = np.sqrt(sig.fftconvolve(y ** 2, np.ones(win) / win, mode="same").clip(0))
e_bass = np.sqrt(sig.fftconvolve(y_bass ** 2, np.ones(win) / win, mode="same").clip(0))
step = int(0.01 * sr)
ef = e_full[::step]
eb = e_bass[::step]
ef_rise = np.maximum(np.diff(ef, prepend=ef[0]), 0) / (ef.max() + 1e-9)
eb_rise = np.maximum(np.diff(eb, prepend=eb[0]), 0) / (eb.max() + 1e-9)
score = 0.5 * ef_rise + 0.5 * eb_rise
pk, props = sig.find_peaks(score, distance=int(1.0 / 0.01), height=0.05)
order = np.argsort(score[pk])[::-1][:15]
hits = []
for i in sorted(pk[order]):
    t = i * 0.01
    hits.append({"t": round(float(t), 2), "score": round(float(score[i]), 3),
                 "bass_jump": round(float(eb_rise[i]), 3), "full_jump": round(float(ef_rise[i]), 3),
                 "level_db": round(float(20 * np.log10(ef[i] + 1e-9)), 1)})

result = {
    "duration": round(duration, 2),
    "tempo_bpm": round(tempo_val, 2),
    "beat_count": int(len(beat_times)),
    "beats": [round(float(b), 2) for b in beat_times],
    "bar_starts": [round(float(b), 2) for b in bar_starts],
    "onset_peaks": onset_peaks,
    "per_second": per_sec,
    "sections": sections,
    "hits": hits,
    "rms_db_global_max": round(float(rms_db.max()), 1),
}
with open(out_path, "w") as f:
    json.dump(result, f)

print(f"duration={duration:.2f}s tempo={tempo_val:.2f} beats={len(beat_times)} bars={len(bar_starts)}")
print("SECTIONS:")
for s in sections:
    print(s)
print("HITS:")
for h in hits:
    print(h)
print("ONSET_PEAKS (top by strength):", sorted(onset_peaks, key=lambda d: -d["strength"])[:20])
