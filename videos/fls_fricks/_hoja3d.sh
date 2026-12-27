#!/bin/bash
# promesas y cuadro final de cada animación CON las tomas 3D que ya existan
cd /c/FabricaAnimaciones/videos/fls_fricks || exit 1
export FAB_SIN_ATLAS=1 PYTHONIOENCODING=utf-8
python _promesas.py && cd /c/FabricaAnimaciones && FAB_FX_FINAL=1 python fab.py fls_fricks fx hoja
