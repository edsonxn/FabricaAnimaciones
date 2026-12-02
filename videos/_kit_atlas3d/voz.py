# -*- coding: utf-8 -*-
"""Voz de la prueba del kit ATLAS 3D con la voz del canal Crónicas de Warcraft: REMY.
MOTOR "remy_eleven" (por defecto) = el clon de Remy en ElevenLabs (cuentas 2-3, eleven_v4_turbo): mismo timbre que Applio
pero sin el acento francés de Edge («A l'est», «Dragon», «Montana-Roras» salieron así con Applio el 2-dic).
MOTOR "applio" = Edge TTS + RVC RemyOriginal (frases < 200 caracteres, sin corchetes, fonética para el inglés).
Una toma por frase → voz/fNN.wav + voz/frases.json (duración y palabras con tiempos de Whisper, para sincronizar efectos).
(Versiones viejas: Johnny en voz_johnny/, Applio en voz_applio/.)

  python videos/_kit_atlas3d/voz.py [n ...]     regenera las frases n (o las que falten) y vuelve a medir las palabras
"""
import json, os, sys, types
RAIZ = r"C:\FabricaAnimaciones"
sys.path.insert(0, os.path.join(RAIZ, "nucleo"))
AQUI = os.path.dirname(os.path.abspath(__file__))

FRASES = [
    "Al este del Bosque de Elwynn, entre montañas rojas, hay un pueblo que nunca duerme tranquilo: Villa del Lago.",
    "Su magistrado, Solomon, lo resume en una frase: «Vivimos bajo un asedio constante». [deadpan] Y no exagera.",
    "Desde Las Estepas Ardientes, al norte, bajaron los orcos Roca Negra, y se quedaron con el Fuerte de Petravista.",
    "Al frente de los ataques está el orco Gath'Ilzogg, y hay precio por su cabeza.",
    "Luego están los gnolls. Y los Pielsombra ni siquiera piensan por sí mismos: el brujo Morganth los tiene dominados desde su torre.",
    "Así que Solomon pidió ayuda. Escribió a los Páramos de Poniente, y también a Villa Oscura.",
    "Las dos respuestas fueron que no. [sarcastic] Nada une tanto a los vecinos como el problema de otro.",
    "Pero los orcos tampoco son los que mandan aquí. Detrás de los Roca Negra está el Vuelo Negro. Dragones.",
    "Cuando se lo contaron al Alto señor Bolvar, en Ventormenta, su respuesta fue: «¿Dragones? ¡No es posible!». [amused] Lo era.",
    "Orcos en las montañas, gnolls en los caminos, dragones encima, y ni un solo aliado. Por eso Villa del Lago vive bajo asedio.",
]
# grafía que lee Applio (la pantalla conserva la real); de la más larga a la más corta
FONETICA = {"Gath'Ilzogg": "Gaz Ílzog", "Elwynn": "Éluin", "Morganth": "Mórganz", "Bolvar": "Bólvar", "Solomon": "Sólomon",
            "gnolls": "nols", "Ventormenta": "Ventorménta"}


def tts_texto(f):
    import re
    for k in sorted(FONETICA, key=len, reverse=True):
        f = re.sub(r"(?<![\wÁÉÍÓÚáéíóúñÑ'])" + re.escape(k) + r"(?![\wÁÉÍÓÚáéíóúñÑ])", FONETICA[k], f)
    return f.replace("«", "").replace("»", "")


MOTOR = "remy_eleven"
REMY_ELEVEN = dict(motor="elevenlabs", voice_id="sm2N86ydG2QhV8LIVa9b", modelo="eleven_v4_turbo", idioma="es", tomas=1,
                   stability=0.5, por_cuenta={2: "Syrb04Gbt8V9UQZNUAmw", 3: "sm2N86ydG2QhV8LIVa9b"})


def limpio(f):
    """texto sin [etiquetas] (para Whisper y la pantalla)."""
    import re
    return re.sub(r"\[[^\]]+\]\s*", "", f).strip()


def main():
    solo = set(int(x) for x in sys.argv[1:])
    vz = os.path.join(AQUI, "voz"); os.makedirs(vz, exist_ok=True)
    for i in solo:
        for ext in (".wav",):
            p = os.path.join(vz, f"f{i:02d}{ext}")
            if os.path.exists(p): os.remove(p)
    config = types.ModuleType("config")
    guion = types.ModuleType("guion"); guion.VOZ_POR_FRASE = {}
    sys.modules["config"] = config; sys.modules["guion"] = guion
    tmp = os.path.join(vz, "_tomas"); os.makedirs(tmp, exist_ok=True)
    pend = [("f", f"{i:02d}", f) for i, f in enumerate(FRASES) if not os.path.exists(os.path.join(vz, f"f{i:02d}.wav"))]
    if pend and MOTOR == "applio":
        config.VOZ = dict(motor="applio", tts_voice="fr-FR-RemyMultilingualNeural", rvc="RemyOriginal", pitch=0, rate=0, idioma="es")
        config.FRASES_TTS = {f"f_{i:02d}": limpio(tts_texto(f)) for i, f in enumerate(FRASES)}
        import tts_applio
        tts_applio.generar([(e, i, limpio(f)) for e, i, f in pend], [1], None, tmp)
    elif pend:
        config.VOZ = REMY_ELEVEN
        config.FRASES_TTS = {f"f_{i:02d}": f for i, f in enumerate(FRASES)}
        os.chdir(AQUI)                      # tts_eleven escribe su registro en voz/eleven_log.json
        import tts_eleven
        tts_eleven.generar([(e, i, limpio(f)) for e, i, f in pend], [1], None, tmp)
    for _, idx, _ in pend:
        os.replace(os.path.join(tmp, f"f_{idx}_s1.wav"), os.path.join(vz, f"f{idx}.wav"))
    # palabras con tiempos (Whisper large-v3 en la GPU)
    from faster_whisper import WhisperModel
    import librosa
    m = WhisperModel("large-v3", device="cuda", compute_type="int8_float16")
    info = []
    for i, f in enumerate(FRASES):
        ruta = os.path.join(vz, f"f{i:02d}.wav")
        segs, _ = m.transcribe(ruta, language="es", word_timestamps=True, beam_size=5,
                               initial_prompt="Villa del Lago, Crestagrana, Elwynn, Roca Negra, gnolls, Pielsombra, Morganth, Bolvar, Ventormenta.")
        pal = [[w.word.strip(), round(w.start, 2), round(w.end, 2)] for s in segs for w in s.words]
        info.append(dict(i=i, texto=limpio(f), dur=round(librosa.get_duration(path=ruta), 3), palabras=pal))
        print(i, info[-1]["dur"], " ".join(p[0] for p in pal), flush=True)
    json.dump(info, open(os.path.join(vz, "frases.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("total", round(sum(d["dur"] for d in info), 1))


if __name__ == "__main__":
    main()
