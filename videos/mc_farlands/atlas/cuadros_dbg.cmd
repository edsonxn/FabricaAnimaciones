@echo off
rem mc_farlands · diagnóstico: ¿sale la capa «edge» de T2 sola?
cd /d C:\FabricaAnimaciones
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/_dbg_T2e.json videos/mc_farlands/previews/_camara/dbg --cuadros 42.5 50
