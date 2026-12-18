#!/bin/bash
cd /c/FabricaAnimaciones
A=videos/er_zampaheces_atrocidades/atlas
rm -rf $A/_pruebas/fix2
PYTHONUTF8=1 python nucleo/atlas3d/render.py $A/tomas/T2_puerta.json $A/_pruebas/fix2 --cuadros 13.5 15.5
PYTHONUTF8=1 python nucleo/atlas3d/render.py $A/tomas/T5_copia.json $A/_pruebas/fix2 --cuadros 10.5 13.5 17.5 21.5
PYTHONUTF8=1 python nucleo/atlas3d/render.py $A/tomas/T6_celda.json $A/_pruebas/fix2 --cuadros 18.5 25
echo CUADROS_LISTOS
