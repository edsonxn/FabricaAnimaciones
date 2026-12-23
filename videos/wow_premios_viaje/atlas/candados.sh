# candados de varias tomas:  bash videos/wow_premios_viaje/atlas/candados.sh P3A P10A …   (sin nombres = todas)
cd /c/FabricaAnimaciones; export PYTHONIOENCODING=utf-8; A=videos/wow_premios_viaje/atlas; python $A/tomas.py > /dev/null || exit 1; python $A/anims.py
[ $# = 0 ] && set -- $(ls $A/tomas/*.json | grep -v reparto | xargs -n1 basename | sed 's/.json//')
for t in "$@"; do python nucleo/atlas3d/chequeo.py $A/tomas/$t.json --canal cronicas_warcraft 2>&1 | grep "^ *ERROR" | grep -v faltan | cut -c1-240 | sed "s/^/$t /"; done
python nucleo/atlas3d/repetidos.py videos/wow_premios_viaje | grep "^ERROR" | cut -c1-300; echo "candados: listo ($# tomas)"
