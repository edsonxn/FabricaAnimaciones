#!/bin/bash
# corre_aj.sh <carpeta> <toma sin .json>:<s,s…>…  → cuadros en previews/<carpeta>/ y hoja previews/<carpeta>_<toma>.jpg (un solo turno de GPU)
cd /c/FabricaAnimaciones; D=videos/novela_ermitano; c=$1; shift; mkdir -p $D/previews/$c; C=(); export PYTHONIOENCODING=utf-8
for a in "$@"; do n=${a%%:*}; s=${a#*:}; C+=("python nucleo/atlas3d/render.py $D/toma_aj/$n.json $D/previews/$c --cuadros ${s//,/ }"); done
python nucleo/atlas3d/turno.py --yo ajolote_novela "${C[@]}" > $D/previews/$c.log 2>&1
for a in "$@"; do n=${a%%:*}; python $D/hoja.py $D/previews/${c}_$n.jpg ${COL:-4} 640 "$D/previews/$c/a3d_${n}_*.jpg"; done
grep -vE "WebGLProgram|gpu-watchdog" $D/previews/$c.log | grep -E "warning|error|Error|tapa|fuentes|s/cuadro|cuadros" | cut -c1-200 | sort | uniq -c | head -20; tail -n 2 $D/previews/$c.log | cut -c1-300
