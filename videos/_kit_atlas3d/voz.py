# -*- coding: utf-8 -*-
"""Voz de la prueba del kit ATLAS 3D: Johnny (ElevenLabs, eleven_v4_turbo), una toma por frase → voz/fNN.mp3 + voz/frases.json."""
import json, os, sys, types
RAIZ = r"C:\FabricaAnimaciones"
sys.path.insert(0, os.path.join(RAIZ, "nucleo"))
config = types.ModuleType("config")
config.VOZ = dict(motor="elevenlabs", voice_id="HMCmDsbKeaSZp5LMOYKR", modelo="eleven_v4_turbo", idioma="es", stability=0.5)
sys.modules["config"] = config
import tts_eleven as T  # noqa: E402
import librosa  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
FRASES = [
    "[deadpan] Al este del Bosque de Elwynn, entre montañas rojas, hay un pueblo que nunca duerme tranquilo: Villa del Lago.",
    "Su magistrado, Solomon, lo resume en una frase: «Vivimos bajo un asedio constante». [short pause] Y no exagera.",
    "Desde Las Estepas Ardientes, al norte, bajaron los orcos Roca Negra, y se quedaron con el Fuerte de Petravista.",
    "Al frente de los ataques está Gath'Ilzogg.",
    "Luego están los gnolls. [short pause] Y los Pielsombra ni siquiera piensan por sí mismos: el brujo Morganth los tiene dominados desde su torre.",
    "[sighs] Así que Solomon pidió ayuda. Escribió a los Páramos de Poniente... y a Villa Oscura.",
    "Las dos respuestas fueron que no. [amused] Nada une tanto a los vecinos como el problema de otro.",
    "Pero los orcos tampoco son los que mandan aquí. Detrás de los Roca Negra está el Vuelo Negro. [short pause] Dragones.",
    "Cuando se lo contaron al Alto señor Bolvar, su respuesta fue: «¿Dragones? ¡No es posible!» [short pause] [deadpan] Lo era.",
    "Orcos en las montañas, gnolls en los caminos, dragones encima, y ni un solo aliado. [short pause] Por eso Villa del Lago vive bajo asedio.",
]
solo = set(int(x) for x in sys.argv[1:])
os.makedirs(os.path.join(AQUI, "voz"), exist_ok=True)
info = []
for i, f in enumerate(FRASES):
    ruta = os.path.join(AQUI, "voz", f"f{i:02d}.mp3")
    if not os.path.exists(ruta) or i in solo:
        datos, coste = T.tts(T.sin_etiquetas(f), seed=7 + i)
        open(ruta, "wb").write(datos)
        print(i, "créditos", coste, flush=True)
    info.append(dict(i=i, texto=f, dur=round(librosa.get_duration(path=ruta), 3)))
json.dump(info, open(os.path.join(AQUI, "voz", "frases.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("total", sum(d["dur"] for d in info))
