#!/bin/bash
# corre_cu.sh <carpeta> <toma de toma_aj>:<s,s…>…  → cuadros en previews/<carpeta>/<toma>/ y una hoja (un solo turno, sin prioridad)
cd /c/FabricaAnimaciones; D=videos/novela_ermitano; c=$1; shift; C=(); export PYTHONIOENCODING=utf-8
for a in "$@"; do n=${a%%:*}; s=${a#*:}; mkdir -p $D/previews/$c/$n; C+=("python nucleo/atlas3d/render.py $D/toma_aj/$n.json $D/previews/$c/$n --cuadros ${s//,/ }"); done
python nucleo/atlas3d/turno.py --yo ajolote_cuerpo "${C[@]}" > $D/previews/$c.log 2>&1
cd $D; i=0; A=(); for a in "$@"; do n=${a%%:*}; A+=("previews/$c/$n/a3d_*.jpg"); done; python hoja.py previews/$c.jpg ${COL:-4} 470 "${A[@]}"
grep -E "PIES|PALMA|AGARRE" previews/$c.log | sort -u | cut -c1-200; grep -iE "error|falla" previews/$c.log | grep -v watchdog | cut -c1-240 | sort -u | head -8; tail -n 2 previews/$c.log | cut -c1-200
