# -*- coding: utf-8 -*-
"""Voz de la DEMO «Páramos de Poniente» del Kit Atlas 3D (3-dic-2026): Remy Eleven = el clon de Remy en ElevenLabs de la
CUENTA 4 (`85fXV7fDzTkc42RZ8wJT`; la cuenta 3 no tiene saldo), eleven_v4_turbo, sin [whispers]/[excited]/[shouts]. Una toma
por frase → voz/fNN.wav + voz/frases.json (duración, inicio global y palabras con tiempos de Whisper).
Whisper corre en CPU (int8): la GPU es de los renders (turno.py), y esto no la necesita.
Datos: _investigacion.md (wowpedia/warcraft.wiki.gg, Wowhead Forever en español). La voz no cita fuentes (R22).

  python videos/_demo_atlas_poniente/narracion.py [n ...]   regenera las frases n (o las que falten) y vuelve a medir
"""
import json
import os
import re
import sys
import types

RAIZ = r"C:\FabricaAnimaciones"
sys.path.insert(0, os.path.join(RAIZ, "nucleo"))
AQUI = os.path.dirname(os.path.abspath(__file__))

from guion_demo import FRASES, PAUSA, INICIO  # noqa: E402

REMY4 = "85fXV7fDzTkc42RZ8wJT"
VOZ = dict(motor="elevenlabs", voice_id=REMY4, modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "shout"), por_cuenta={4: REMY4},
           referencia=r"C:\chatterbox_voices\RemyOriginal_applio.wav")
PROMPT = ("Páramos de Poniente, Ventormenta, Bosque de Elwynn, Colina del Centinela, Arroyo de la Luna, Minas de la Muerte, "
          "Hermandad Defias, Edwin VanCleef, Gryan Mantorrecio, Tiffin Wrynn, canteros, gólems, goblins.")


def limpio(f):
    return re.sub(r"\[[^\]]+\]\s*", "", f).strip()


def main():
    solo = set(int(x) for x in sys.argv[1:])
    vz = os.path.join(AQUI, "voz"); os.makedirs(vz, exist_ok=True)
    for i in solo:
        p = os.path.join(vz, f"f{i:02d}.wav")
        if os.path.exists(p):
            os.remove(p)
    config = types.ModuleType("config")
    guion = types.ModuleType("guion"); guion.VOZ_POR_FRASE = {}
    sys.modules["config"] = config; sys.modules["guion"] = guion
    tmp = os.path.join(vz, "_tomas"); os.makedirs(tmp, exist_ok=True)
    pend = [("f", f"{i:02d}", f) for i, f in enumerate(FRASES) if not os.path.exists(os.path.join(vz, f"f{i:02d}.wav"))]
    if pend:
        config.VOZ = VOZ
        config.FRASES_TTS = {f"f_{i:02d}": f for i, f in enumerate(FRASES)}
        os.chdir(AQUI)
        import tts_eleven
        tts_eleven.generar([(e, i, f) for e, i, f in pend], [1], None, tmp)
        for _, idx, _ in pend:
            os.replace(os.path.join(tmp, f"f_{idx}_s1.wav"), os.path.join(vz, f"f{idx}.wav"))
    from faster_whisper import WhisperModel
    import librosa
    m = WhisperModel(os.environ.get("MODELO", "large-v3"), device="cpu", compute_type="int8", cpu_threads=int(os.environ.get("HILOS", "4")))
    print("whisper listo", flush=True)
    previo = {}
    pj = os.path.join(vz, "frases.json")
    if os.path.exists(pj):
        previo = {d["i"]: d for d in json.load(open(pj, encoding="utf-8"))
                  if d["i"] < len(FRASES) and d.get("texto") == limpio(FRASES[d["i"]])}
    info = []
    for i, f in enumerate(FRASES):
        ruta = os.path.join(vz, f"f{i:02d}.wav")
        if i in previo and i not in solo:
            info.append(previo[i]); continue
        import time as _t; _t0 = _t.time()
        segs, _ = m.transcribe(ruta, language="es", word_timestamps=True, beam_size=1, temperature=0.0,
                               condition_on_previous_text=False, initial_prompt=PROMPT)
        segs = list(segs)
        pal = [[w.word.strip(), round(w.start, 2), round(w.end, 2)] for s in segs for w in s.words]
        info.append(dict(i=i, texto=limpio(f), dur=round(librosa.get_duration(path=ruta), 3), palabras=pal))
        print(i, info[-1]["dur"], f"({_t.time() - _t0:.0f} s)", " ".join(p[0] for p in pal), flush=True)
    t, ini = INICIO, []
    for i, d in enumerate(info):
        t += PAUSA[i]; ini.append(round(t, 2)); t += d["dur"]
    for d, s in zip(info, ini):
        d["inicio"] = s
    json.dump(info, open(pj, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("total voz", round(sum(d["dur"] for d in info), 1), "· fin", round(t, 1))


if __name__ == "__main__":
    main()
