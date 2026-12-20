@echo off
rem mc_farlands - render del mp4 de T11 (tras el OK del revisor aparte)
cd /d C:\FabricaAnimaciones
echo INICIO %date% %time%
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T11.json videos/mc_farlands/atlas/render/T11.mp4
echo FIN %date% %time%
