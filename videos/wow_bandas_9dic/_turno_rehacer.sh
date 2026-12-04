#!/bin/bash
# 4-dic: lanzado desde un .sh para que la línea de bash no lleve «python … turno.py» (si no, turno.heredado() cree que ya
# tiene la GPU y se salta la fila por orden de llegada)
cd /c/FabricaAnimaciones
python nucleo/atlas3d/turno.py --yo wow_bandas_9dic "python nucleo/rehacer_tramos.py wow_bandas_9dic 44.4-46 107.8-123 142.5-149.6 307.6-316.6 462.8-520.6 842.5-849.7 1046.6-1056.6 1414.3-1417 --n 4"
