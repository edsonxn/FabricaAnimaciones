@echo off
rem mc_farlands - lote 9: T10 fuegos y humo mas grandes, T11 pisadas mas grandes
cd /d C:\FabricaAnimaciones
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T10.json videos/mc_farlands/previews/_camara/T10g --cuadros 16.4 17.2 18.0 18.8 20.2 20.6 21.0 21.4
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T11.json videos/mc_farlands/previews/_camara/T11g --cuadros 6.4 6.8 7.2 7.6 8.0 8.4
