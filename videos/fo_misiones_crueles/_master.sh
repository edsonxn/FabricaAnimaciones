# render del MASTER (en turno.py); reanudable
cd /c/FabricaAnimaciones; export PYTHONIOENCODING=utf-8
python -X utf8 nucleo/video_paralelo.py fo_misiones_crueles || exit 1
python -X utf8 fab.py fo_misiones_crueles final || exit 1
python -X utf8 fab.py fo_misiones_crueles verificar
