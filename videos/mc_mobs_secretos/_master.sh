#!/bin/bash
# cadena final (dentro de turno.py): exige las 14 tomas en _lista.json
cd /c/FabricaAnimaciones || exit 1
export PYTHONIOENCODING=utf-8 PYTHONUTF8=1; unset FAB_SIN_ATLAS FAB_FX_FINAL
V=mc_mobs_secretos
for n in $(seq 1 14); do [ -s videos/$V/atlas/render/T$n.mp4 ] && grep -q "\"T$n\"" videos/$V/atlas/tomas/_lista.json || { echo "FALTA T$n"; exit 2; }; done
set -e
python fab.py $V chequeo
python fab.py $V ambiente
python fab.py $V sfx
python fab.py $V fx --sin-montaje
python fab.py $V mezcla
python nucleo/video_paralelo.py $V --n 4
python fab.py $V final
python fab.py $V verificar
python videos/$V/doblaje_es/mezclar.py
python videos/$V/_citas.py || true
echo LISTO_MASTER
