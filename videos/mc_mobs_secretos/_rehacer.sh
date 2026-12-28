#!/bin/bash
cd /c/FabricaAnimaciones/videos/mc_mobs_secretos && python -X utf8 fijar.py && cd /c/FabricaAnimaciones && PYTHONUTF8=1 nice -n 10 python fab.py mc_mobs_secretos bajar -j 2
cd videos/mc_mobs_secretos && python -X utf8 hoja_clips.py
