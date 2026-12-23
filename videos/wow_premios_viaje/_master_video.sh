#!/bin/bash
# chequeo con candado → SFX → mezcla → imagen → MASTER → verificar. Dentro de turno.py.
export PYTHONIOENCODING=utf-8; V=wow_premios_viaje; L=videos/$V/_chequeo.log
python fab.py $V chequeo > $L 2>&1; rc=$?; tail -40 $L
if [ $rc -ne 0 ] || grep -q "⛔" $L; then echo "CHEQUEO CON BLOQUEOS (rc $rc): no se renderiza"; exit 3; fi
python fab.py $V fx --sin-montaje && python fab.py $V mezcla && python nucleo/video_paralelo.py $V --n 4 && python fab.py $V final && python fab.py $V verificar
