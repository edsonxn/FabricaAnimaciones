#!/bin/bash
# Cadena del MASTER (dentro de turno.py). Se detiene en el primer fallo.
set -e -o pipefail
cd /c/FabricaAnimaciones; export PYTHONUTF8=1
V=tes_nivel_mal; L=videos/$V/previews/_master.log; : > $L
paso(){ echo "== $(date +%H:%M:%S) $*" | tee -a $L; "$@" 2>&1 | tee -a $L | tail -4; }
paso python nucleo/rehacer_tramos.py $V 200-220 --n 2        # at_p11 nueva; lo demás ya está unido
paso python fab.py $V fx --sin-montaje
paso python fab.py $V mezcla
paso python fab.py $V final
( cd videos/$V && python _promesas.py ) 2>&1 | tee -a $L | tail -3
paso python fab.py $V verificar
echo "== $(date +%H:%M:%S) FIN" | tee -a $L
