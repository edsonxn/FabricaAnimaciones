cd /c/FabricaAnimaciones
V=videos/nfl_philly_special
export PYTHONUTF8=1
python $V/atlas/llenar_medios.py > $V/_llenar_v3.log 2>&1; echo "llenar $?"
python fab.py nfl_philly_special medios > $V/_medios.log 2>&1; echo "medios $?"
FAB_FX_FINAL=1 python fab.py nfl_philly_special fx hoja > $V/_fxhoja3.log 2>&1; echo "fxhoja $?"
python fab.py nfl_philly_special chequeo > $V/_chequeo.log 2>&1; echo "chequeo $?"
