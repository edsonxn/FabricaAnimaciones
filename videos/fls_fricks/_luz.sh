#!/bin/bash
# v2: vuelve a cortar los clips oscuros ya aclarados (los de antes quedan en medios/_v1)
cd /c/FabricaAnimaciones/videos/fls_fricks || exit 1
export PYTHONIOENCODING=utf-8; set -e
python monta.py 25 26 27 31 35 36 40 61
ffmpeg -v error -y -i medios/_v1/scene-014.mp4 -vf "eq=gamma=1.25:saturation=1.05" -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p -an medios/scene-014.mp4
python cinta.py
echo LISTO_LUZ
