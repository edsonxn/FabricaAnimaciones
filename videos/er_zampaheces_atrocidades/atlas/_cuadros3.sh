#!/bin/bash
# cuadros de comprobación tras los arreglos §R78 (Gavilán, 18-dic); dentro de turno.py
cd /c/FabricaAnimaciones
A=videos/er_zampaheces_atrocidades/atlas
rm -rf $A/_pruebas/fix
R="python nucleo/atlas3d/render.py"
PYTHONUTF8=1 $R $A/tomas/T1_gancho.json $A/_pruebas/fix/t1 --cuadros 49 53
PYTHONUTF8=1 $R $A/tomas/T2_puerta.json $A/_pruebas/fix/t2 --cuadros 2.5 6.5 14.5
PYTHONUTF8=1 $R $A/tomas/T5_copia.json $A/_pruebas/fix/t5 --cuadros 10.5 17.5 20.5 38.5
PYTHONUTF8=1 $R $A/tomas/T6_celda.json $A/_pruebas/fix/t6 --cuadros 17.5 25
PYTHONUTF8=1 $R $A/tomas/T7_trasno.json $A/_pruebas/fix/t7 --cuadros 24.5 27
