#!/bin/bash
# revisa renders ya formados: bash mira.sh T1 R …  (duración contra la v1, negros, congelados y hoja de 12 cuadros)
cd C:/FabricaAnimaciones/videos/fls_fricks/atlas/render
for t in "$@"; do a=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets,width,height,r_frame_rate -of csv=p=0 $t.mp4); b=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets,width,height,r_frame_rate -of csv=p=0 _v1/$t.mp4); echo "$t v2 $a | v1 $b"
 ffmpeg -hide_banner -i $t.mp4 -vf "blackdetect=d=0.05:pix_th=0.06,freezedetect=n=-55dB:d=0.4" -an -f null - 2>&1 </dev/null | grep -o "black_start.*\|freeze_start.*\|freeze_duration.*"
 d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $t.mp4); ffmpeg -v error -y -i $t.mp4 -vf "fps=12/$d,scale=480:-1,tile=4x3" -frames:v 1 ../cuadros/${t}_render.jpg </dev/null; done
