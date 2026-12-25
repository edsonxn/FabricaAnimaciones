#!/bin/bash
# corre_su.sh <carpeta> [-p "<comando previo>"]… <escena>:<s,s…>…  → cuadros de toma_aj/s_<escena>.json en previews/<carpeta>/ y una hoja (un solo turno de GPU)
cd /c/FabricaAnimaciones; D=videos/novela_ermitano; c=$1; shift; mkdir -p $D/previews/$c; C=(); export PYTHONIOENCODING=utf-8
while [ "$1" = "-p" ]; do C+=("$2"); shift 2; done
for a in "$@"; do n=${a%%:*}; s=${a#*:}; f=${PRE-s_}$n; [[ $n == [as]_* ]] && f=$n; C+=("python nucleo/atlas3d/render.py $D/toma_aj/$f.json $D/previews/$c --cuadros ${s//,/ }"); done
python nucleo/atlas3d/turno.py --yo ${YO-ajolote_suelo} "${C[@]}" > $D/previews/$c.log 2>&1
[ $# -gt 0 ] && python $D/hoja.py $D/previews/$c.jpg ${COL:-3} 850 "$D/previews/$c/a3d_*.jpg"
grep -vE "gpu-watchdog" $D/previews/$c.log | grep -iE "error|falta|MIDE|mallas con|s/cuadro|texturas|losetas" | cut -c1-260 | sort | uniq -c | head -20; tail -n 3 $D/previews/$c.log | cut -c1-300
