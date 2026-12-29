cd /c/FabricaAnimaciones; export PYTHONIOENCODING=utf-8
python -X utf8 nucleo/atlas3d/chequeo.py videos/fo_malvados_15/atlas/tomas --canal radio_yermo 2>&1 | grep -v "«vuelve» no\|«decorado» no\|«posa» no\|«fondo» no" | { [ "$1" = "sin" ] && grep -v "NO EXISTE" || cat; } | sed 's/. Lee: .*//' | cut -c1-260
python -X utf8 nucleo/atlas3d/repetidos.py videos/fo_malvados_15 2>&1 | cut -c1-260
