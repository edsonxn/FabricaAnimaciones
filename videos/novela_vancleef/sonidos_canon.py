# -*- coding: utf-8 -*-
"""Segundos de cada golpe de `canon` para la mezcla (los lee de la toma ya generada): python sonidos_canon.py → sonidos_canon.json · {t (s de escena), T (s absolutos), que}"""
import json, os
A = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(A + "/toma/canon.json", encoding="utf8")); a = D["de"]; o = []
for c in D["capas"]:
    q = c["tipo"]; t = c.get("t")
    if t is None: continue
    if q == "chispazo": s = f"choque {c['entre'][0]}–{c['entre'][1]} fuerza {c.get('fuerza')}" if not c.get("sinChispas") else f"Mamporro toca la cubierta (golpe sordo, fuerza {c.get('fuerza')})"
    elif q == "explota": s = "polvo: Mamporro cae del salto" if c.get("seca") else ("CAÑONAZO" if c.get("humo", 0) > 3 else "fogonazo de la recámara")
    elif q == "tiro": s = "disparo de Olmo a Mamporro"
    elif q == "conjuro": s = {"b0": "Fendrel suelta el hielo (los picos brotan del agua ~.1-.45 s después)", "mam": "bola de hielo de Fendrel a Mamporro", "marda": "Inés cura a Marda"}.get(c.get("a"), "conjuro") + f" · vuela {c.get('vuelo')} s"
    else: continue
    o.append(dict(t=round(t - a, 2), T=round(t, 2), que=s))
for c in D["capas"]:
    if c.get("tipo") == "actor":
        for x in c.get("acciones", []):
            s = {"DruidBearSwipe": "zarpazo del oso", "DruidBearBite": "mordida del oso", "BattleRoar": "rugido" + (" de Mamporro" if c["id"] == "mam" else " del oso"), "Attack2H": "Mamporro baja el mazo (el impacto es el choque mam–marda)", "Death": f"cae {c['id']}", "Kick": "patada", "ShieldBash": "escudazo de Marda"}.get(x[1])
            if s and a <= x[0] <= D["a"]: o.append(dict(t=round(x[0] - a, 2), T=round(x[0], 2), que=s))
o.sort(key=lambda z: z["t"]); json.dump(o, open(A + "/sonidos_canon.json", "w", encoding="utf8"), ensure_ascii=False, indent=0); [print(f"{z['t']:6.2f}  {z['que']}") for z in o]
