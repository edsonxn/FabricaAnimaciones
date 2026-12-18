#!/bin/bash
# cadena de render Atlas (Gavilán): toma por toma, render 3D → HUD. Uso (dentro de turno.py): bash _cadena.sh T1_gancho [T2_puerta …]
cd /c/FabricaAnimaciones
A=videos/er_zampaheces_atrocidades/atlas
mkdir -p $A/render $A/final
for t in "$@"; do
  echo "== $t $(date +%H:%M:%S)"
  PYTHONUTF8=1 python nucleo/atlas3d/render.py $A/tomas/$t.json $A/render/$t.mp4 || { echo "FALLO render $t"; continue; }
  PYTHONUTF8=1 python $A/hud.py $t || echo "FALLO hud $t"
  echo "== listo $t $(date +%H:%M:%S)"
done
