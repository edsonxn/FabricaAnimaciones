"""Regla de oro 10 (19-nov): lo que la voz manda oír SE OYE en la mezcla FINAL. Saca del MASTER cada tramo citado, mide el nivel
contra la música, pasa Whisper (que no haya narrador ajeno encima) y une todo en previews/citas_audio.mp3 para escucharlo. 30-nov-2026"""
import os
import subprocess
import sys

import numpy as np
import soundfile as sf

AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(AQUI)
MASTER = "salida/tes_haces_mal_MASTER.mp4"
# (nombre, t0, t1 de lo que se escucha en el MASTER, tramo donde debe dominar el sonido y no la voz)
CITAS = [("grito del dragón al tomar aire (SFX)", 1036.0, 1043.0, (1039.0, 1043.0)),
         ("dragón en el suelo tras «Eso es Skyrim»", 1058.4, 1066.0, (1063.7, 1065.4)),
         ("ruido del arma al atacar (clip 102)", 870.0, 878.0, (873.0, 877.0))]


def db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)


def main():
    if not os.path.exists(MASTER):
        sys.exit("falta el MASTER")
    os.makedirs("previews/_citas", exist_ok=True)
    from faster_whisper import WhisperModel
    m = WhisperModel("small", device="cpu", compute_type="int8")
    partes, malas = [], 0
    mus, sr_m = sf.read("audio/musica.wav", always_2d=True)
    for i, (nom, a, b, (ca, cb)) in enumerate(CITAS):
        w = f"previews/_citas/c{i}.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-i", MASTER, "-t", str(b - a), "-vn", "-ac", "1", "-ar", "16000", w],
                       check=True)
        x, sr = sf.read(w)
        cuerpo = x[int((ca - a) * sr):int((cb - a) * sr)]
        musica = mus[int(ca * sr_m):int(cb * sr_m)]
        segs, _ = m.transcribe(w, vad_filter=True, language="es")
        habla = [(round(s.start + a, 1), round(s.end + a, 1), s.text.strip()) for s in segs]
        en_cita = [h for h in habla if h[1] > ca + .2 and h[0] < cb - .2]
        nivel = db(cuerpo)
        ok = nivel > -32 and (not en_cita or "grito" in nom or "arma" in nom)
        malas += not ok
        print(f"{'OK ' if ok else '✗  '}{nom}: {nivel:.1f} dB en {ca}-{cb} s (música sola {db(musica):.1f} dB) · voz encima: {en_cita or 'ninguna'}")
        partes.append(w)
        partes.append("silencio")
    lista = "previews/_citas/lista.txt"
    sil = "previews/_citas/sil.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=16000:cl=mono", "-t", "1", sil], check=True)
    with open(lista, "w") as f:
        for p in partes:
            f.write(f"file '{os.path.basename(sil if p == 'silencio' else p)}'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista, "-b:a", "128k", "previews/citas_audio.mp3"],
                   check=True)
    print("previews/citas_audio.mp3 listo ·", "TODO SE OYE" if malas == 0 else f"{malas} cita(s) sin oírse")


if __name__ == "__main__":
    main()
