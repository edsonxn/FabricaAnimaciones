@echo off
rem mc_farlands · lote 3: T11 nueva y T5 con la cámara alejada
cd /d C:\FabricaAnimaciones
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T11.json videos/mc_farlands/previews/_camara/T11 --cuadros 0 .8 1.6 2.4 3.2 4.0 4.6 5.2 5.8 6.4 7.0 7.6 8.2 8.8 9.4 10.0 10.6
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T5.json videos/mc_farlands/previews/_camara/T5c --cuadros 1.6 2.6 3.6 4.6 5.6 6.6 7.6
