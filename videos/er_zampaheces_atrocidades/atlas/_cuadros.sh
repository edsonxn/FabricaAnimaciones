#!/bin/bash
# cuadros §R78 de T2-T7 (Gavilán, 18-dic); va dentro de turno.py
cd /c/FabricaAnimaciones
A=videos/er_zampaheces_atrocidades/atlas
PYTHONUTF8=1 python nucleo/atlas3d/render.py $A/tomas/T2_puerta.json $A/_pruebas/t2 --cuadros 0.5 2.5 4.5 6.5 8.5 10.5 12.5 14.5 16.5 18.5 || echo "FALLO T2_puerta"
PYTHONUTF8=1 python nucleo/atlas3d/render.py $A/tomas/T3_bajo.json $A/_pruebas/t3 --cuadros 0.5 2.5 4.5 6.5 8.5 10.5 12.5 14.5 16.5 18.5 20.5 22.5 24.5 26.5 28.5 30.5 || echo "FALLO T3_bajo"
PYTHONUTF8=1 python nucleo/atlas3d/render.py $A/tomas/T4_firma.json $A/_pruebas/t4 --cuadros 0.5 2.5 4.5 6.5 8.5 10.5 12.5 14.5 16.5 18.5 20.5 22.5 24.5 26.5 28.5 30.5 32.5 34.5 36.5 38.5 40.5 || echo "FALLO T4_firma"
PYTHONUTF8=1 python nucleo/atlas3d/render.py $A/tomas/T5_copia.json $A/_pruebas/t5 --cuadros 0.5 2.5 4.5 6.5 8.5 10.5 12.5 14.5 16.5 18.5 20.5 22.5 24.5 26.5 28.5 30.5 32.5 34.5 36.5 38.5 40.5 42.5 44.5 46.5 48.5 50.5 52.5 54.5 56.5 58.5 60.5 62.5 || echo "FALLO T5_copia"
PYTHONUTF8=1 python nucleo/atlas3d/render.py $A/tomas/T6_celda.json $A/_pruebas/t6 --cuadros 0.5 2.5 4.5 6.5 8.5 10.5 12.5 14.5 16.5 18.5 20.5 22.5 24.5 || echo "FALLO T6_celda"
PYTHONUTF8=1 python nucleo/atlas3d/render.py $A/tomas/T7_trasno.json $A/_pruebas/t7 --cuadros 0.5 2.5 4.5 6.5 8.5 10.5 12.5 14.5 16.5 18.5 20.5 22.5 24.5 26.5 28.5 30.5 32.5 34.5 36.5 || echo "FALLO T7_trasno"
