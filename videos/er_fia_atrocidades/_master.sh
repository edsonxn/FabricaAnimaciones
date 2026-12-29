# MASTER (en turno.py); reanudable. Solo arranca si Tlacuache ya miró la hoja y el chequeo (_PREVIO_OK)
cd /c/FabricaAnimaciones; export PYTHONIOENCODING=utf-8 FAB_WHISPER_INT8=1
V=er_fia_atrocidades
[ -f videos/$V/_PREVIO_OK ] || { echo "SIN _PREVIO_OK: no arranco"; exit 3; }
python -X utf8 nucleo/video_paralelo.py $V --n 2 || exit 1
python -X utf8 fab.py $V final || exit 1
python -X utf8 fab.py $V verificar
echo MASTER_LISTO
