#!/bin/bash
# render de las 7 tomas, una detrás de otra (un render a la vez); log en atlas/render/_render.log
cd /c/FabricaAnimaciones
export PYTHONUTF8=1
T=videos/_atlas_tamriel/atlas
mkdir -p $T/render
for n in A_cumbre B_escalones C_pasos D_tablillas E_diorama F_herida G_cerro; do
  if [ -n "$1" ] && [[ " $* " != *" $n "* ]]; then continue; fi
  python nucleo/atlas3d/render.py $T/tomas/$n.json $T/render/$n.mp4 2>&1 | tail -2
done
echo LISTO
