@echo off
rem mc_farlands · lote 6: T7 (Steve en cuadro con los postes), T9b (subida sobre los arboles), T2 (la pila cae desde «once»)
cd /d C:\FabricaAnimaciones
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T7.json videos/mc_farlands/previews/_camara/T7e --cuadros 22.0 23.4 24.2 24.8 25.6 26.2 27.0
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T9b.json videos/mc_farlands/previews/_camara/T9e --cuadros 20.8 21.4 22.0 22.6 23.4 24.0
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T2.json videos/mc_farlands/previews/_camara/T2e --cuadros 58.0 59.5 60.5 61.5 62.5 63.5 64.5 66.0
