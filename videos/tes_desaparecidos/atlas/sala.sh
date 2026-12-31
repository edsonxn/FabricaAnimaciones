#!/bin/bash
# regenera salas de una en una dentro de la fila: bash atlas/cola.sh <log> sala.sh gato …
cd /c/FabricaAnimaciones; A=videos/tes_desaparecidos/atlas
for n in "$@"; do python -X utf8 $A/salas.py $n; rm -f $A/pruebas/_piso_*$n*; done
