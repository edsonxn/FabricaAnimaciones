#!/bin/bash
# Armado base (26-dic): chequeo + video con las tomas que haya. SIEMPRE dentro de turno.py. Las tomas que lleguen después: nucleo/rehacer_tramos.py.
# NO tocar efectos.py mientras corre.
cd /c/FabricaAnimaciones; export PYTHONUTF8=1 PYTHONIOENCODING=utf-8; V=tes_seguidores_nunca; P=videos/$V/previews
python fab.py $V chequeo > $P/_chequeo.log 2>&1
python nucleo/video_paralelo.py $V --n 4 > $P/_base.log 2>&1; rc=$?
tail -5 $P/_base.log; exit $rc
