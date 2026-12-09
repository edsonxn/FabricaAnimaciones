# -*- coding: utf-8 -*-
"""BANDA SONORA OFICIAL de Fallout 4 para fo_commonwealth_despues (9-dic-2026).
Canal oficial «Inon Zur» (YouTube Music): cada pista se baja SOLO si el `album` de sus metadatos es de Fallout 4 (o Far Harbor /
Nuka-World / Automatron); además, si hay, la música de la serie de Prime Video (Ramin Djawadi) con su álbum comprobado.
FUERA las 16 pistas de FO4 ya usadas en el canal (fo_nunca_f4 → refugios, enemigos, Yermo Capital), por id y por nombre.
Todo instrumental (sin canciones de radio con letra).          python _bajar_ost.py   → audio/ost/*.wav + audio/ost/_ids.json
"""
import json
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
AQUI = os.path.dirname(os.path.abspath(__file__))
OST = os.path.join(AQUI, "audio", "ost")
USADAS_ID = {"6YmUufemZSM", "XryN39S0zAA", "77gpBnXND7c", "9VxGiDjBOLM", "0NzzOkfa0kQ", "pbslbSOk_WE", "atnlfmD8rVE", "zrGbbRFbanM",
             "Z9ZcBefzBDU", "3w4nHNhX0UE", "ZpufeaQuPEo", "le3suDzRpjg", "Oe-Az46cBcE", "a7zz7K-q89o", "arwJMohPTd8", "TYPJpsBTNMc"}
USADAS_NOMBRE = ("main theme", "glowing sea", "welcome to far harbor", "lost memories", "the commonwealth", "science & secrecy",
                 "science and secrecy", "honor & steel", "honor and steel", "imagine utopia", "lone wandering", "rebuild & renew",
                 "rebuild and renew", "combat ready", "dominant species", "enough is enough", "rise & prevail", "rise and prevail",
                 "critical chance")
CAND = {}
BUSCAR = ["Inon Zur Fallout 4 Topic", "Inon Zur Fallout 4 soundtrack", "Inon Zur Fallout 4 Diamond City", "Inon Zur Fallout 4 Institute",
          "Inon Zur Fallout 4 Brotherhood", "Inon Zur Fallout 4 Railroad", "Inon Zur Fallout 4 Minutemen", "Inon Zur Far Harbor",
          "Inon Zur Nuka World", "Inon Zur Fallout 4 exploration", "Inon Zur Fallout 4 combat", "Inon Zur Fallout 4 Vault",
          "Ramin Djawadi Fallout Season 2 soundtrack Topic", "Ramin Djawadi Fallout Prime Video soundtrack Topic"]


def meta(vid):
    r = subprocess.run([sys.executable, "-m", "yt_dlp", "-q", "--no-warnings", "--skip-download", "--print",
                        "%(album)s\t%(title)s\t%(channel)s\t%(duration)s\t%(artist)s", "https://youtu.be/" + vid],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    p = (r.stdout.strip().splitlines() or [""])[-1].split("\t")
    return dict(album=p[0] if p and p[0] != "NA" else None, titulo=p[1] if len(p) > 1 else "", canal=p[2] if len(p) > 2 else "",
                duracion=p[3] if len(p) > 3 else "", artista=p[4] if len(p) > 4 else "")


def es_valido(m):
    a = (m["album"] or "").lower()
    t = (m["titulo"] or "").lower()
    if any(n in t for n in USADAS_NOMBRE):
        return False
    return ("fallout 4" in a or "far harbor" in a or "nuka" in a or "automatron" in a
            or ("fallout" in a and "djawadi" in (m["artista"] or "").lower()))


for q in BUSCAR:
    r = subprocess.run([sys.executable, "-m", "yt_dlp", "--flat-playlist", "--print", "%(id)s\t%(title)s\t%(channel)s",
                        "ytsearch12:" + q], capture_output=True, text=True, encoding="utf-8", errors="replace")
    for l in r.stdout.splitlines():
        p = l.split("\t")
        if len(p) == 3 and p[2] in ("Inon Zur", "Ramin Djawadi") and p[0] not in CAND.values() and p[0] not in USADAS_ID:
            slug = ("serie_" if p[2] == "Ramin Djawadi" else "fo4_") + "".join(c if c.isalnum() else "_" for c in p[1].lower()).strip("_")[:34]
            CAND.setdefault(slug, p[0])

os.makedirs(OST, exist_ok=True)
ids, fallos = {}, []
for s, vid in CAND.items():
    if len(ids) >= 22:   # tope: ~22 pistas bastan para ~19 min
        break
    m = meta(vid)
    if not es_valido(m):
        print("·· fuera (álbum)", s, m["album"], m["titulo"])
        continue
    dst = os.path.join(OST, s + ".wav")
    if not os.path.exists(dst):
        subprocess.run([sys.executable, "-m", "yt_dlp", "-q", "--no-warnings", "-x", "--audio-format", "wav",
                        "-o", os.path.join(OST, s + ".%(ext)s"), "https://youtu.be/" + vid])
    ok = os.path.exists(dst)
    print("ok" if ok else "x ", s, "|", m["album"], "|", m["titulo"], m["duracion"])
    if ok:
        ids[s] = dict(id=vid, **m)
    else:
        fallos.append(s)
json.dump(ids, open(os.path.join(OST, "_ids.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"{len(ids)} pistas" + (f" · FALTAN: {fallos}" if fallos else ""))
