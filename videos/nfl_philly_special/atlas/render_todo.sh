# Render de la rehechura v3 (22-dic). Se corre con turno.py; se salta lo ya hecho en esta ronda (marca .v3) y guarda la versión anterior en _v2_dia/.
#   sh videos/nfl_philly_special/atlas/render_todo.sh T1_philly T6_wheel ...   (sin nombres = todo)
P=videos/nfl_philly_special/atlas; fallo=0
r(){ d=$1; n=$2; o=$P/$d/$n.mp4; j=$P/tomas/$n.json; [ $d = broll ] && j=$P/broll/tomas/$n.json
  [ -f $P/$d/.$n.v3 ] && { echo "ya $n"; return; }
  python nucleo/atlas3d/render.py $j $P/$d/_nuevo_$n.mp4 --fps 30 || { echo "FALLO $n"; fallo=1; rm -f $P/$d/_nuevo_$n.mp4; return; }
  [ -f $o ] && [ ! -f $P/_v2_dia/$d/$n.mp4 ] && mv $o $P/_v2_dia/$d/
  mv -f $P/$d/_nuevo_$n.mp4 $o; [ -f $P/$d/_nuevo_$n.anclas.json ] && mv -f $P/$d/_nuevo_$n.anclas.json $P/$d/$n.anclas.json
  touch $P/$d/.$n.v3; echo "LISTO $n $(date +%H:%M:%S)"; }
[ $# -gt 0 ] || set -- $(ls $P/tomas/T*.json $P/broll/tomas/br*.json | xargs -n1 basename | grep -v prueba | sed 's/\.json//')
for n in "$@"; do case $n in br*) r broll $n;; *) r render $n;; esac; done
echo "FIN fallo=$fallo"; exit $fallo
