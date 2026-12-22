# -*- coding: utf-8 -*-
"""Arma audio/musica.wav de zelda_pelicula con la BANDA SONORA OFICIAL de Zelda (regla del 23-oct-2026: nunca Lyria en Crónicas
del gaming). Pistas de «Nintendo Music Archive» en audio/ost/ (las de Ocarina copiadas de navi_secretos). Copia de
navi_secretos/armar_musica_ost.py con pistas de VARIOS juegos: PISTAS = slug -> (juego, pista).
§R17: «Esta melodía la reconoces en tres notas. La compuso Koji Kondo en 1986» → fans_musica abre con el tema del mundo de
Zelda 1 (NES) a volumen de primer plano (SUBE) para que se oiga.
    python armar_musica_ost.py bajar   baja las pistas que falten
    python armar_musica_ost.py         arma audio/musica.wav (luego `python fab.py zelda_pelicula mezcla`)
"""
import json
import os
import subprocess
import sys

import numpy as np

SR = 48000
CRUCE = 2.0
LUFS = -23.0
APARTA_DB = -26.0       # la banda sonora baja esto donde suena el juego (beats con ambiente_por en guion.SECUENCIA)
CANAL = "Nintendo Music Archive"

# slug -> (juego como sale en el título del video del canal, pista)
PISTAS = {
    "titulo": ("Ocarina of Time", "Title Theme"), "zelda": ("Ocarina of Time", "Zelda's Theme"),
    "ganon": ("Ocarina of Time", "Ganondorf Battle"), "templo_tiempo": ("Ocarina of Time", "Temple of Time"),
    "campo": ("Ocarina of Time", "Hyrule Field Main Theme"), "final": ("Ocarina of Time", "End Credits"),
    "hada": ("Ocarina of Time", "Great Fairy's Fountain"), "mercado": ("Ocarina of Time", "Market"),
    "kakariko": ("Ocarina of Time", "Kakariko Village"),
    "nes_mundo": ("The Legend of Zelda", "Overworld"),
    # 22-dic, escenas del Direct
    # (el canal de la OST no tiene BotW/TotK: se queda en Ocarina y Zelda 1)
    "ganon_castillo": ("The Legend of Zelda: Ocarina of Time", "Inside Ganon's Castle"),
    "nes_trifuerza": ("The Legend of Zelda", "Triforce"),
    "zora": ("The Legend of Zelda: Ocarina of Time", "Zora's Domain"),
    "tienda": ("The Legend of Zelda: Ocarina of Time", "Shop"),
}
SUBE = {"fans_musica": 6.0}      # dB por encima de LUFS en esa escena (la melodía que la voz manda oír)

# escena del guion -> pistas (slug, desde s). Las escenas del Direct (intro, d1..dN) se añaden el 22-dic.
SECCIONES = [
    ("intro", [("ganon_castillo", 0)]),
    ("d1", [("nes_trifuerza", 0)]),
    ("d2", [("zora", 0)]),
    ("d3", [("tienda", 0)]),
    ("fans_voz", [("titulo", 0)]),
    ("fans_juego", [("templo_tiempo", 0)]),
    ("fans_ganon", [("ganon", 0)]),
    ("fans_musica", [("nes_mundo", 0)]),
    ("quienes", [("zelda", 0)]),
    ("equipo", [("campo", 0)]),
    ("fechas", [("mercado", 0)]),        # 19-dic: Kakariko daba 403
    ("intentos", [("hada", 0)]),
    ("cierre", [("final", 0)]),
]


