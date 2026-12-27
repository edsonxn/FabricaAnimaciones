#!/bin/bash
# tras el MASTER v2: repite T2b sin el nombre encimado, cambia solo esos tramos y vuelve a cerrar
set -e; cd /c/FabricaAnimaciones; export PYTHONIOENCODING=utf-8
bash videos/fls_fricks/atlas/forma.sh T2b
python nucleo/rehacer_tramos.py fls_fricks 28.4-45.6 54.2-74.6 --n 3
python fab.py fls_fricks final
python fab.py fls_fricks verificar
bash videos/fls_fricks/doblaje_es/_todo.sh
echo LISTO_REMATE
