#!/usr/bin/env python3
"""Analyze candidate Wheels on the Bus recordings:
- vocal-band energy ratio (300-3400 Hz) per 0.5s window -> sung vs instrumental
- RMS envelope per 0.1s for the first 40s -> phrase boundaries for karaoke timing
Usage: python3 analyze_song.py <mp3>"""
import subprocess, sys, math, struct
import numpy as np

mp3 = sys.argv[1]
wav = "/tmp/analyze.wav"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", mp3,
                "-ac", "1", "-ar", "16000", wav], check=True)

import wave
w = wave.open(wav)
n = w.getnframes()
sr = w.getframerate()
data = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float64) / 32768.0
w.close()

def rms(a):
    return math.sqrt(float(np.mean(a ** 2))) if len(a) else 0.0

# vocal-band ratio over first 40s, in 0.5s windows
print(f"--- {mp3}  duration={n/sr:.1f}s ---")
win = int(sr * 0.5)
ratios = []
for i in range(0, min(int(40 * sr), n - win), win):
    seg = data[i:i + win]
    spec = np.abs(np.fft.rfft(seg * np.hanning(len(seg))))
    freqs = np.fft.rfftfreq(len(seg), 1 / sr)
    tot = spec.sum()
    vb = spec[(freqs >= 300) & (freqs <= 3400)].sum()
    ratios.append(vb / tot if tot else 0)
print("vocal-band ratio (300-3400Hz) first 40s, 0.5s windows:")
print(" ".join(f"{r:.2f}" for r in ratios))
print(f"mean vocal-band ratio: {np.mean(ratios):.2f}")

# RMS envelope 0.1s windows, first 40s -> phrase gaps
print("\nRMS envelope 0.1s (first 40s), *=loud(>0.08) .=quiet(<0.02):")
env = []
step = int(sr * 0.1)
for i in range(0, min(int(40 * sr), n - step), step):
    env.append(rms(data[i:i + step]))
line = ""
for j, e in enumerate(env):
    line += "*" if e > 0.08 else ("+" if e > 0.03 else ("." if e < 0.02 else "-"))
    if (j + 1) % 100 == 0:
        print(f"{(j+1)/10:5.1f}s {line}")
        line = ""
if line:
    print(f"      {line}")
# phrase gaps: runs of quiet (<0.02) lasting >= 0.3s
gaps = []
run = 0
for j, e in enumerate(env):
    if e < 0.02:
        run += 1
    else:
        if run >= 3:
            gaps.append((round((j - run) / 10, 1), round(j / 10, 1)))
        run = 0
print("\nquiet gaps >=0.3s (start-end s):", gaps[:20])
# overall loudness
print(f"overall RMS: {rms(data):.3f}  peak: {np.max(np.abs(data)):.3f}")
