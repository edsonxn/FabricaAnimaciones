cd /c/FabricaAnimaciones; export PYTHONIOENCODING=utf8 PYTHONUTF8=1; V=fo_nunca_20
python fab.py $V voz --seeds 2 3 --solo p20_2 p4_6 > videos/$V/_voz2.log 2>&1; tail -3 videos/$V/_voz2.log
python nucleo/atlas3d/turno.py --yo $V "python fab.py $V seleccionar" "python videos/$V/_oye_idioma.py p12_3 p13_1 p15_4 p16_4 p17_2 p1_1 p1_3 p1_8 p5_1 p5_4 p6_5 p7_2 p8_1 p8_2" > videos/$V/_sel2.log 2>&1
grep -v espero videos/$V/_sel2.log | grep "REGEN\|toma válida\|Voz total\|sola\|FALL" | cut -c1-230
