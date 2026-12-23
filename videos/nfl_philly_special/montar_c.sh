# Rearmado (23-dic): uniones sin empuje dentro del mismo plano y bordes de toma cubiertos. Corre SOLO dentro de turno.py.
cd /c/FabricaAnimaciones
V=videos/nfl_philly_special
export PYTHONUTF8=1
p(){ n=$1; shift; "$@" > $V/_$n.log 2>&1; c=$?; echo "$n $c $(date +%H:%M:%S)"; [ $c = 0 ] || { echo "ALTO en $n"; exit 1; }; }
p llenar_v3 python $V/atlas/llenar_medios.py
p fx python fab.py nfl_philly_special fx --sin-montaje
p mezcla python fab.py nfl_philly_special mezcla
p video python nucleo/video_paralelo.py nfl_philly_special --n 4
p final python fab.py nfl_philly_special final
p verificar python fab.py nfl_philly_special verificar
echo TODO_LISTO
