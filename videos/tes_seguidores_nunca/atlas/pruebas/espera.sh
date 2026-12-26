#!/bin/bash
# espera.sh <log> <patrón> : hasta 172 s
cd /c/FabricaAnimaciones/videos/tes_seguidores_nunca/atlas/pruebas
for i in $(seq 34); do grep -qE "$2" $1 2>/dev/null && break; sleep 4; done; tail -n 2 $1; ls ../../timeline.json 2>/dev/null; date +%H:%M:%S
