@echo off
rem mc_farlands · cuadros de comprobación de T1 tras la revisión (frente de chunks y cámara de «dollars»). Va dentro de turno.py.
cd /d C:\FabricaAnimaciones
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T1.json videos/mc_farlands/previews/_camara/T1b --cuadros 1.2 2.5 3.3 4.1 5.5 29.4 30.0 30.8 31.4
