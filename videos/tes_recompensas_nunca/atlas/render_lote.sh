#!/bin/bash
# render de varias tomas seguidas + su hoja de cuadros (lo lanza turno.py: una cosa de GPU a la vez)
cd /c/FabricaAnimaciones
A=videos/tes_recompensas_nunca/atlas
for n in "$@"; do
  echo "== $n $(date +%H:%M:%S)"
  python nucleo/atlas3d/render.py $A/tomas/$n.json $A/render/$n.mp4 || { echo "FALLO $n"; continue; }
  bash $A/hojas.sh $n
done
echo "== fin $(date +%H:%M:%S)"
