cd /c/FabricaAnimaciones; export PYTHONIOENCODING=utf-8
python -X utf8 nucleo/rehacer_tramos.py fo_malvados_15 508.3-517.2 --n 2 || exit 1
python -X utf8 fab.py fo_malvados_15 final || exit 1
python -X utf8 fab.py fo_malvados_15 verificar
