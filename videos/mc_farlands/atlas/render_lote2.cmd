@echo off
rem mc_farlands - render de los mp4 con OK del revisor (ronda 4)
cd /d C:\FabricaAnimaciones
echo INICIO T2 %date% %time%
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T2.json videos/mc_farlands/atlas/render/T2.mp4
echo FIN T2 %date% %time%
echo INICIO T7 %date% %time%
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T7.json videos/mc_farlands/atlas/render/T7.mp4
echo FIN T7 %date% %time%
echo INICIO T9b %date% %time%
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T9b.json videos/mc_farlands/atlas/render/T9b.mp4
echo FIN T9b %date% %time%
echo INICIO T10 %date% %time%
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T10.json videos/mc_farlands/atlas/render/T10.mp4
echo FIN T10 %date% %time%
echo INICIO T11 %date% %time%
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T11.json videos/mc_farlands/atlas/render/T11.mp4
echo FIN T11 %date% %time%
