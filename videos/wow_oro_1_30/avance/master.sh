#!/bin/bash
# 26-dic · MASTER con el avance: solo se dibuja 1490-fin; 0-1490 sale del MASTER anterior sin recomprimir (cuadro clave exacto en 1490).  Uso, dentro de turno.py: bash videos/wow_oro_1_30/avance/master.sh audio|imagen|final
export PYTHONIOENCODING=utf-8; V=wow_oro_1_30; D=videos/$V; set -e
case "$1" in
audio) rm -f $D/avance/_audio_ok; (cd $D && python _promesas.py)
   python fab.py $V chequeo > $D/_chequeo.log 2>&1 || { tail -40 $D/_chequeo.log; echo "CHEQUEO CON BLOQUEOS"; exit 3; }
   if grep -q "⛔" $D/_chequeo.log; then grep "⛔" $D/_chequeo.log; exit 3; fi
   python fab.py $V fx --sin-montaje; python fab.py $V mezcla; touch $D/avance/_audio_ok ;;
mezcla) rm -f $D/avance/_audio_ok; python $D/avance/mezcla_ligera.py; touch $D/avance/_audio_ok ;;
imagen) [ -f $D/avance/_audio_ok ] || { echo 'falta el paso audio'; exit 4; }
   TOT=$(python -c "import json;print(json.load(open('$D/beats.json',encoding='utf8'))[-1]['t1'])"); TOT=${TOT%$'\r'}
   rm -f $D/salida/tramo_1490_*.mp4; MID=1600
   python fab.py $V video --tramo 1490-$MID & P=$!; python fab.py $V video --tramo $MID-$TOT; wait $P ;;
final) cd $D/salida; T1=$(ls tramo_1490_*.mp4); T2=$(ls tramo_1600_*.mp4)
   ffmpeg -y -v error -i _MASTER_sin_avance.mp4 -map 0:v:0 -c copy -frames:v 44700 _cabeza.mp4
   printf "file '_cabeza.mp4'\nfile '$T1'\nfile '$T2'\n" > _lista.txt; ffmpeg -y -v error -f concat -safe 0 -i _lista.txt -c copy video_sin_audio.mp4
   ffprobe -v error -show_entries stream=nb_frames,duration -of csv=p=0 _cabeza.mp4 video_sin_audio.mp4 2>/dev/null || ffprobe -v error -show_entries stream=nb_frames,duration -of csv=p=0 video_sin_audio.mp4
   cd ../../..; python fab.py $V final; python $D/avance/srt.py; python fab.py $V verificar ;;
*) exit 2 ;; esac
