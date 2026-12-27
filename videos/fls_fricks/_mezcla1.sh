#!/bin/bash
# primera mezcla: pista de efectos (con los sonidos de las tomas 3D) + voz + música, sin Montaje
cd /c/FabricaAnimaciones || exit 1
export FAB_SIN_ATLAS=1 PYTHONIOENCODING=utf-8
python fab.py fls_fricks fx --sin-montaje && python fab.py fls_fricks mezcla
