#!/bin/bash
# Cadena del MASTER en TRES turnos de <= 30 min (reparto del 25-dic: cod_perturbadores entra entre uno y otro). Correr FUERA de turno.py.
set -e -o pipefail
cd /c/FabricaAnimaciones; export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
V=tes_seguidores_nunca; L=videos/$V/previews/_master.log; : > $L
[ $(df --output=avail -BG /c | tail -1 | tr -dc 0-9) -ge 15 ] || { echo "C: con menos de 15 GB"; exit 9; }
C="python videos/$V/_cede.py"   # CoD primero
T="python nucleo/atlas3d/turno.py --yo $V"
[ "$1" = "sinvideo" ] || { $C; $T "python nucleo/video_paralelo.py $V --n 4" >> $L 2>&1 ; }
$C; $T "python fab.py $V fx --sin-montaje" "python fab.py $V mezcla" >> $L 2>&1
$C; $T "python fab.py $V final" "python fab.py $V verificar" >> $L 2>&1
( cd videos/$V && python _promesas.py ) >> $L 2>&1
echo "== $(date +%H:%M:%S) FIN" >> $L; grep -v espero $L | tail -25
