#!/bin/bash
# renderiza las 6 tomas del kit (una tras otra: un render a la vez)
cd /c/FabricaAnimaciones/videos/_kit_atlas3d
for t in A_intro B_crestagrana C_cartas D_corte E_bolvar F_final; do
  python ../../nucleo/atlas3d/render.py tomas/$t.json render/$t.mp4 2>&1 | grep -v 404
done
echo LISTO
