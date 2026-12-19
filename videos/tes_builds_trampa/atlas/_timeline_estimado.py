# -*- coding: utf-8 -*-
"""Línea de tiempo ESTIMADA (sin voz todavía) para la toma de PRUEBA del gancho (§R54/§R78). Mismo método que
tes_recompensas_nunca: cada palabra a ~2,6 palabras/s, pausa .45 s entre frases y .9 s entre escenas.
Texto = guion.py congelado (17-dic 08:00; antes un texto provisional). El gancho Atlas cubre intro_2-3 (~20 s, lazo_mara)
y el Templo de Mara de Riften va en reglas_0 (at_reglas); intro_4 queda para clip (separa las dos tomas).
Con la voz real manda ../timeline.json (fase 2) y la toma se re-ancla palabra por palabra.
    python atlas/_timeline_estimado.py  → atlas/_timeline_estimado.json (mismo formato que timeline.json)"""
import json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
import guion  # noqa: E402  (guion congelado, 17-dic: el texto real; la voz ya existe pero falta `tiempo`)
PROVISIONAL = [{"id": e["id"], "frases": e["frases"]} for e in guion.ESCENAS]
t, out = .3, {"escenas": [], "_estimado": True}
for e in PROVISIONAL:
    fr = []
    for i, txt in enumerate(e["frases"]):
        txt = re.sub(r"\[[^\]]*\]", "", txt)
        ws, t0 = [], t
        for w in txt.split():
            ws.append({"w": w, "s": round(t, 3)}); t += max(.22, .385 * len(re.sub(r"\W", "", w)) / 5.5)
        fr.append({"key": f"{e['id']}_{i}", "t0": round(t0, 3), "t1": round(t, 3), "words": ws}); t += .45
    out["escenas"].append({"id": e["id"], "frases": fr}); t += .45
json.dump(out, open(os.path.join(AQUI, "_timeline_estimado.json"), "w", encoding="utf-8"), ensure_ascii=False)
for e in out["escenas"]:
    for f in e["frases"]:
        print(f"  {f['key']:8} {f['t0']:6.1f} → {f['t1']:6.1f}")