def bajar():
    os.makedirs(os.path.join("audio", "ost"), exist_ok=True)
    usadas = {p for _, ps in SECCIONES for p, _ in ps}
    for slug, nombre in PISTAS.items():
        if slug not in usadas:
            continue
        out = os.path.join("audio", "ost", slug + ".wav")
        if os.path.exists(out):
            continue
        juego, nombre = nombre
        q = f"ytsearch8:{CANAL} {juego} OST - {nombre}"
        r = subprocess.run(["yt-dlp", q, "--flat-playlist", "--print", "%(id)s|%(channel)s|%(title)s"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        elegido = None
        for linea in r.stdout.splitlines():
            vid, canal, titulo = (linea.split("|", 2) + ["", ""])[:3]
            if canal == CANAL and f"{juego} OST" in titulo and titulo.rsplit(" - ", 1)[-1].strip().lower() == nombre.lower():
                elegido = (vid, titulo)
                break
        if not elegido:
            print(f"  X {slug}: no encontrada «{nombre}»")
            continue
        subprocess.run(["yt-dlp", "-q", "-f", "bestaudio/18/230/best", "-x", "--audio-format", "wav", "-o", os.path.join("audio", "ost", slug + ".%(ext)s"),
                        f"https://youtu.be/{elegido[0]}"], check=False)
        print(f"  {slug:15s} {elegido[0]}  {elegido[1]}")


def cargar(n):
    import soundfile as sf
    from scipy.signal import resample_poly
    x, sr = sf.read(os.path.join("audio", "ost", n + ".wav"), always_2d=True)
    if sr != SR:
        g = np.gcd(sr, SR)
        x = resample_poly(x, SR // g, sr // g, axis=0)
    return x[:, :2] if x.shape[1] >= 2 else np.repeat(x, 2, axis=1)


def rampa(n, sube=True):
    r = np.linspace(0, 1, n) if sube else np.linspace(1, 0, n)
    return np.sin(r * np.pi / 2)[:, None]


def armar():
    import pyloudnorm as pyln
    import soundfile as sf
    tl = json.load(open("timeline.json", encoding="utf-8"))
    total = float(tl["total"])
    t0s = {e["id"]: float(e["t0"]) for e in tl["escenas"]}
    cortes = [(t0s[i], pistas, i) for i, pistas in SECCIONES if i in t0s]
    cortes.sort()
    meter = pyln.Meter(SR)
    out = np.zeros((int(total * SR) + SR, 2))
    nc = int(CRUCE * SR)
    for k, (t0, pistas, esc) in enumerate(cortes):
        t1 = cortes[k + 1][0] if k + 1 < len(cortes) else total
        largo = int((t1 - t0 + CRUCE) * SR)
        seg = np.zeros((0, 2))
        for n, desde in pistas:
            x = cargar(n)[int(desde * SR):]
            if len(seg):
                c = min(nc, len(seg), len(x))
                seg[-c:] = seg[-c:] * rampa(c, False) + x[:c] * rampa(c)
                seg = np.vstack([seg, x[c:]])
            else:
                seg = x
            if len(seg) >= largo:
                break
        while len(seg) < largo:                                  # si aún falta, repite la primera pista
            x = cargar(pistas[0][0])
            c = min(nc, len(seg), len(x))
            seg[-c:] = seg[-c:] * rampa(c, False) + x[:c] * rampa(c)
            seg = np.vstack([seg, x[c:]])
        seg = seg[:largo].copy()
        l = meter.integrated_loudness(seg)
        seg *= 10 ** ((LUFS + SUBE.get(esc, 0) - l) / 20)
        if t0 == 0:
            seg[:SR] *= rampa(SR)
        else:
            seg[:nc] *= rampa(nc)
        seg[-nc:] *= rampa(nc, False)
        i0 = int(max(0.0, t0 - CRUCE / 2) * SR) if t0 > 0 else 0
        out[i0:i0 + len(seg)] += seg[:len(out) - i0]
        print(f"{t0:7.1f}-{t1:7.1f}  {' + '.join(p for p, _ in pistas):30s}  {l:6.1f} LUFS -> {LUFS}")
    out = out[:int(total * SR)]
    # SONIDO ORIGINAL (el usuario, 26-oct-2026): en los beats con ambiente_por la banda sonora se aparta y se oye el juego
    import guion
    vols = guion.SECUENCIA.get("ambiente_por", {})
    gan = np.ones(len(out))
    r = int(.5 * SR)
    for b in json.load(open("beats.json", encoding="utf-8")):
        if vols.get(b["id"], 0) > 0:
            i0, i1 = int(b["t0"] * SR), min(len(out), int(b["t1"] * SR))
            g = 10 ** (APARTA_DB / 20)
            gan[i0:i1] = np.minimum(gan[i0:i1], g)
            gan[max(0, i0 - r):i0] = np.minimum(gan[max(0, i0 - r):i0], np.linspace(1, g, i0 - max(0, i0 - r)))
            gan[i1:i1 + r] = np.minimum(gan[i1:i1 + r], np.linspace(g, 1, len(gan[i1:i1 + r])))
    out *= gan[:, None]
    print(f"banda sonora apartada {APARTA_DB} dB en {sum(1 for v in vols.values() if v > 0)} beats con sonido original")
    out[-4 * SR:] *= rampa(4 * SR, False)
    sf.write(os.path.join("audio", "musica.wav"), out.astype(np.float32), SR, subtype="FLOAT")
    print(f"audio/musica.wav listo ({len(out) / SR:.2f} s)")


if __name__ == "__main__":
    bajar() if sys.argv[1:] == ["bajar"] else armar()
