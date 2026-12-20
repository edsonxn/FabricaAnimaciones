@echo off
rem mc_farlands - lote 8: tramos que pidio re-revisar el revisor (T1, T10, T11)
cd /d C:\FabricaAnimaciones
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T1.json videos/mc_farlands/previews/_camara/T1f --cuadros 21.0 23.8 24.2 24.6 29.4 30.0 30.4 30.8 31.4 33.4 33.9
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T10.json videos/mc_farlands/previews/_camara/T10f --cuadros 16.0 16.8 17.6 18.4 19.2 20.0 20.6 21.0 21.8
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T11.json videos/mc_farlands/previews/_camara/T11f --cuadros 6.4 6.8 7.2 7.6 8.0 8.4
