# Masa and the Wolf — ماسة والذئب

A 30-second motion video (1080x1920 vertical, 30fps) telling the children's story of Masa and the Wolf, built with PIL + FFmpeg from AI-generated stills. Music only, no voiceover.

## Output

- `masa-wolf-30s.mp4` — 30.0s, 1080x1920, 30fps, H.264 + AAC (the MP4 itself is NOT stored in this repo; it is rendered locally).
- 5 scenes x 6.4s with 0.5s crossfades, Ken Burns slow zoom on each still, animated Arabic text overlays, pink progress bar.

## Scenes

| # | Time | Text on screen |
|---|------|----------------|
| 1 | 0:00-0:06 | ماسة والذئب (title) — في غابةٍ خضراءَ جميلة، كانت تعيش ماسة |
| 2 | 0:06-0:12 | وفجأةً... سمعت صوتاً خلف الشجرة! |
| 3 | 0:12-0:18 | كان ذئباً صغيراً لطيفاً... ابتسم وقال لا تخافي، أنا صديق! |
| 4 | 0:18-0:24 | لعبا معاً طوال اليوم وغنّيا تحت الشجرة الكبيرة |
| 5 | 0:24-0:30 | ومن يومها صار الذئب أفضل صديقٍ لماسة... فالصداقة أجمل هدية |

Characters: Masa — a cheerful 6-year-old cartoon girl with brown hair in a pink dress; the wolf — a friendly small grey wolf pup. Same characters in every scene.

## Files

- `render_text.py` — resizes the 5 scene stills to 1080x1920 and renders the Arabic text overlays (PIL raqm, Noto Sans Arabic Bold). Scene stills are named `media-generation-masa-wolf-scene-*.webp`.
- `build.sh` — Ken Burns zoompan segments, xfade chain, pink progress bar, looped music, renders `masa-wolf-30s.mp4`.

## Regenerating the scene images

The 5 scene images are NOT in this repo (large files). Regenerate them as cheerful children's storybook anime illustrations, vertical 9:16, no text:

1. Masa walking in a beautiful green forest.
2. The small friendly grey wolf pup peeking from behind a big tree; Masa surprised.
3. The wolf pup smiling warmly; Masa smiling back, no longer afraid.
4. Masa and the wolf pup playing and dancing under a big tree, butterflies around.
5. Masa and the wolf pup sitting together as best friends at sunset, warm golden sky.

Keep the same characters across scenes (Masa: brown hair, pink dress with white daisies, pink backpack; wolf: small grey pup).

## Build

Requirements: `ffmpeg`, `ffprobe`, Python 3 with Pillow (+ raqm), fonts `NotoSansArabic-Bold` and `DejaVuSans-Bold`, and a music file (the original build used the kinetic-reel music loop).

```bash
python3 render_text.py
bash build.sh
```

Arabic text rules (learned the hard way): draw text with PIL raqm (`direction=rtl, language=ar`), Noto Sans Arabic Bold; never draw emoji or the glyphs that render as boxes in Arabic fonts — use `...` (ASCII dots) instead of the single ellipsis character, and avoid `:` in on-screen text.

© Ayham Emad — story video for Masa and Kinda World.
