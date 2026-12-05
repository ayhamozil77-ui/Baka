#!/bin/bash
# Build Masa & the Wolf motion video: 5 scenes x 6.4s, 0.5s crossfades = 30.0s
# Ken Burns zoom on stills (zoompan d=N on a single still), text overlays stay static.
set -e
cd ~/workspace/your_files/masa-wolf-motion
MUSIC=~/workspace/your_files/ad-reels/kinetic-reel-music-fixed.mp4

ZOOM="zoompan=z='min(zoom+0.0003,1.05)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=192:s=1080x1920:fps=30"

for i in 1 2 3 4 5; do
  ffmpeg -y -v error -i "scene-$i.png" -i "text-$i.png" \
    -filter_complex "[0:v]$ZOOM[zb];[zb][1:v]overlay=0:0,format=yuv420p[v]" \
    -map "[v]" -r 30 -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -an "seg$i.mp4"
  echo "seg$i done"
done

for f in seg1.mp4 seg2.mp4 seg3.mp4 seg4.mp4 seg5.mp4; do
  ffprobe -v error -show_entries format=duration -of csv=p=0 "$f"
done

# xfade chain: offsets 5.9, 11.8, 17.7, 23.6 (0.5s fades) -> 30.0s total
ffmpeg -y -v error -i seg1.mp4 -i seg2.mp4 -i seg3.mp4 -i seg4.mp4 -i seg5.mp4 \
  -filter_complex "[0:v][1:v]xfade=transition=fade:duration=0.5:offset=5.9[x1];[x1][2:v]xfade=transition=fade:duration=0.5:offset=11.8[x2];[x2][3:v]xfade=transition=fade:duration=0.5:offset=17.7[x3];[x3][4:v]xfade=transition=fade:duration=0.5:offset=23.6,format=yuv420p[v]" \
  -map "[v]" -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -an combined.mp4
echo "xfade done"

# final: pink progress bar + looped music, fade out last 1s
ffmpeg -y -v error -i combined.mp4 -stream_loop -1 -i "$MUSIC" \
  -filter_complex "[0:v]drawbox=x=0:y=1896:w='1080*t/30':h=24:color=0xF48FB1:t=fill[v];[1:a]afade=t=out:st=29:d=1[a]" \
  -map "[v]" -map "[a]" -t 30 -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart \
  masa-wolf-30s.mp4
echo "final done"
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,r_frame_rate -show_entries format=duration,size -of default=noprint_wrappers=1 masa-wolf-30s.mp4
