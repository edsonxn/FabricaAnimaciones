#!/bin/bash
# Render FINAL de las tomas V2 (SIEMPRE dentro de turno.py y con el ✔ del revisor en ESTADO.md). Uso: bash render_v2.sh [T0 R1 …]
#   → atlas/render/v2/<Tn>.mp4 + .anclas.json (primero a _nuevo/, y solo si pasa la comprobación reemplaza al anterior)
cd "$(dirname "$0")/../../.."; A=videos/gaia_arenas_jugadas/atlas; S=$A/render/v2; mkdir -p $S/_nuevo; export PYTHONIOENCODING=utf-8
python $A/tomas_v2.py --muestras 16 || exit 1
F=0
for T in ${@:-T0 R3 R2 R1}; do
  python nucleo/atlas3d/render.py $A/tomas_v2/$T.json $S/_nuevo/$T.mp4 > $S/_$T.log 2>&1 || { echo "FALLA render $T"; tail -5 $S/_$T.log; F=1; continue; }
  if python $A/comprobar_v2.py $T $S/_nuevo; then mv -f $S/_nuevo/$T.mp4 $S/_nuevo/$T.anclas.json $S/; else F=1; fi
done
[ $F = 0 ] && echo LISTO || { echo "CON FALLAS"; exit 1; }
