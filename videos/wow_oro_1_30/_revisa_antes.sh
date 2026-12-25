#!/bin/bash
# revisión temprana (sin las tomas que falten): chequeo + hoja de efectos en su cuadro final. Dentro de turno.py.
export PYTHONIOENCODING=utf-8; V=wow_oro_1_30
python fab.py $V chequeo > videos/$V/_chequeo.log 2>&1; echo "chequeo rc $?"; grep -nE "⛔|ERROR|✗|⚠" videos/$V/_chequeo.log | cut -c1-260 | head -60
FAB_FX_FINAL=1 python fab.py $V fx hoja > videos/$V/_fxhoja.log 2>&1; echo "hoja rc $?"; tail -5 videos/$V/_fxhoja.log | cut -c1-260
