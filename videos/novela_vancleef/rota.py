"""Cambia de lugar las voces propias en la cuenta 3 (solo 6 caben): python rota.py quita=hope,edwin pon=gryan:1,ines:3
Solo borra voces de disenadas.json cuyo nombre empieza con «NLM »; se pueden volver a guardar desde audio/diseno/ids.json."""
import json, subprocess, sys, requests, disena as d
K = {"xi-api-key": d.KEY}; U = d.tts_eleven.URL; a = dict(x.split("=") for x in sys.argv[1:]); S = d.lee(d.SAL); I = d.lee(d.IDS)
hay = {v["voice_id"]: v["name"] for v in requests.get(U + "/voices", headers=K, timeout=30).json()["voices"]}
for q in filter(None, a.get("quita", "").split(",")):
    v = S[q]["voice_id"]
    if v not in hay: print(q, "ya no estaba"); continue
    assert hay[v].startswith("NLM ") and len(I[q]) >= S[q]["version"], (q, hay[v]); print("quita", hay[v], requests.delete(f"{U}/voices/{v}", headers=K, timeout=30).status_code)
for x in filter(None, a.get("pon", "").split(",")): print(subprocess.run([sys.executable, "-X", "utf8", "disena.py", "guardar", *x.split(":")], capture_output=True, text=True, encoding="utf-8").stdout.strip()[:200])
