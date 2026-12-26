#!/bin/bash
# despacha.sh : toma líneas "<log> <script> <toma>" de pruebas/pend.txt y las forma de UNA en una (cede a CoD antes). Sale si existe pruebas/fin.txt
cd /c/FabricaAnimaciones/videos/tes_seguidores_nunca/atlas
until grep -qE 'LISTO|FALLO' pruebas/_r21_p12.log 2>/dev/null; do sleep 5; done
while [ ! -f pruebas/fin.txt ]; do l=$(head -1 pruebas/pend.txt); if [ -n "$l" ]; then sed -i 1d pruebas/pend.txt; echo "$(date +%T) $l" >> pruebas/despacho.log; bash paso.sh $l > /dev/null 2>&1; else sleep 5; fi; done
