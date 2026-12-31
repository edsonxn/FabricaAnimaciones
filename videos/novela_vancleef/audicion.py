"""Audición: dos líneas del libreto por candidata. python audicion.py → audio/casting/<id>_<cand>_1.mp3 + medidas"""
import json, os, sys, time
from concurrent.futures import ThreadPoolExecutor
A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, "C:/FabricaAnimaciones/nucleo"]
import tts_eleven, librosa, numpy as np
from libreto import E
CAND = dict(
 nina=dict(gaby="n4GNpJP6Y2Nd09pDtetA", gaby2="yqTu7PvIL2rV3ubtjNlx", fruna="2CGcaXd1E04jesxY7nfq", leo="ihKwLOjVUMG4lgUI6meZ"),
 hope=dict(daniela="2aDqA8lxxUgkAZpuP7vg", norah="kcQkGnn0HAT2JRDQ4Ljp"), marda=dict(erika="r3SDVYUIvcC4EweQtSj0", emma="tbfu7H6JPPlpF9clW89V"),
 edwin=dict(luis="KuCuu213C5LmCbAvbEb8", enrique="iDEmt5MnqUotdwCIVplo", faraon="8mBRP99B2Ng2QwsJMFQl"), nuevo=dict(santiago="15bJsujCI3tcDWeoZsQP", antonio="htFfPSZGJwjBv1CL0aMD"),
 mam=dict(faraon3="Rl2JPHsuEWSfwCD4ZHIQ", god="HNSF1CTQmub252yhXROX"), verde=dict(toby="Z7RrOqZFTyLpIlzCgfsp", snorre="JSV4pJFuHRMCWZTxkpoQ"), tomas=dict(abuelo="9TcPbUAhHnAV8mzFDAWU", tony="lRf3yb6jZby4fn3q3Q7M"),
 gryan=dict(mauricio="94zOad0g7T7K4oa7zhDq", alberto="l1zE9xgNpUTaQCZzpNJa"), sombra=dict(david="K3TeN3ZVK8WnOeJ0NYqZ", adam="eJiXLogOvRFCxGd83FGk"), olmo=dict(daniel="T7BErSAR6r6NDaGdTLKB", lalo="MWqKtvxRYrsfKFZfU1He"),
 ines=dict(fernanda="1aJyZpkt0vxhGPBnPyrs", camila="spPXlKT5a4JMfbhPRAzA"), fen=dict(ivan="oqO5cdAzjE5Ik5xWIZRL", tony="lRf3yb6jZby4fn3q3Q7M"))
if __name__ == "__main__":
    qs = {l[1] for e in E.values() for l in e["lineas"]}; print("quiénes:", sorted(qs), "sin candidata:", sorted(qs - set(CAND)))
    pub = {v["voice_id"]: v for g in json.load(open(A + "/voces_publicas.json", encoding="utf-8")).values() for v in g}
    for q, cs in CAND.items():
        for n, v in cs.items():
            r = pub.get(v, {}).get("rate"); 
            if r not in (None, 1, 1.0): print("TARIFA", q, n, r)
    def L(q):
        ls = [l for e in E.values() for l in e["lineas"] if l[1] == q]; return sorted(ls, key=lambda l: abs(len(l[2]) - 75))[:2]
    T = [(l[0], n, v, l[2]) for q, cs in CAND.items() if q in qs for n, v in cs.items() for l in L(q)]
    print("caracteres", sum(len(t[3]) for t in T), "≈ créditos", round(.22 * sum(len(t[3]) for t in T)))
    if "--seco" in sys.argv: sys.exit()
    def uno(t):
        lid, n, vid, txt = t; f = f"{A}/audio/casting/{lid}_{n}_1.mp3"
        if not os.path.exists(f):
            r = tts_eleven.post(f"text-to-speech/{vid}?output_format=mp3_44100_128", json=dict(text=txt, model_id="eleven_v4_turbo", seed=1, language_code="es", voice_settings=dict(stability=.5)), timeout=90)
            if r.status_code != 200: return lid, n, f"ERROR {r.status_code} {r.text[:100]}"
            open(f, "wb").write(r.content)
        y, sr = librosa.load(f, sr=16000); y, _ = librosa.effects.trim(y, top_db=35); f0, v, _ = librosa.pyin(y, fmin=60, fmax=480, sr=sr); f0 = f0[v]
        st = 12 * np.log2(f0 / np.median(f0)) if len(f0) > 5 else np.zeros(2)
        return lid, n, dict(dur=round(len(y) / sr, 1), f0=int(np.median(f0)) if len(f0) else 0, rango=round(float(np.percentile(st, 95) - np.percentile(st, 5)), 1))
    with ThreadPoolExecutor(5) as ex:
        for r in ex.map(uno, T): print(*r, flush=True)
