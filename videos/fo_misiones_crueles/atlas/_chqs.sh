cd /c/FabricaAnimaciones/videos/fo_misiones_crueles/atlas; python -X utf8 _arma.py > /dev/null && python -X utf8 tomas.py > /dev/null && python -X utf8 _sim.py; cd ../../..; export PYTHONIOENCODING=utf-8
python -X utf8 nucleo/atlas3d/chequeo.py videos/fo_misiones_crueles/atlas/tomas_sim --canal radio_yermo 2>&1 | grep -v "«vuelve» no\|«decorado» no\|«posa» no\|«fondo» no" | cut -c1-260 > videos/fo_misiones_crueles/atlas/_chqs.log
python -X utf8 nucleo/atlas3d/repetidos.py videos/fo_misiones_crueles 2>&1 | grep "^ERROR\|^--" 
grep -v "(previo)" videos/fo_misiones_crueles/atlas/_chqs.log | grep "ERROR\|^── T\|OK \|cuota" | cut -c1-190
