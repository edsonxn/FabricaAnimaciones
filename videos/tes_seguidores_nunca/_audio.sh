#!/bin/bash
# Solo audio: rehace fx → mezcla → final → verificar (dentro de turno.py)
set -e -o pipefail
cd /c/FabricaAnimaciones; export PYTHONUTF8=1; V=tes_seguidores_nunca; L=videos/$V/previews/_audio.log; : > $L
paso(){ echo "== $(date +%H:%M:%S) $*" | tee -a $L; "$@" 2>&1 | tee -a $L | tail -4; }
paso python fab.py $V fx --sin-montaje
paso python fab.py $V mezcla
paso python fab.py $V final
paso python fab.py $V verificar
echo "== $(date +%H:%M:%S) FIN" | tee -a $L
