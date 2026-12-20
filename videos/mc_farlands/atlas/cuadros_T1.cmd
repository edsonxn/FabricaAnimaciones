@echo off
rem mc_farlands · cuadros pre-render de T1 (§R78): cada ~2 s + las anclas de cada frase. Va dentro de turno.py.
cd /d C:\FabricaAnimaciones
python videos/mc_farlands/atlas/tomas.py T1 || exit /b 1
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T1.json videos/mc_farlands/previews/_camara/T1 --cuadros 0 1.2 2.5 4.1 5.5 7.0 8.0 9.6 10.6 11.4 12.2 13.4 14.6 16.4 18.3 19.6 21.6 23.0 24.6 26.0 27.4 28.6 30.0 31.4 32.6 33.4 34.4 35.0 35.8 37.0 38.6 40.0 41.2 42.6