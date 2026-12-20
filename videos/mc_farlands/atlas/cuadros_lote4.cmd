@echo off
rem mc_farlands · lote 4: T1 y T7 tras el revisor, T2 (techo, pila, camaras), T9b y T11 con el claro plano, T10 (End)
cd /d C:\FabricaAnimaciones
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T1.json videos/mc_farlands/previews/_camara/T1c --cuadros 0 1.2 2.5 4.1 5.5 7.0 8.0 9.6 10.6 11.4 12.2 13.4 14.6 16.4 18.3 19.6 20.6 21.6 22.4 23.0 23.8 24.6 26.0 27.4 28.6 29.4 30.0 30.8 31.4 32.6 33.4 33.9 34.4 35.0 35.8 37.0 38.6 40.0 41.2 41.8 42.6
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T7.json videos/mc_farlands/previews/_camara/T7c --cuadros 0 1.0 2.0 3.0 4.0 5.0 5.6 7.0 8.6 10.4 12.0 13.4 13.9 14.2 14.8 15.8 17.0 18.2 19.4 20.6 22.0 23.4 24.2 24.8 25.6 26.2 27.6 28.8 30.0 31.4 32.6 33.6 34.3
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T2.json videos/mc_farlands/previews/_camara/T2c --cuadros 32.5 34.0 36.0 38.0 40.0 46.2 58.0 59.5 61.0 62.5 64.0 65.5 67.0 68.5 70.0 71.5 73.0 77.6 80.0
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T9b.json videos/mc_farlands/previews/_camara/T9c --cuadros 2.6 4.2 5.4 6.8 8.4 10.0 11.8 12.6 13.8 15.6 22.0 23.4 24.8
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T10.json videos/mc_farlands/previews/_camara/T10c --cuadros 9.4 10.0 10.6 11.0 11.4 11.8 12.4
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T11.json videos/mc_farlands/previews/_camara/T11c --cuadros 0 .8 1.6 2.4 3.2 4.0 4.6 5.2 5.8 6.4 7.0 7.6 8.2 8.8 9.4 10.0 10.6
