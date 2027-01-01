cd /c/FabricaAnimaciones; export PYTHONIOENCODING=utf8 PYTHONUTF8=1; V=tes_nunca_vender
python nucleo/atlas3d/turno.py --yo $V "python fab.py $V seleccionar" "python fab.py $V tiempo" "python fab.py $V beats" > videos/$V/_sel3.log 2>&1
grep -v espero videos/$V/_sel3.log | tail -12 | cut -c1-230
