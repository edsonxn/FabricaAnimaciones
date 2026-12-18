#!/bin/bash
# cuadros §R78 del tramo nuevo de T1 (introb_1) y de T3 corta (Gavilán, 18-dic); dentro de turno.py
cd /c/FabricaAnimaciones
A=videos/er_zampaheces_atrocidades/atlas
rm -rf $A/_pruebas/t3
PYTHONUTF8=1 python nucleo/atlas3d/render.py $A/tomas/T1_gancho.json $A/_pruebas/t1b --cuadros 41.5 43 45 47 48.5 50 51.5 53 55
PYTHONUTF8=1 python nucleo/atlas3d/render.py $A/tomas/T3_bajo.json $A/_pruebas/t3 --cuadros 0.5 2.5 4.5 6.5 8.5 10.5 12.5 14.5
