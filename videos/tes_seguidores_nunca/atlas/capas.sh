#!/bin/bash
# prueba técnica de las capas nuevas (no es una toma) · dentro de turno.py
cd /c/FabricaAnimaciones; A=videos/tes_seguidores_nunca/atlas
python nucleo/atlas3d/render.py $A/pruebas/capas.json $A/rev/capas --cuadros 1.2 2.4 3.4
echo "== fin $(date +%H:%M:%S)"
