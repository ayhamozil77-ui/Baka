#!/usr/bin/env bash
# Render v2 of the Masa & Kinda train clip (1080x1920, 30 fps, 30 s):
# - title cards "ماسة وكندا" (name fix)
# - real sung "Wheels on the Bus" from Internet Archive (public domain)
#   instead of the coded music-box melody; karaoke + lip-flap retimed.
# Keeps v1 (masa-kinda-anime-v1.mp4) intact.
set -e
cd ~/workspace/your_files/masa-kinda-anime
python3 make_title_cards_v2.py
python3 prepare_v2_audio.py
cp MasaKindaTrainV2.jsx ~/workspace/video-studio/remotion/src/
cp mouthEnvelope.js ~/workspace/video-studio/remotion/src/
cd ~/workspace/video-studio/remotion
npx remotion render src/index.js MasaKindaTrainV2 \
  ~/workspace/your_files/masa-kinda-anime/masa-kinda-anime-v2.mp4
ffprobe -v error -show_entries stream=width,height,r_frame_rate,codec_name \
  -show_entries format=duration \
  -of default=noprint_wrappers=1 \
  ~/workspace/your_files/masa-kinda-anime/masa-kinda-anime-v2.mp4
