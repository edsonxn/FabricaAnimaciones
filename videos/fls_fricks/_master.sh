#!/bin/bash
# cadena final: exige las 11 tomas; sonidos 3D nuevos -> chequeo -> mezcla -> video -> final -> verificar
cd /c/FabricaAnimaciones/videos/fls_fricks || exit 1
export PYTHONIOENCODING=utf-8; unset FAB_SIN_ATLAS FAB_FX_FINAL
for t in T1 T2a T2b T3a T3b T4a T4b T5a T5b T6 R; do [ -s atlas/render/$t.mp4 ] || { echo "FALTA $t.mp4"; exit 2; }; done
rm -f sfx/T[1-6]*_*.mp3 sfx/R_*.mp3        # copias de atlas/render/<T>_sfx.json: efectos.py las rehace
cd /c/FabricaAnimaciones
set -e
python fab.py fls_fricks chequeo
python fab.py fls_fricks fx --sin-montaje
python fab.py fls_fricks mezcla
python nucleo/video_paralelo.py fls_fricks --n 4
python fab.py fls_fricks final
python fab.py fls_fricks verificar
echo LISTO_MASTER
