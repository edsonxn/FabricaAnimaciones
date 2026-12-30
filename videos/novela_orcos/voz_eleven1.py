"""Voz definitiva de Thralldos en la escena 1 (NLM Thralldos, cuenta 4). python voz_eleven1.py saldo | graba <modelo> <semilla> [g1 g3…] → audio/eleven/<modelo>_<semilla>_<g>.mp3
Tope de 200 créditos para esta escena (Tlacuache, 29-dic): el gasto se suma en audio/eleven/gasto.json."""
import json, os, sys, requests
A = "C:/FabricaAnimaciones/videos/novela_orcos/"; sys.path.insert(0, "C:/FabricaAnimaciones/nucleo"); os.chdir("C:/FabricaAnimaciones"); import tts_eleven as E
H = {"xi-api-key": dict(E.cuentas())[4]}; G = A + "audio/eleven/gasto.json"; V = json.load(open(A + "voces.json", encoding="utf-8"))["roko"]["voice_id"]
L = {"g1": "[proud, heroic] ¡Soy un guerrero… de la Horda!", "g2": "[epic, triumphant] ¡Y mi nombre… será leyenda!", "g3": "[deadpan, defeated] Dos.", "g4": "[deadpan, tired] Tres."}
def saldo(): r = requests.get(E.URL + "/user/subscription", headers=H, timeout=30).json(); return r["character_limit"] - r["character_count"], r["character_count"]
if sys.argv[1] == "saldo": print("queda", *saldo())
else:
    m, s = sys.argv[2:4]; g = json.load(open(G)) if os.path.exists(G) else 0
    for k in sys.argv[4:] or L:
        if g + len(L[k]) * .5 > 195: sys.exit("tope alcanzado: %s" % g)
        r = requests.post(f"{E.URL}/text-to-speech/{V}", headers=H, params=dict(output_format="mp3_44100_128"), timeout=90, json=dict(text=L[k], model_id=m, language_code="es", seed=int(s), voice_settings=dict(stability=.5)))
        if r.status_code != 200: print(k, r.status_code, r.text[:300]); continue
        c = float(r.headers.get("character-cost") or len(L[k])); g = round(g + c, 2); json.dump(g, open(G, "w")); open(f"{A}audio/eleven/{m}_{s}_{k}.mp3", "wb").write(r.content); print(m, s, k, "costó", c, "· van", g)
