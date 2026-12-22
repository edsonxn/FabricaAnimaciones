#!/bin/bash
# uso: rinde.sh <toma> [<toma> …]  → MP4 1080p en render/, un solo turno de GPU; deja los tiempos en _rinde_<toma>.log
cd /c/FabricaAnimaciones; D=videos/_kit_atlas3d/ajolote/2026-12-21_novela_lore; C=()
for n in "$@"; do C+=("python nucleo/atlas3d/render.py $D/render/$n.json $D/render/$n.mp4"); done
PYTHONIOENCODING=utf-8 python nucleo/atlas3d/turno.py --yo ajolote "${C[@]}" > $D/_rinde_$1.log 2>&1; echo "FIN $(date +%T)" >> $D/_rinde_$1.log
