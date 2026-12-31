# espera a que acaben los personajes (_r235.log) y saca los cuadros de T2-T6, uno por turno (31-dic)
cd /c/FabricaAnimaciones/videos/fo_misiones_crueles/atlas
for i in $(seq 1 720); do grep -q "HECHO _r5.sh" _r235.log && break; sleep 20; done
grep -q "HECHO _r5.sh" _r235.log || { echo "los personajes no terminaron"; exit 1; }
python _arma.py && python -X utf8 tomas.py | tail -1 && bash _cede.sh _q2.sh _q3.sh _q4.sh _q5.sh _q6.sh
