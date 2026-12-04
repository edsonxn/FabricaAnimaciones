#!/bin/bash
# 4-dic: rehacer 30,3-46 s (el mapa del intro cambió su zoom desde su arranque: sin salto en el borde) + final + verificar,
# por la cola de GPU (desde .sh para que turno.py respete el orden de llegada)
cd /c/FabricaAnimaciones
export PYTHONUTF8=1
python nucleo/atlas3d/turno.py --yo wow_bandas_9dic "python nucleo/rehacer_tramos.py wow_bandas_9dic 30.3-46 --n 1" "python fab.py wow_bandas_9dic final" "python fab.py wow_bandas_9dic verificar"
