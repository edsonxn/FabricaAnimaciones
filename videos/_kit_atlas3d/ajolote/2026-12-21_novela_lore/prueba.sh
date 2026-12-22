#!/bin/bash
# uso: prueba.sh <carpeta> "<toma s s s>" ["<toma s s>" …]  → cuadros sueltos de varias tomas en UN turno de GPU
cd /c/FabricaAnimaciones; D=videos/_kit_atlas3d/ajolote/2026-12-21_novela_lore; c=$1; shift; C=()
for a in "$@"; do set -- $a; j=$1; shift; C+=("python nucleo/atlas3d/render.py $D/$j.json $D/previews/$c --cuadros $*"); done
PYTHONIOENCODING=utf-8 python nucleo/atlas3d/turno.py --yo ajolote "${C[@]}" > $D/_$c.log 2>&1; echo FIN >> $D/_$c.log
