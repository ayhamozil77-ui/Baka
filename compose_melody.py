#!/usr/bin/env python3
"""Compose a cheerful music-box rendition of the public-domain melody
'Wheels on the Bus' (traditional children's song) as a 30s stereo WAV.
Pure stdlib: wave + math. No downloads, no paid services."""
import math
import wave

SR = 44100
OUT = "/home/hatch/workspace/video-studio/remotion/public/wheels-melody.wav"

# note frequencies (Hz), C major, A4 = 440
F = {
    "C4": 261.63, "D4": 293.66, "E4": 329.63, "F4": 349.23, "G4": 392.00,
    "A4": 440.00, "B4": 493.88,
    "C5": 523.25, "D5": 587.33, "E5": 659.25, "F5": 698.46, "G5": 783.99,
    "A5": 880.00,
}

# (note, duration_seconds) -- one verse of the song
VERSE = [
    ("C5", 0.5), ("F5", 0.5), ("F5", 0.5), ("F5", 0.5), ("E5", 0.5), ("F5", 0.5), ("G5", 0.5),
    ("A5", 0.5), ("G5", 0.5), ("F5", 0.5), ("E5", 0.5), ("D5", 0.5), ("E5", 0.5), ("F5", 0.5),
    ("C5", 0.5), ("F5", 0.5), ("F5", 0.5), ("F5", 0.5), ("E5", 0.5), ("F5", 0.5), ("G5", 0.5),
    ("A5", 0.5), ("G5", 0.5), ("F5", 0.5), ("E5", 0.5), ("D5", 0.5), ("C5", 1.0),
]

# Timeline (seconds): intro 0-1, verse1 1-15, verse2 15-29, outro chord 29-30
events = []  # (start, note, dur, gain)
t = 0.0
for n, d in [("C5", 0.33), ("E5", 0.33), ("G5", 0.34)]:
    events.append((t, n, d, 0.5))
    t += d
for verse_start in (1.0, 15.0):
    tt = verse_start
    for n, d in VERSE:
        events.append((tt, n, d, 0.9))
        tt += d
# soft bass roots under each phrase (C / F / C / G)
for start, root in [(1.0, "C4"), (4.5, "F4"), (8.0, "C4"), (11.5, "G4"),
                    (15.0, "C4"), (18.5, "F4"), (22.0, "C4"), (25.5, "G4")]:
    events.append((start, root, 3.5, 0.22))
# outro chord
for n in ("C5", "E5", "G5"):
    events.append((29.0, n, 1.0, 0.45))

DUR = 30.0
N = int(SR * DUR)


def note_wave(freq, dur, gain, sr=SR):
    """Music-box tone: sine + soft harmonics, exponential decay."""
    n = int(sr * dur)
    out = []
    for i in range(n):
        x = i / sr
        env = math.exp(-3.0 * x / max(dur, 0.05))
        v = (math.sin(2 * math.pi * freq * x)
             + 0.35 * math.sin(2 * math.pi * freq * 2 * x)
             + 0.12 * math.sin(2 * math.pi * freq * 3 * x))
        out.append(v * env * gain)
    return out


mix = [0.0] * N
for start, note, dur, gain in events:
    w = note_wave(F[note], dur, gain)
    s0 = int(start * SR)
    for i, v in enumerate(w):
        if s0 + i < N:
            mix[s0 + i] += v

# gentle overall fade in/out + normalize
peak = max(abs(v) for v in mix) or 1.0
scale = 0.85 / peak
with wave.open(OUT, "wb") as wf:
    wf.setnchannels(2)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    frames = bytearray()
    for i, v in enumerate(mix):
        tsec = i / SR
        f = 1.0
        if tsec < 0.1:
            f = tsec / 0.1
        if tsec > DUR - 0.8:
            f = max(0.0, (DUR - tsec) / 0.8)
        s = max(-1.0, min(1.0, v * scale * f))
        iv = int(s * 32767)
        frames += iv.to_bytes(2, "little", signed=True) * 2
    wf.writeframes(bytes(frames))

print("wrote", OUT)
