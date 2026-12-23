#!/bin/bash
# Cuadros sueltos de las tomas V2 (SIEMPRE dentro de turno.py). Uso: bash revisar_v2.sh [T0 R1 …]
#   → previews/_camara/<Tn>/ + previews/_camara/<Tn>_hoja.jpg
cd "$(dirname "$0")/../../.."; V=videos/gaia_arenas_jugadas; A=$V/atlas; export PYTHONIOENCODING=utf-8
declare -A Q
Q[T0]="0 0.8 1.5 2.4 3.4 4.6 7.9 8.9 9.8 10.0 10.8 11.4 12.4 13.0 13.55 14.4 15.7 16.5 17.3 18.3 19.4"
Q[R3]="0 0.4 1.2 2.3 3.2 4.5 5.7 6.8 7.7 8.1 8.8 9.9 11.1 11.7 12.15 12.6 13.4"
Q[R2]="0 0.4 1.2 2.1 3.0 4.1 5.0 5.8 7.0 8.0 8.7 9.2 9.95"
Q[R1]="0 0.4 0.95 1.15 1.4 1.65 1.9 2.1 2.35 2.6 2.8 3.0 3.2 3.4 4.1 4.4 4.8 5.2 6.2 7.0 8.0 8.5 8.9 9.45 10.25"
python $A/tomas_v2.py --muestras 8 || exit 1
for T in ${@:-T0 R3 R2 R1}; do
  D=$V/previews/_camara/$T; rm -rf $D; mkdir -p $D
  python nucleo/atlas3d/render.py $A/tomas_v2/$T.json $D --cuadros ${Q[$T]} > $A/tomas_v2/_$T.log 2>&1; tail -4 $A/tomas_v2/_$T.log
  python $A/prueba10/hoja.py $V/previews/_camara/${T}_hoja.jpg 3 720 $D/a3d_*.jpg
done
