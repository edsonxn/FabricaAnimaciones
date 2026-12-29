#!/bin/bash
# 29-dic: frase de Fia en su sitio y a la altura del narrador -> mezcla -> MASTER de respaldo. SIEMPRE dentro de turno.py
cd "$(dirname "$0")/../.." || exit 1
export PYTHONIOENCODING=utf-8 PYTHONUTF8=1 FAB_WHISPER_INT8=1
V=er_fia_atrocidades
for i in 1 2 3 4; do
  python fab.py $V ambiente || exit 1
  python fab.py $V mezcla || exit 1
  (cd videos/$V && python _nivel_citas.py audio/final.wav | tee _nivel.log; exit ${PIPESTATUS[0]}) && break
  python - <<'P'
import re
L = open("videos/er_fia_atrocidades/_nivel.log", encoding="utf-8").read().splitlines()
p = "videos/er_fia_atrocidades/guion.py"; t = open(p, encoding="utf-8", newline="").read()
for l, s in zip([x for x in L if "diferencia" in x], ("scene-001", "scene-128")):
    d = float(re.search(r"diferencia ([-+][\d.]+)", l)[1])
    if abs(d) > 1.0:
        v = float(re.search(rf'ambiente_por=.*?"{s}": ([\d.]+)', t)[1]); n = round(v * 10 ** (-d / 20), 2)
        t = re.sub(rf'(ambiente_por=\{{.*?"{s}": )[\d.]+', lambda m: m[1] + str(n), t, count=1); print(s, v, "->", n)
open(p, "w", encoding="utf-8", newline="").write(t)
P
done
(cd videos/$V && python _nivel_citas.py audio/final.wav) || { echo NIVEL_MAL; exit 1; }
(cd videos/$V && python _oye_guacala.py; python _citas_mezcla.py)
python fab.py $V final || exit 1
python fab.py $V verificar; echo "verificar $?"
(cd videos/$V && python _nivel_citas.py salida/${V}_MASTER.mp4)
mkdir -p videos/$V/salida/respaldo && cp videos/$V/salida/${V}_MASTER.mp4 videos/$V/salida/respaldo/er_fia_voz_29dic.mp4
echo RESPALDO_LISTO
