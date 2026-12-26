#!/bin/bash
# UNA toma por turno: bash cola.sh <log> <script.sh> <args>  (en segundo plano; para si C: < 15 GB)
cd /c/FabricaAnimaciones; l=$(df --output=avail -BG /c | tail -1 | tr -dc 0-9); [ "$l" -lt 15 ] && { echo "FALLO disco $l GB"; exit 1; }
A=videos/tes_seguidores_nunca/atlas; g=$1; shift
nohup python nucleo/atlas3d/turno.py --yo tes_seguidores_nunca "bash $A/$*" > $A/pruebas/$g 2>&1 &
