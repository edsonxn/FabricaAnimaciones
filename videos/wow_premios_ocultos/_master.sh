#!/bin/bash
# MASTER por pasos, cada uno en SU turno de turno.py (molde wow_oro_1_30): 1 = chequeo + efectos + mezcla · 2 = imagen por tramos · 3 = final + verificar
cd /c/FabricaAnimaciones; export PYTHONIOENCODING=utf-8 PYTHONUTF8=1; V=wow_premios_ocultos; D=videos/$V; L=$D/_chequeo.log
case "$1" in
1) rm -f $D/_paso1.ok $D/_paso2.ok
   n=$(ls $D/atlas/render/*.mp4 | wc -l); [ $n -eq 14 ] || { echo "hay $n tomas de 14: no sigo"; exit 5; }
   python fab.py $V chequeo > $L 2>&1; rc=$?; tail -40 $L
   if [ $rc -ne 0 ] || grep -q "⛔" $L; then echo "CHEQUEO CON BLOQUEOS (rc $rc): no se renderiza"; exit 3; fi
   python fab.py $V fx --sin-montaje && python fab.py $V mezcla && touch $D/_paso1.ok ;;
2) [ -f $D/_paso1.ok ] || { echo "falta el paso 1"; exit 4; }
   python nucleo/video_paralelo.py $V --n 4 && touch $D/_paso2.ok ;;
3) [ -f $D/_paso2.ok ] || { echo "falta el paso 2"; exit 4; }
   python fab.py $V final && python fab.py $V verificar ;;
*) echo "di el paso: 1, 2 o 3"; exit 2 ;;
esac
