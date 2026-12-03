# -*- coding: utf-8 -*-
"""Voz de la PRUEBA del Kit Atlas 3D en Crónicas de Tamriel (2-dic-2026): el Profeta de ElevenLabs (la voz del canal,
`HNSF1CTQmub252yhXROX`, eleven_v4_turbo, configuración de videos/tes_haces_mal/guion.py). Una toma por frase → voz/fNN.wav +
voz/frases.json (duración y palabras con tiempos de Whisper, para amarrar cada efecto a su palabra).
Datos: UESP (fuente/*.wiki): Throat of the World, High Hrothgar (7.000 escalones ≈ 700-800 reales; 7.000 pasos desde Alto
Hrothgar = plaza de Carrera Blanca; 10 tablillas grabadas; troll de escarcha en el camino), Greybeards (la tierra retumba
cuando dicen «Dovahkiin»), Lore:Throat of the World (el cielo respiró por la montaña y nacieron los hombres; Felldir y el
Pergamino Antiguo; herida del tiempo), Skyrim:Throat of the World (cumbre a 766,5 m en el Creation Kit; 732 escalones
visibles; ventisca que solo se pasa con Cielo Despejado; desde la cumbre se ven Soledad, Carrera Blanca y Ventalia).
La voz no cita fuentes (R22).

  python videos/_atlas_tamriel/voz.py [n ...]     regenera las frases n (o las que falten) y vuelve a medir las palabras
"""
import json
import os
import re
import sys
import types

RAIZ = r"C:\FabricaAnimaciones"
sys.path.insert(0, os.path.join(RAIZ, "nucleo"))
AQUI = os.path.dirname(os.path.abspath(__file__))

FRASES = [
    "En el corazón de Skyrim se alza una montaña tan sagrada que, según los nórdicos, por ella respiró el cielo, y así nacieron los hombres: la Garganta del Mundo.",
    "Está al sureste de Carrera Blanca, y es la montaña más alta de Skyrim. Desde su cumbre se alcanzan a ver Soledad, Ventalia y medio reino.",
    "Para subir, los peregrinos salen de Ivarstead y toman los famosos siete mil escalones.",
    "Siete mil. Eso juran en el pueblo. [deadpan] En el juego se ven setecientos treinta y dos.",
    "Y si de verdad caminas siete mil pasos desde Alto Hrothgar, no llegas a ninguna cima: terminas en la plaza de Carrera Blanca.",
    "En el camino hay diez tablillas grabadas con la historia de la Voz. [sarcastic] Y un troll de escarcha que, claramente, no ha leído ninguna.",
    "Arriba, en Alto Hrothgar, viven los Barbas Grises: monjes que casi nunca hablan, porque cuando hablan, tiembla la tierra.",
    "Y más arriba, tras una ventisca que solo se abre con la Voz, vive el maestro de todos ellos: Paarthurnax. [deadpan] Un dragón.",
    "En esa misma cumbre, los antiguos nórdicos vencieron a Alduin y lo mandaron al futuro con un Pergamino Antiguo. Ahí quedó una herida en el tiempo.",
    "Y el secreto mejor guardado de la montaña más alta de Skyrim: en los archivos del juego, su cumbre está a setecientos sesenta y seis metros sobre el mar.",
    "Diez tablillas, setecientos escalones y un dragón que te invita a meditar. [sarcastic] Nada mal para un cerro de setecientos metros.",
]
PAUSA = [0.0, .55, .7, .35, .55, .55, .8, .45, .55, .7, .6]     # silencio ANTES de cada frase (s); la primera arranca en 1.6 s
PROFETA = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
               sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
               referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")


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
        config.VOZ = PROFETA
        config.FRASES_TTS = {f"f_{i:02d}": f for i, f in enumerate(FRASES)}
        os.chdir(AQUI)
        import tts_eleven
        tts_eleven.generar([(e, i, limpio(f)) for e, i, f in pend], [1], None, tmp)
        for _, idx, _ in pend:
            os.replace(os.path.join(tmp, f"f_{idx}_s1.wav"), os.path.join(vz, f"f{idx}.wav"))
    from faster_whisper import WhisperModel
    import librosa
    m = WhisperModel("large-v3", device="cuda", compute_type="int8_float16")
    info = []
    for i, f in enumerate(FRASES):
        ruta = os.path.join(vz, f"f{i:02d}.wav")
        segs, _ = m.transcribe(ruta, language="es", word_timestamps=True, beam_size=5,
                               initial_prompt="Skyrim, Garganta del Mundo, Carrera Blanca, Ivarstead, Alto Hrothgar, Barbas Grises, Paarthurnax, Alduin, Soledad, Ventalia.")
        pal = [[w.word.strip(), round(w.start, 2), round(w.end, 2)] for s in segs for w in s.words]
        info.append(dict(i=i, texto=limpio(f), dur=round(librosa.get_duration(path=ruta), 3), palabras=pal))
        print(i, info[-1]["dur"], " ".join(p[0] for p in pal), flush=True)
    t, ini = 1.6, []
    for i, d in enumerate(info):
        t += PAUSA[i]; ini.append(round(t, 2)); t += d["dur"]
    for d, s in zip(info, ini):
        d["inicio"] = s
    json.dump(info, open(os.path.join(vz, "frases.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("total voz", round(sum(d["dur"] for d in info), 1), "· fin", round(t, 1))


if __name__ == "__main__":
    main()
