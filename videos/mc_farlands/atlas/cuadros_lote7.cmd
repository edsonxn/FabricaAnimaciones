@echo off
rem mc_farlands - lote 7: hojas COMPLETAS al dia para el revisor aparte (T2, T5, T6, T7, T8a, T9b)
cd /d C:\FabricaAnimaciones
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T2.json videos/mc_farlands/previews/_camara/T2_rev --cuadros 0.0 1.6 3.2 4.8 6.4 8.0 9.6 11.2 12.8 14.4 16.0 17.6 19.2 20.8 22.4 24.0 25.6 27.2 28.8 30.4 32.0 33.6 35.2 36.8 38.4 40.0 41.6 43.2 44.8 46.4 48.0 49.6 51.2 52.8 54.4 56.0 57.6 59.2 60.8 62.4 64.0 65.6 67.2 68.8 70.4 72.0 73.6 75.2 76.8 78.4 80.0 81.6 83.2 84.8 86.4 88.0 89.6 91.2 92.8 94.4 95.1
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T5.json videos/mc_farlands/previews/_camara/T5_rev --cuadros 0.0 1.4 2.8 4.2 5.6 7.0 8.4 9.8 11.2 12.6 14.0 15.4 16.8 18.2 19.6 21.0 22.4 23.2
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T6.json videos/mc_farlands/previews/_camara/T6_rev --cuadros 0.0 1.4 2.8 4.2 5.6 7.0 8.4 9.8 11.2 12.6 14.0 15.4 16.8 18.2 19.6 21.0 22.4 23.8 25.2 26.6 28.0 28.1
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T7.json videos/mc_farlands/previews/_camara/T7_rev --cuadros 0.0 1.4 2.8 4.2 5.6 7.0 8.4 9.8 11.2 12.6 14.0 15.4 16.8 18.2 19.6 21.0 22.4 23.8 25.2 26.6 28.0 29.4 30.8 32.2 33.6 34.2
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T8a.json videos/mc_farlands/previews/_camara/T8a_rev --cuadros 0.0 1.4 2.8 4.2 5.6 7.0 8.4 9.8 11.2 12.6 14.0 15.4 16.8 17.1
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T9b.json videos/mc_farlands/previews/_camara/T9b_rev --cuadros 0.0 1.4 2.8 4.2 5.6 7.0 8.4 9.8 11.2 12.6 14.0 15.4 16.8 18.2 19.6 21.0 22.4 23.8 25.2 26.6 28.0 29.4 30.7
