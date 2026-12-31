# -*- coding: utf-8 -*-
"""REGLA (el usuario, 10-nov-2026): la voz NUNCA habla en otro idioma. Applio (Edge TTS RemyMultilingual + RVC) a veces lee una
oración entera en inglés/francés/italiano/portugués porque una palabra extranjera («Terminator», «Kyle») le hace creer que la frase
es de otro idioma. `seleccionar` mide el idioma de la TOMA ENTERA (p >= 0,90): una oración corta en otro idioma se esconde dentro
de una toma larga, y `IDIOMA_LIBRE` dejaba pasar tomas malas. Este chequeo mide CADA ORACIÓN (segmento de Whisper) de cada toma
elegida (`voz/final/*.wav`) y sale con código 3 si alguna no es español.

    python nucleo/idioma_voz.py <video> [--umbral 0.80] [--solo intro_4,s05_0]
Escribe voz/idioma.json. Arreglo: reescribir la frase (FONETICA en español para el nombre extranjero: «Terminátor», «Cáil»;
oraciones más largas, nunca de 1-3 palabras) y regenerar SOLO esa frase. Nunca `IDIOMA_LIBRE` sin oírla.
"""
import argparse
import glob
import json
import os
import sys

import numpy as np


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--umbral", type=float, default=0.80)
    ap.add_argument("--solo", default="")
    ap.add_argument("--idioma", default=None)
    a = ap.parse_args()
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "videos", a.video)
    os.chdir(base)
    if not a.idioma:   # 15-dic-2026 (mc_herobrine, canal en inglés): el idioma es el de VOZ["idioma"] del guion; si no, español
        import re
        m = re.search(r'^VOZ\s*=\s*dict\((?:[^)]|\n)*?idioma\s*=\s*"(\w+)"', open("guion.py", encoding="utf-8").read(), re.M)
        a.idioma = m.group(1) if m else "es"
    from faster_whisper import WhisperModel
    import librosa
    _cpu = bool(os.environ.get("FAB_WHISPER_CPU"))   # como tts_select: CPU cuando otra sesión llena la GPU (11-nov-2026)
    wm, medidas = None, 0                                       # Whisper se carga solo si hay alguna frase por medir
    cargar = lambda: WhisperModel("large-v3", device="cpu" if _cpu else "cuda", compute_type="int8" if _cpu else ("int8_float16" if os.environ.get("FAB_WHISPER_INT8") else "float16"))   # INT8 en GPU: como tts_select (27-dic-2026)
    solo = {s for s in a.solo.split(",") if s}
    res, malas = {}, []
    # avance a disco (27-dic-2026, gta_secretos_leonida: el tope de memoria lo mataba y empezaba de cero): una frase ya medida se reusa
    # mientras su wav no cambie. 30-dic-2026 (vigilante de rendimiento): ya no se borra al terminar; cada video la corría ENTERA
    # 3-6 veces tras rehacer unas pocas frases. FAB_IDIOMA_DE_NUEVO=1 = medir todas otra vez.
    cache_p = "voz/idioma_parcial.json"
    cache = json.load(open(cache_p, encoding="utf-8")) if os.path.exists(cache_p) and not os.environ.get("FAB_IDIOMA_DE_NUEVO") else {}
    sys.path.append(os.path.dirname(os.path.abspath(__file__)))
    from avance import de                                       # el % real en la vista Máquina
    for p in de(sorted(glob.glob("voz/final/*.wav")), "frases"):
        key = os.path.basename(p)[:-4]
        marca = f"{a.idioma}|{os.path.getsize(p)}|{int(os.path.getmtime(p))}"
        # 31-dic-2026: con --solo, voz/idioma.json quedaba con ESA frase y `chequeo` decía «OK 1 frases». Lo ya medido y al día
        # entra también; lo que nadie ha medido se queda fuera, como antes.
        if solo and key not in solo and cache.get(key, {}).get("marca") != marca:
            continue
        if cache.get(key, {}).get("marca") == marca:
            res[key] = cache[key]["partes"]
            malas += [(key, q["t0"], q["t1"], q["p"], q["otro"], q["texto"]) for q in res[key] if q["p"] < a.umbral]
            continue
        wm, medidas = wm or cargar(), medidas + 1
        y, sr = librosa.load(p, sr=16000)
        segs, _ = wm.transcribe(y, language=a.idioma, beam_size=1, vad_filter=True)
        partes = []
        for s in segs:
            t0, t1 = max(0, s.start - .05), s.end + .05
            if t1 - t0 < 0.9:
                continue
            trozo = y[int(t0 * sr):int(t1 * sr)]
            _, info = wm.transcribe(trozo, language=None, beam_size=1)
            probs = dict(info.all_language_probs or [])
            pe = round(probs.get(a.idioma, 0.0), 3)
            otro = max(((k, v) for k, v in probs.items() if k != a.idioma), key=lambda kv: kv[1], default=("?", 0))
            partes.append(dict(t0=round(t0, 2), t1=round(t1, 2), texto=s.text.strip(), p=pe, otro=otro[0], p_otro=round(otro[1], 3)))
            if pe < a.umbral:
                malas.append((key, t0, t1, pe, otro[0], s.text.strip()))
        res[key] = partes
        cache[key] = dict(marca=marca, partes=partes)
        json.dump(cache, open(cache_p, "w", encoding="utf-8"), ensure_ascii=False)
    json.dump({k: v for k, v in cache.items() if os.path.exists(f"voz/final/{k}.wav")}, open(cache_p, "w", encoding="utf-8"), ensure_ascii=False)
    json.dump(res, open("voz/idioma.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(res)} frases revisadas ({medidas} medidas ahora, {len(res) - medidas} sin cambios) oración por oración (umbral p({a.idioma}) >= {a.umbral})")
    for key, t0, t1, pe, ot, tx in malas:
        print(f"  X {key} {t0:.1f}-{t1:.1f} s  p({a.idioma})={pe:.2f}  suena a «{ot}»: {tx[:90]}")
    if malas:
        print("Arreglo: FONETICA en español para el nombre extranjero / reescribir la oración, regenerar SOLO esas frases.")
        sys.exit(3)
    print("OK todas las oraciones en", a.idioma)


if __name__ == "__main__":
    main()
