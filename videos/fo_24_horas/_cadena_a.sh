cd /c/FabricaAnimaciones
V=fo_24_horas
until [ -f videos/$V/atlas/final/T3.mp4 ] && [ -f videos/$V/atlas/final/T4.mp4 ] && [ -f videos/$V/atlas/final/T5.mp4 ] && [ -f videos/$V/atlas/final/T6.mp4 ]; do sleep 30; done
sleep 20
python nucleo/atlas3d/turno.py --yo $V "python -X utf8 fab.py $V chequeo" > videos/$V/_chequeo.log 2>&1
echo CHEQUEO_FIN >> videos/$V/_chequeo.log
