#!/bin/bash
cd /c/FabricaAnimaciones || exit 1
export PYTHONIOENCODING=utf-8
python -X utf8 videos/fls_fricks/doblaje_es/mezclar.py; echo "mezclar salió $?"
python -X utf8 videos/fls_fricks/doblaje_es/oir.py; echo "oir salió $?"
