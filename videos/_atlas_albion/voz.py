# -*- coding: utf-8 -*-
"""Voz de la prueba de Albion (24-dic-2026): ElevenLabs v4 turbo, inglés, cuenta 4, una sola toma con tiempos por letra.
    python voz.py <nombre> <voice_id> [semilla]   → voz/<nombre>.mp3 + voz/<nombre>.json (palabras con su segundo)"""
import base64, json, os, re, sys, requests
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo"))
import tts_eleven as T
FRASES = [
 "[serious] In 2020, an Albion guild lost over a billion silver. Nobody drew a sword.",
 "These are the Outlands. Die here, and you lose everything you carry.",
 "So players build guilds. And guilds fill vaults.",
 "Fricks was a friendly one. New players, welcome.",
 "One member earned their trust, all the way to officer.",
 "[serious] Then the loot began to disappear.",
 "The thief left a note: it was the plan all along.",
 "[serious] In Albion, the deadliest weapon is trust."]
if __name__ == "__main__":
    nombre, vid = sys.argv[1], sys.argv[2]; sem = int(sys.argv[3]) if len(sys.argv) > 3 else 7
    k = dict(T.cuentas())[4]
    r = requests.post(f"{T.URL}/text-to-speech/{vid}/with-timestamps?output_format=mp3_44100_128", headers={"xi-api-key": k}, timeout=120,
                      json=dict(text=" ".join(FRASES), model_id="eleven_v4_turbo", seed=sem, language_code="en", voice_settings=dict(stability=.5)))
    if r.status_code != 200: raise SystemExit(f"{r.status_code} {r.text[:300]}")
    d = r.json(); open(f"{AQUI}/voz/{nombre}.mp3", "wb").write(base64.b64decode(d["audio_base64"]))
    a = d["alignment"]; pal, act, en = [], None, False
    for c, s, e in zip(a["characters"], a["character_start_times_seconds"], a["character_end_times_seconds"]):
        if c == "[": en = True
        if not en and not c.isspace():
            act = act or ["", s, e]; act[0] += c; act[2] = e
        elif act: pal.append(act); act = None
        if c == "]": en = False
    if act: pal.append(act)
    json.dump(pal, open(f"{AQUI}/voz/{nombre}.json", "w", encoding="utf-8"), ensure_ascii=False)
    print(nombre, "créditos", r.headers.get("character-cost"), "fin", pal[-1][2], "|", " ".join(f"{p}@{s:.1f}" for p, s, _ in pal if p[-1] in ".,…"))
