"""Voces de la parte 1 (o de los ids dados). python voces.py [--seco] [ids…] · SEM=1,2,3 → audio/casting/<id>_<cand>_<semilla>.mp3"""
import os, sys, json
from concurrent.futures import ThreadPoolExecutor
A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, "C:/FabricaAnimaciones/nucleo"]
import tts_eleven
from audicion import CAND
from libreto import E, PARTE1
DIS = json.load(open(A + "/disenadas.json", encoding="utf-8"))      # voces propias (disena.py guardar); la niña es de catálogo
USA = {q: ["prop"] for q in "hope marda edwin nuevo mam verde tomas gryan sombra olmo ines fen salma saldean".split()} | dict(nina=["leo"])
CORO = [(q, "coro" + q) for q in ("nuevo", "olmo", "sombra", "gryan", "mam")]
vid = lambda q, n: CAND["nina"]["leo"] if q == "nina" else DIS[q]["voice_id"]
def main():      # --rol=a,b solo esos personajes · --todo = capítulo entero (si no, parte 1) · ids sueltos = solo esas líneas
    ids = [a for a in sys.argv[1:] if not a.startswith("--")]; SEM = [int(x) for x in os.environ.get("SEM", "1,2,3").split(",")]
    rol = next((a[6:].split(",") for a in sys.argv if a.startswith("--rol=")), None)
    L = [l for k in (E if ids or "--todo" in sys.argv else PARTE1) for l in E[k]["lineas"] if not ids or l[0] in ids]
    T = [(l[0], n, vid(q, n), l[2], s) for l in L for q, n in (CORO if l[1] == "todos" else [(l[1], n) for n in USA.get(l[1], [])]) if not rol or q in rol for s in SEM]
    T = [t for t in T if not os.path.exists(f"{A}/audio/casting/{t[0]}_{t[1]}_{t[4]}.mp3")]
    print(len(L), "líneas ·", len(T), "tomas · ≈ créditos", round(.22 * sum(len(t[3]) for t in T)))
    if "--seco" in sys.argv: return
    tts_eleven._activa = 2      # directo a la cuenta 3 (la 1 y la 2 no tienen saldo)
    def uno(t):
        import time
        lid, n, vid, txt, s = t
        for i in range(4):
            r = tts_eleven.post(f"text-to-speech/{vid}?output_format=mp3_44100_128", json=dict(text=txt, model_id="eleven_v4_turbo", seed=s, language_code="es", voice_settings=dict(stability=.5)), timeout=90)
            if r.status_code != 409: break
            time.sleep(3 * (i + 1))
        if r.status_code != 200: return f"ERROR {lid} {n} {s} {r.status_code} {r.text[:90]}"
        open(f"{A}/audio/casting/{lid}_{n}_{s}.mp3", "wb").write(r.content)
    with ThreadPoolExecutor(5) as ex: err = [r for r in ex.map(uno, T) if r]
    print("\n".join(err) or "sin errores")
if __name__ == "__main__": main()
