#!/bin/bash
# MASTER en 3 pasos de ≤ 30 min, cada uno en SU turno de turno.py (25-dic): 1 = chequeo con candado + SFX + mezcla ·
# a, b = adelanta la imagen por tramos menos P14A y P12A · 2 = tramos que falten + unir · 3 = MASTER + verificar.   Uso: bash videos/wow_oro_1_30/_master_video.sh 1|a|b|2|3
export PYTHONIOENCODING=utf-8; V=wow_oro_1_30; D=videos/$V; L=$D/_chequeo.log
case "$1" in
1) rm -f $D/_paso1.ok $D/_paso2.ok
   python fab.py $V chequeo > $L 2>&1; rc=$?; tail -40 $L
   if [ $rc -ne 0 ] || grep -q "⛔" $L; then echo "CHEQUEO CON BLOQUEOS (rc $rc): no se renderiza"; exit 3; fi
   python fab.py $V fx --sin-montaje && python fab.py $V mezcla && touch $D/_paso1.ok ;;
a|b) [ -f $D/_paso1.ok ] || { echo "falta el paso 1"; exit 4; }
   python $D/_tramos_ya.py $1 ;;
2) [ -f $D/_paso1.ok ] || { echo "falta el paso 1"; exit 4; }
   python $D/_tramos_ya.py viejos && python nucleo/video_paralelo.py $V --n 3 --cortes $(python $D/_tramos_ya.py cortes) && touch $D/_paso2.ok ;;
3) [ -f $D/_paso2.ok ] || { echo "falta el paso 2"; exit 4; }
   python fab.py $V final && python fab.py $V verificar ;;
*) echo "di el paso: 1, 2 o 3"; exit 2 ;;
esac
