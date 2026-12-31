#!/bin/bash
# regenera los JSON y corre chequeo + repetidos + cuota (solo lo que importa)
cd /c/FabricaAnimaciones; export PYTHONUTF8=1; A=videos/tes_desaparecidos/atlas
cat $A/_base.py $A/_tomas_cuerpo.py $A/_tomas_fin.py > $A/tomas.py; python $A/tomas.py "$@"
python nucleo/atlas3d/chequeo.py $A/tomas --canal cronicas_tamriel --todas > $A/pruebas/chq.txt 2>&1
grep '^──\|ERROR\|AVISO' $A/pruebas/chq.txt | grep -v 'no lo lee\|heroe.glb\|rasante' | cut -c1-230
python nucleo/atlas3d/repetidos.py videos/tes_desaparecidos | cut -c1-200; python nucleo/atlas3d/cuota.py videos/tes_desaparecidos | tail -4
