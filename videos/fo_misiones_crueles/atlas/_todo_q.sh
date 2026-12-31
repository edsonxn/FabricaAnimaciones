# 31-dic: cuadros de T1 (segundos tocados) y T2-T6, cada uno en SU turno de la fila; si una truena, las demas siguen. Correrlo SUELTO (el solo pasa por _cede.sh y turno.py):
#   bash videos/fo_misiones_crueles/atlas/_todo_q.sh > videos/fo_misiones_crueles/atlas/_todo_q.log 2>&1
cd /c/FabricaAnimaciones
for s in _q1c _q2 _q3 _q4 _q5 _q6; do bash videos/fo_misiones_crueles/atlas/_cede.sh $s.sh || echo "FALLO $s"; done
echo LISTO
