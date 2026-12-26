#!/bin/bash
# Cierre (26-dic): rehace los tramos cambiados tras el armado base y saca el MASTER. Se corre FUERA de turno.py (forma sus propios turnos).
#   bash _cierre.sh 50-67 208-215 ...        (sin rangos = solo audio + final + verificar)
set -e -o pipefail
cd /c/FabricaAnimaciones; export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
V=tes_seguidores_nunca; L=videos/$V/previews/_cierre.log; : > $L
[ $(df --output=avail -BG /c | tail -1 | tr -dc 0-9) -ge 15 ] || { echo "C: con menos de 15 GB"; exit 9; }
T="python nucleo/atlas3d/turno.py --yo $V"
if [ $# -gt 0 ]; then
  $T "python nucleo/rehacer_tramos.py $V $* --n 4" "python fab.py $V fx --sin-montaje" "python fab.py $V mezcla" >> $L 2>&1
else
  $T "python fab.py $V fx --sin-montaje" "python fab.py $V mezcla" >> $L 2>&1
fi
$T "python fab.py $V final" "python fab.py $V verificar" >> $L 2>&1
echo "== $(date +%H:%M:%S) FIN" >> $L; grep -v espero $L | tail -40
