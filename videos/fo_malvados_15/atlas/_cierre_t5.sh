# chequeo de las 5 tomas y, solo con 0 ERROR, render final de T5 (un solo turno)
cd /c/FabricaAnimaciones; export PYTHONIOENCODING=utf-8; L=videos/fo_malvados_15/atlas/_cierre_t5.log
bash videos/fo_malvados_15/atlas/_chq.sh > $L 2>&1; grep -a "RESUMEN\|recicl\|   ERROR" $L
grep -aq "RESUMEN" $L || { echo "SIN RESUMEN: no se renderiza"; exit 1; }
grep -aq "   ERROR" $L && { echo "HAY ERROR: no se renderiza"; exit 1; }
python -X utf8 videos/fo_malvados_15/atlas/_final.py T5
