@echo off
rem mc_farlands - render T5 y T6 (tras el OK del revisor)
cd /d C:\FabricaAnimaciones
echo INICIO T5 %date% %time%
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T5.json videos/mc_farlands/atlas/render/T5.mp4
echo FIN T5 %date% %time%
echo INICIO T6 %date% %time%
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T6.json videos/mc_farlands/atlas/render/T6.mp4
echo FIN T6 %date% %time%
