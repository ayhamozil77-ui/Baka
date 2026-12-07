#!/usr/bin/env bash
# Render the Masa & Kinda train clip (1080x1920, 30 fps, 30 s).
# Run from anywhere; assets must be in ~/workspace/video-studio/remotion/public/:
#   mk-scene1..4.webp, title-open.png, title-end.png, wheels-melody.wav
set -e
cd ~/workspace/video-studio/remotion
python3 ~/workspace/your_files/masa-kinda-anime/compose_melody.py
python3 ~/workspace/your_files/masa-kinda-anime/make_title_cards.py
npx remotion render src/index.js MasaKindaTrain \
  ~/workspace/your_files/masa-kinda-anime/masa-kinda-anime-v1.mp4
ffprobe -v error -show_entries stream=width,height,r_frame_rate,codec_name \
  -show_entries format=duration \
  -of default=noprint_wrappers=1 \
  ~/workspace/your_files/masa-kinda-anime/masa-kinda-anime-v1.mp4
