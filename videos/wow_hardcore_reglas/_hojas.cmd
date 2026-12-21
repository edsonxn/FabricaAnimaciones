@echo off
cd /d C:\FabricaAnimaciones\videos\wow_hardcore_reglas
python _promesas.py
cd /d C:\FabricaAnimaciones
set FAB_FX_FINAL=1
python fab.py wow_hardcore_reglas fx hoja
