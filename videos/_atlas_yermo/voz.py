# -*- coding: utf-8 -*-
"""Voz de la DEMO del Kit Atlas 3D en Radio Yermo (2-dic-2026): «el Locutor» = el Profeta de ElevenLabs con el filtro de radio
del Yermo en MODO B (nucleo/fx_radio.py; canales/radio_yermo.json): saludo, remates y despedida por la radio (radio + sintonía),
los datos con el narrador cerca del micrófono (tinte).

Tema: «Fallout 3 nació de un mapa» (el Yermo Capital, la Cuenca Tidal y el agua). Datos de Nukapedia, leídos con su API el 2-dic
(wikitexto en el scratchpad de la sesión; resumen en ESTADO.md § «Fuentes»): Tidal Basin (la entrevista de Pagliarulo en EDGE,
18-ene-2026: un mapa real visto desde arriba del Jefferson Memorial y la Cuenca Tidal → «tiene que ser sobre el agua»), Potomac
River (cauce casi seco con charcos radiactivos, chatarra y mirelurks), Project Purity (James y Catherine; millones de galones;
agua gratis a todos los asentamientos grandes; Bigsley la vende contra las órdenes; solo la cuenca queda limpia, pasando el
puente sigue irradiada; plantas verdes en la orilla), Take It Back! (Liberty Prime sale de la Ciudadela colgado de una grúa,
cruza el puente del Potomac, tira sus bombas nucleares en momentos fijos) y Deacon (citas de videos/fo_yermo_capital).

  python videos/_atlas_yermo/voz.py [n ...]     regenera las frases n (o las que falten), aplica el filtro y mide palabras
Salida: voz/limpia/fNN.wav (toma de ElevenLabs), voz/fNN.wav (con filtro) y voz/frases.json (duración, filtro y palabras).
"""
import json
import os
import re
import sys
import types

RAIZ = r"C:\FabricaAnimaciones"
sys.path.insert(0, os.path.join(RAIZ, "nucleo"))
AQUI = os.path.dirname(os.path.abspath(__file__))

# (texto, filtro) — filtro: radio | tinte ; «+sint» = estática de sintonía antes (la pone montaje.py)
FRASES = [
    ("[deadpan] Buenos días, Yermo. Aquí Radio Yermo, y hoy, en vez de canciones, les traigo un mapa.", "radio+sint"),
    ("Porque Fallout tres nació de un mapa.", "tinte"),
    ("Su diseñador principal miró un mapa real, visto desde arriba: el Monumento a Jefferson, y junto a él, la Cuenca Tidal. "
     "Y lo supo al instante: el juego tenía que tratar del agua.", "tinte"),
    ("Doscientos años después de las bombas, este es el Yermo Capital. Y el Potomac, que lo cruza, ya casi no es un río: "
     "es un cauce seco, con charcos radiactivos, chatarra y mirelurks.", "tinte"),
    ("La poca agua que queda está encerrada aquí, en la cuenca. Igual de irradiada.", "tinte"),
    ("Por eso James y Catherine montaron ahí el Proyecto Pureza: un purificador gigante, capaz de limpiar millones de galones "
     "de agua de una sola vez.", "tinte"),
    ("Pero en 2277 lo tenía el Enclave. Y para recuperarlo, la Hermandad del Acero sacó a Liberty Prime de la Ciudadela… "
     "colgado de una grúa.", "tinte"),
    ("El robot cruzó el puente del Potomac aplastando al Enclave, tirando bombas nucleares como quien tira piedras, "
     "hasta abrirse paso al monumento.", "tinte"),
    ("El purificador se encendió, la cuenca quedó limpia, y hasta las plantas de la orilla reverdecieron.", "tinte"),
    ("[deadpan] Eso sí: pasando el puente, el río sigue igual de radiactivo. Detalles.", "radio"),
    ("Luego, el Elder Lyons ordenó repartir el agua gratis a todos los asentamientos grandes del Yermo.", "tinte"),
    ("Tan gratis, que la Hermandad no daba abasto, y el escriba a cargo, Bigsley, terminó vendiéndola contra las órdenes "
     "del Elder.", "tinte"),
    ("Diez años después, en Boston, Deacon todavía extraña el Yermo Capital, porque allá sí te puedes tomar el agua.", "tinte"),
    ("Según él, la región exporta agua purificada, tecnología decente y una secta suicida que adora la radiación.", "tinte"),
    ("[deadpan] Todo eso salió de un mapa. Esto fue Radio Yermo: suscríbete, y bebe de la cuenca, no del río.", "radio+sint"),
]
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
PROMPT = ("Radio Yermo, Fallout tres, Monumento a Jefferson, Cuenca Tidal, Yermo Capital, Potomac, mirelurks, James, Catherine, "
          "Proyecto Pureza, Enclave, Hermandad del Acero, Liberty Prime, Ciudadela, Elder Lyons, Bigsley, Deacon, Boston.")


