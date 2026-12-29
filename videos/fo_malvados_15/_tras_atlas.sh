# tras las 5 tomas: promesas, efectos y mezcla (en turno.py)
cd /c/FabricaAnimaciones; export PYTHONIOENCODING=utf-8
for t in T1 T2 T3 T4 T5; do [ -f videos/fo_malvados_15/atlas/final/$t.mp4 ] || { echo "falta $t: no sigo"; exit 1; }; done
(cd videos/fo_malvados_15 && python -X utf8 _promesas.py) || echo "PROMESAS FALLÓ"
python -X utf8 fab.py fo_malvados_15 fx --sin-montaje || exit 1
python -X utf8 fab.py fo_malvados_15 mezcla || exit 1
