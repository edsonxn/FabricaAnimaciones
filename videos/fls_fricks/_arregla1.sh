#!/bin/bash
# salidas de toma 3D con corte seco: rehace solo esos tramos
cd /c/FabricaAnimaciones || exit 1
export PYTHONIOENCODING=utf-8; set -e
python nucleo/rehacer_tramos.py fls_fricks 106-106.6 148.8-149.4 177.5-178.1 257.4-258.1 288.9-289.5 --n 3
python fab.py fls_fricks final
python fab.py fls_fricks verificar
echo LISTO_ARREGLO
