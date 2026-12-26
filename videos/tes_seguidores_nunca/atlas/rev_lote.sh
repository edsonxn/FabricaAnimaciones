#!/bin/bash
# revisión §R78 antes del render: cuadros sueltos cada ~1,6 s de cada toma + su hoja rotulada con el segundo GLOBAL
# (lo lanza turno.py: una cosa de GPU a la vez)   bash atlas/rev_lote.sh at_p15 at_p14 …
cd /c/FabricaAnimaciones
A=videos/tes_seguidores_nunca/atlas
for n in "$@"; do
  echo "== $n $(date +%H:%M:%S)"
  read g0 ts <<< $(python -c "
import json; L=json.load(open('$A/tomas/_lista.json')); g0,g1=L['$n']; d=g1-g0; k=max(8,int(d/1.6)+1)
print(g0, ' '.join(f'{.25+i*(d-.5)/(k-1):.2f}' for i in range(k)))")
  [ -f $A/rev/$n.extra ] && ts="$ts $(cat $A/rev/$n.extra)"
  rm -rf $A/rev/$n; python $A/muestras16.py $A/tomas/$n.json $A/pruebas/${n}_rev.json
  python nucleo/atlas3d/render.py $A/pruebas/${n}_rev.json $A/rev/$n --cuadros $ts || { echo "FALLO $n"; continue; }
  python $A/hoja.py $A/rev/$n $A/rev/hoja_$n.jpg --g0 $g0
done
echo "== fin $(date +%H:%M:%S)"
