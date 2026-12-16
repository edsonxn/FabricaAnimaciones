#!/bin/bash
# hoja de 12 cuadros repartidos de cada toma renderizada (rotulados con el segundo GLOBAL)
cd /c/FabricaAnimaciones/videos/tes_recompensas_nunca/atlas
for n in "$@"; do
  read g0 ts <<< $(python -c "
import json; L=json.load(open('tomas/_lista.json')); g0,g1=L['$n']; d=g1-g0
print(g0, ' '.join(f'{.25+i*(d-.4)/11:.2f}' for i in range(12)))")
  python hoja.py render/$n.mp4 rev/hoja_$n.jpg --g0 $g0 --t $ts
done
