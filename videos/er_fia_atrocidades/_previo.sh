# hoja de efectos sobre las tomas + sonido + chequeo (en turno.py); reanudable
cd /c/FabricaAnimaciones; export PYTHONIOENCODING=utf-8 FAB_WHISPER_INT8=1
V=er_fia_atrocidades; rm -f videos/$V/_PREVIO_OK
FAB_FX_FINAL=1 python -X utf8 fab.py $V fx hoja || exit 1
python -X utf8 fab.py $V fx --sin-montaje || exit 1
python -X utf8 fab.py $V ambiente || exit 1
python -X utf8 fab.py $V mezcla || exit 1
python -X utf8 videos/$V/_citas_mezcla.py
python -X utf8 fab.py $V chequeo > videos/$V/_chequeo.log 2>&1; echo "chequeo salida $?" >> videos/$V/_chequeo.log
tail -n 5 videos/$V/_chequeo.log
echo PREVIO_LISTO
