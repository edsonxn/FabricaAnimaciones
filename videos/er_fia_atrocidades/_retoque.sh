#!/bin/bash
# Retoque del MASTER (28-dic): scene-042 (Lionel) sin el jugador del sombrero de bruja; solo ese tramo. SIEMPRE dentro de turno.py
cd "$(dirname "$0")/../.." || exit 1
export PYTHONIOENCODING=utf-8 PYTHONUTF8=1 FAB_WHISPER_INT8=1
python nucleo/rehacer_tramos.py er_fia_atrocidades 350.5-362.5 --n 1 || exit 1
python fab.py er_fia_atrocidades final || exit 1
python fab.py er_fia_atrocidades verificar
echo RETOQUE_LISTO
