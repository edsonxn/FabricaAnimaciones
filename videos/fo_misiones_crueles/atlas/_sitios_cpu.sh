# sitios de T2-T6 sin tarjeta ni Blender (30-dic): relieve → casas (nif_cpu) 
cd /c/FabricaAnimaciones; A=videos/fo_misiones_crueles/atlas
python -I -X utf8 $A/pueblos.py terreno $@ 2>&1 | cut -c1-300
python -X utf8 $A/_alt16.py | cut -c1-120
python -X utf8 $A/nif_cpu.py ciudad $@
