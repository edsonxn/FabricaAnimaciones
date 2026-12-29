# render del MASTER (en turno.py); reanudable
cd /c/FabricaAnimaciones; export PYTHONIOENCODING=utf-8
python -X utf8 nucleo/video_paralelo.py fo_malvados_15 --n 3 || exit 1
python -X utf8 fab.py fo_malvados_15 final || exit 1
python -X utf8 fab.py fo_malvados_15 verificar
