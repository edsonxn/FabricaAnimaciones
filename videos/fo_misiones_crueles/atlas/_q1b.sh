# T1 corregida tras el revisor (31-dic): los 30 cuadros de siempre + los 12 que pidio (_sueltos.json) y sus hojas con el HUD. Formarlo:
#   bash videos/fo_misiones_crueles/atlas/_cede.sh _q1b.sh     (espera RAM y fila, y entra sola a turno.py --yo fo_misiones_crueles)
cd /c/FabricaAnimaciones/videos/fo_misiones_crueles/atlas && python _arma.py && python -X utf8 tomas.py | tail -1 && python -X utf8 _cuadros.py T1 --sueltos --sinven && python -X utf8 _hojas_hud.py T1
