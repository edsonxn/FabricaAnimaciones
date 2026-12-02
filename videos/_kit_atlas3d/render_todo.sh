#!/bin/bash
# render de todas las tomas 3D de la prueba (una a la vez: regla «un render a la vez»)
cd /c/FabricaAnimaciones
for n in A_intro B_crestagrana C_cartas D_corte E_bolvar F_final; do
  python nucleo/atlas3d/render.py videos/_kit_atlas3d/tomas/$n.json videos/_kit_atlas3d/render/$n.mp4 2>&1 | grep -v "404"
done
echo FIN