def limpio(f):
    return re.sub(r"\[[^\]]+\]\s*", "", f).strip()


def main():
    import numpy as np
    import soundfile as sf
    import fx_radio
    solo = set(int(x) for x in sys.argv[1:])
    vz = os.path.join(AQUI, "voz"); lz = os.path.join(vz, "limpia")
    os.makedirs(lz, exist_ok=True)
    for i in solo:
        for p in (os.path.join(lz, f"f{i:02d}.wav"), os.path.join(vz, f"f{i:02d}.wav")):
            if os.path.exists(p):
                os.remove(p)
    config = types.ModuleType("config")
    guion = types.ModuleType("guion"); guion.VOZ_POR_FRASE = {}
    sys.modules["config"] = config; sys.modules["guion"] = guion
    tmp = os.path.join(vz, "_tomas"); os.makedirs(tmp, exist_ok=True)
    for i in range(len(FRASES)):            # tomas que ya llegaron (p. ej. si falló el registro de tts_eleven)
        t = os.path.join(tmp, f"f_{i:02d}_s1.wav")
        if i not in solo and os.path.exists(t) and not os.path.exists(os.path.join(lz, f"f{i:02d}.wav")):
            os.replace(t, os.path.join(lz, f"f{i:02d}.wav"))
    pend = [("f", f"{i:02d}", f) for i, (f, _) in enumerate(FRASES) if not os.path.exists(os.path.join(lz, f"f{i:02d}.wav"))]
    if pend:
        config.VOZ = VOZ
        config.FRASES_TTS = {f"f_{i:02d}": f for i, (f, _) in enumerate(FRASES)}
        os.chdir(AQUI)                      # tts_eleven escribe su registro en voz/eleven_log.json
        import tts_eleven
        tts_eleven.generar([(e, i, f) for e, i, f in pend], [1], None, tmp)
        for _, idx, _ in pend:
            os.replace(os.path.join(tmp, f"f_{idx}_s1.wav"), os.path.join(lz, f"f{idx}.wav"))
    # filtro de radio (modo B) sobre la toma limpia
    for i, (_, fx) in enumerate(FRASES):
        x, sr = sf.read(os.path.join(lz, f"f{i:02d}.wav"), dtype="float32")
        if x.ndim > 1:
            x = x.mean(1)
        y = fx_radio.radio(x.astype(np.float64), sr) if fx.startswith("radio") else fx_radio.tinte(x.astype(np.float64), sr)
        sf.write(os.path.join(vz, f"f{i:02d}.wav"), np.asarray(y, np.float32), sr)
    # palabras con tiempos (Whisper large-v3 sobre la toma LIMPIA)
    from faster_whisper import WhisperModel
    import librosa
    m = WhisperModel("large-v3", device="cuda", compute_type="int8_float16")
    info = []
    for i, (f, fx) in enumerate(FRASES):
        ruta = os.path.join(lz, f"f{i:02d}.wav")
        segs, _ = m.transcribe(ruta, language="es", word_timestamps=True, beam_size=5, initial_prompt=PROMPT)
        pal = [[w.word.strip(), round(w.start, 2), round(w.end, 2)] for s in segs for w in s.words]
        info.append(dict(i=i, texto=limpio(f), filtro=fx, dur=round(librosa.get_duration(path=ruta), 3), palabras=pal))
        print(i, info[-1]["dur"], " ".join(p[0] for p in pal), flush=True)
    json.dump(info, open(os.path.join(vz, "frases.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("total", round(sum(d["dur"] for d in info), 1))


if __name__ == "__main__":
    main()
