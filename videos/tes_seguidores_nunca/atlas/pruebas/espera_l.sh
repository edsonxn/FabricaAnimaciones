#!/bin/bash
# espera_l.sh <patrón> <log...> : hasta 9,3 min
cd /c/FabricaAnimaciones/videos/tes_seguidores_nunca/atlas/pruebas; p=$1; shift
for i in $(seq 56); do for l in $*; do grep -qE "$p" $l 2>/dev/null && { echo "HECHO $l"; break 2; }; done; sleep 10; done; tail -qn1 $* | cut -c1-110; date +%H:%M:%S
