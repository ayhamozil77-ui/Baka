# Masa & Kinda — Train Song Clip (مسا وكندا)

A sweet ~30-second vertical anime clip of Ayham's two daughters, Masa (6) and
Kinda (2), riding a moving train and singing "Wheels on the Bus".

## Scenes (1080x1920, 30 fps, H.264 + AAC, 30 s)

| Time | Scene |
| ---- | ----- |
| 0:00–0:01 | Opening title card "مسا وكندا" |
| 0:01–0:08 | Scene 1 — the girls wave from the train window, train moving |
| 0:08–0:15 | Scene 2 — inside the train, singing, countryside passing the windows |
| 0:15–0:22 | Scene 3 — close-up singing, karaoke lyrics on screen, train wheels spinning |
| 0:22–0:28 | Scene 4 — arrival at sunset, girls waving bye-bye |
| 0:28–0:30 | Ending title card "مسا وكندا" |

## Audio

"Wheels on the Bus" is a traditional children's song with a public-domain
melody. The audio track is a cheerful music-box rendition composed in code
(`compose_melody.py`, pure Python stdlib, no downloads, no paid services,
no ElevenLabs): two verses of the melody in C major with a soft bass line,
30 seconds. Karaoke lyrics appear on screen timed to the melody phrases.

## Animated lip-sync

There is no real lip-sync tool on this machine (no GPU, no Wav2Lip), so the
girls' mouths are playful animated anime mouth overlays: a skin-tone patch
covers the painted mouth and a dark-red mouth with a pink tongue opens and
closes on every note of the melody (0.5 s per note), synced to the song's
rhythm. It is rhythmic open/close synced to the song — NOT literal
word-for-word lip-sync. Mouth positions were measured from the scene images
with crosshair checks on the source frames.

## Motion

- Ken Burns zoom + slow pan + gentle train rocking (rotate ±0.35°) on every scene
- Speed lines drifting across scenes 1 and 4
- Two rotating spoke overlays on the painted train wheels in scene 3
  (120°/s, aligned to the wheel hubs)

## Files

- `MasaKindaTrain.jsx` — Remotion composition (register in `Root.jsx`)
- `compose_melody.py` — generates `wheels-melody.wav` (30 s, stereo)
- `make_title_cards.py` — PIL + raqm title cards "مسا وكندا" (opening + ending)
- `build.sh` — render command
- Scene images (`mk-scene1.webp` … `mk-scene4.webp`), title cards and the
  final MP4 are **not** in this repo push: the GitHub connector only accepts
  text files, so binary assets cannot be pushed through it. They live in the
  local project folder `~/workspace/your_files/masa-kinda-anime/`.

## Build

```bash
cd ~/workspace/video-studio/remotion
# assets in public/: mk-scene1..4.webp, title-open.png, title-end.png, wheels-melody.wav
npx remotion render src/index.js MasaKindaTrain \
  ~/workspace/your_files/masa-kinda-anime/masa-kinda-anime-v1.mp4
```

## Character references

The four scene images were generated from the girls' real photos, which their
father sent himself for this clip only. The photos are used as character
references for this clip only and are never shared anywhere else.
