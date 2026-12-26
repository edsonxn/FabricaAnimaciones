#!/bin/bash
# paso.sh <log> <script> <toma> : cede a CoD, forma UN trabajo y espera a que acabe (en segundo plano)
cd /c/FabricaAnimaciones; python videos/tes_seguidores_nunca/_cede.py; cd videos/tes_seguidores_nunca/atlas; bash cola.sh $1 $2 $3
until grep -qE 'LISTO|FALLO' pruebas/$1; do sleep 3; done
