# cierre de una o más tomas cuyo .json nuevo vive en tomas_b (T3, T4): espera ser su turno DESPUÉS de T2 y T5, pasa las tomas a tomas/, chequea y renderiza solo con 0 ERROR
cd /c/FabricaAnimaciones; export PYTHONIOENCODING=utf-8; unset FAB_TOMAS; A=videos/fo_malvados_15/atlas; L=$A/_cierre_$1.log
for t in T2 T5; do [ -f $A/final/$t.mp4 ] || { echo "falta final/$t.mp4: no se toca tomas/ ni se renderiza"; exit 1; }; done
python -X utf8 $A/_pasa_b.py "$@" || exit 1
bash $A/_chq.sh > $L 2>&1; grep -a "RESUMEN\|recicl\|   ERROR" $L
grep -aq "RESUMEN" $L || { echo "SIN RESUMEN: no se renderiza"; exit 1; }
grep -aq "   ERROR" $L && { echo "HAY ERROR: no se renderiza"; exit 1; }
python -X utf8 $A/_final.py "$@"
