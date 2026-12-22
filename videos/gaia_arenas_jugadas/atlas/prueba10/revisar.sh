#!/bin/bash
# Cuadros (8 muestras) + borrador en movimiento (2 muestras) + hojas para el revisor. Uso: bash revisar.sh NN
cd "$(dirname "$0")/../../../.." ; P=videos/gaia_arenas_jugadas/atlas/prueba10; N=$1; export PYTHONIOENCODING=utf-8
MUESTRAS=8 python $P/toma.py || exit 1
python - $P <<'PY'
import json, sys
d = json.load(open(sys.argv[1] + '/toma.json', encoding='utf-8'))
for c in d['capas']:
    if c['tipo'] == 'pro': c['muestras'] = 2
json.dump(d, open(sys.argv[1] + '/toma_b.json', 'w', encoding='utf-8'), ensure_ascii=False)
PY
rm -f $P/cuadros/a3d_toma_*.jpg
python nucleo/atlas3d/turno.py --yo gaia_arenas_jugadas "python nucleo/atlas3d/render.py $P/toma.json $P/cuadros --cuadros 0 0.6 0.8 1.1 1.35 1.6 1.8 2.0 2.25 2.35 2.5 2.75 3.0 3.6 4.6 5.3 5.8 6.6 7.2 7.5 7.9 8.4 8.95 10" "python nucleo/atlas3d/render.py $P/toma_b.json $P/salida/borrador.mp4" > $P/_c$N.log 2>&1
grep -E "FALL|LISTO|rror:|vision\]" $P/_c$N.log
python $P/hoja.py $P/cuadros/hoja$N.jpg 3 720 $P/cuadros/a3d_toma_*.jpg
python $P/tira.py $P/salida/borrador.mp4 $P/cuadros/tira_a.jpg 0 4.9 0.2 480 5
python $P/tira.py $P/salida/borrador.mp4 $P/cuadros/tira_b.jpg 5.0 9.9 0.2 480 5
