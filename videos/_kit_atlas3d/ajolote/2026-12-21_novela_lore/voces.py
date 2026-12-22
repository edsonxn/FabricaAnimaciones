# -*- coding: utf-8 -*-
"""Voces de «Los verdaderos amos» (biblioteca pública de ElevenLabs, sin clones ni Zabra). python voces.py casting"""
import io, os, sys
from concurrent.futures import ThreadPoolExecutor
import librosa, numpy as np
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(A, "..", "..", "..", "..", "nucleo"))
import tts_eleven
LINEAS = dict(
    o1=("orco", "[exhausted] Solo obedecemos… [short pause] a los dragones."),
    s1=("solomon", "[nervous] Mi señor, ¡a los orcos los mandan dragones!"),
    b1=("bolvar", "[surprised] ¿Dragones? [short pause] ¡Imposible!"),
    p1=("prestor", "[amused] Pobre anciano. [short pause] El miedo ve alas donde no las hay."),
    b2=("bolvar", "[serious] Sin pruebas, no hay ejército."),
    p2=("prestor", "[amused] ¿Pruebas? [short pause] Jamás las tendrá."))
CAND = dict(orco=dict(salvatore="t3eeeqhBjrUqcrPvDqUn", dios="HNSF1CTQmub252yhXROX"),
            solomon=dict(adam="uTj6dfxWdxBvkIpam14f", charlie="Yb8JGzcZyW5YYzenhRCm"),
            bolvar=dict(lorenzo="9VIVvGo8sgpRzsz9ndfa", charly="aYGtzYH5cHWumdJ1TGA1"),
            prestor=dict(soraya="TNI5EQSCUrYwvhb2wpzt", kate="GU72V6Yk5oxNHCpv7yxQ"))
def tts(a):
    lid, nom, vid, txt, seed = a
    f = os.path.join(A, "audio", "casting", f"{lid}_{nom}_{seed}.mp3")
    if not os.path.exists(f):
        r = tts_eleven.post(f"text-to-speech/{vid}?output_format=mp3_44100_128", json=dict(text=txt, model_id="eleven_v4_turbo", seed=seed, language_code="es", voice_settings=dict(stability=0.5)), timeout=100)
        if r.status_code != 200: return lid, nom, "ERROR", r.status_code, r.text[:160]
        open(f, "wb").write(r.content)
    y, sr = librosa.load(f, sr=16000)
    yt, _ = librosa.effects.trim(y, top_db=35); f0 = librosa.yin(yt, fmin=55, fmax=400, sr=sr)
    return lid, nom, seed, f"{len(yt)/sr:.2f}s", f"f0 {np.median(f0):.0f} Hz"
if __name__ == "__main__":
    T = [(l, n, v, t, s) for l, (p, t) in LINEAS.items() for n, v in CAND[p].items() for s in (1, 2)]
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(tts, T): print(*r)
