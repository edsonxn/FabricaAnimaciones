#!/bin/bash
# efectos sin las tomas 3D que aún no existen: genera los SFX y pinta la hoja del cuadro final de cada animación
cd /c/FabricaAnimaciones || exit 1
export FAB_SIN_ATLAS=1 FAB_FX_FINAL=1 PYTHONIOENCODING=utf-8
python fab.py fls_fricks fx hoja && python fab.py fls_fricks medios
