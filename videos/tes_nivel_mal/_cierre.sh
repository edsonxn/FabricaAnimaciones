#!/bin/bash
# Rehace solo la despedida (scene-107) y vuelve a exportar (dentro de turno.py)
set -e -o pipefail
cd /c/FabricaAnimaciones; export PYTHONUTF8=1; V=tes_nivel_mal; L=videos/$V/previews/_cierre.log; : > $L
paso(){ echo "== $(date +%H:%M:%S) $*" | tee -a $L; "$@" 2>&1 | tee -a $L | tail -6; }
paso python nucleo/rehacer_tramos.py $V 913.4-922.5 --n 1
paso python fab.py $V final
paso python fab.py $V verificar
echo "== $(date +%H:%M:%S) FIN" | tee -a $L
