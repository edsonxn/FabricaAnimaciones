#!/bin/bash
# cuadros sueltos de prueba, SIEMPRE dentro de la fila: bash atlas/cola.sh <log> cuadro.sh <segundos,separados,por,comas> <json1> <json2> …  (los json viven en pruebas/)
cd /c/FabricaAnimaciones; A=videos/tes_desaparecidos/atlas; ts=${1//,/ }; shift
for k in "$@"; do python nucleo/atlas3d/render.py $A/pruebas/$k.json $A/pruebas/$k --cuadros $ts; done
