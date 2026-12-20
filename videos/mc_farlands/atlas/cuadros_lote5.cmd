@echo off
rem mc_farlands · lote 5: retoques (Steve de frente en T1, vacio de «then», T7 sin copas, T2 pila/abismo, T9b y T11 con la camara al ESTE del muro, T10 End antes)
cd /d C:\FabricaAnimaciones
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T1.json videos/mc_farlands/previews/_camara/T1d --cuadros 21.6 22.4 23.0 23.8 24.6 32.6 33.4 33.9 34.4
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T7.json videos/mc_farlands/previews/_camara/T7d --cuadros 22.0 23.4 24.2 24.8 25.6 26.2
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T2.json videos/mc_farlands/previews/_camara/T2d --cuadros 59.5 61.0 62.0 63.0 64.0 71.5 73.0 76.0 77.6 79.0
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T9b.json videos/mc_farlands/previews/_camara/T9d --cuadros 4.2 5.4 6.8 8.4 10.0 11.8 12.6 21.0 22.0 23.4 24.8
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T10.json videos/mc_farlands/previews/_camara/T10d --cuadros 9.8 10.2 10.6 11.0 11.4
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T11.json videos/mc_farlands/previews/_camara/T11d --cuadros 0.8 1.6 2.4 3.2 4.0 4.6 5.2 5.8 6.4 7.0 7.6 8.2 8.8 9.4 10.0
