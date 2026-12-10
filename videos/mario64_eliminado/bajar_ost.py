# -*- coding: utf-8 -*-
"""Baja la BANDA SONORA OFICIAL de Super Mario 64 a audio/ost/<slug>.wav (regla 23-oct: nunca Lyria en Crónicas del gaming).
La de mario64_secretos se borró en la limpieza de publicados. Busca en YouTube «Super Mario 64 OST <pista>», descarta
remixes/covers/«extended 10 hours» y se queda con el primero que pase; corta a 10 min.
    python bajar_ost.py
"""
import os
import subprocess
import sys

PISTAS = {
    "castillo": "Inside the Castle Walls",
    "file": "File Select",
    "tema": "Bob-omb Battlefield",
    "slider": "Slider",
    "merry": "Merry-Go-Round",
    "metal": "Metallic Mario",
    "nieve": "Snow Mountain",
    "docks": "Dire, Dire Docks",
    "koopa": "Koopa's Road",
    "piranha": "Piranha Plant's Lullaby",
    "bowser": "Koopa's Theme",
    "lava": "Lethal Lava Land",
    "tema_titulo": "Super Mario 64 Main Theme title",
    "wing": "Powerful Mario",
    "escaleras": "Endless Stairs",
    "final_bowser": "Ultimate Koopa",
    "cueva": "Hazy Maze Cave",
    "fantasmas": "Haunted House",
    "creditos": "Staff Roll",
    "peach": "Peach's Message",
    "estrella": "Star Select",
}
MALAS = ("remix", "cover", "orchestra", "piano", "hour", "metal version", "rock", "lofi", "lo-fi", "jazz", "8-bit",
         "8 bit", "sm64 but", "reimagined", "arrange", "slowed", "reverb", "mashup", "sped up", "bass boosted", "kazoo", "remaster", "soundfont", "restored")


def main():
    os.makedirs(os.path.join("audio", "ost"), exist_ok=True)
    for slug, nombre in PISTAS.items():
        out = os.path.join("audio", "ost", slug + ".wav")
        if os.path.exists(out):
            continue
        q = f"ytsearch8:Super Mario 64 OST {nombre}"
        r = subprocess.run(["yt-dlp", q, "--flat-playlist", "--print", "%(id)s|%(duration)s|%(channel)s|%(title)s"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        elegido = None
        for linea in r.stdout.splitlines():
            vid, dur, canal, titulo = (linea.split("|", 3) + ["", "", ""])[:4]
            t = titulo.lower()
            if any(m in t for m in MALAS) or "64" not in t:
                continue
            try:
                if float(dur) > 1500 or float(dur) < 30:
                    continue
            except ValueError:
                continue
            elegido = (vid, canal, titulo)
            break
        if not elegido:
            print(f"✗ {slug}: sin candidato limpio")
            continue
        vid, canal, titulo = elegido
        tmp = os.path.join("audio", "ost", slug + ".tmp.%(ext)s")
        subprocess.run(["yt-dlp", "-q", "-f", "ba", "-o", tmp, f"https://www.youtube.com/watch?v={vid}"])
        bajado = [f for f in os.listdir(os.path.join("audio", "ost")) if f.startswith(slug + ".tmp.")]
        if not bajado:
            print(f"✗ {slug}: falló la descarga {vid}")
            continue
        src = os.path.join("audio", "ost", bajado[0])
        subprocess.run(["C:/ffmpeg/bin/ffmpeg", "-v", "error", "-y", "-i", src, "-t", "600", "-ac", "2", "-ar", "48000", out])
        os.remove(src)
        print(f"✓ {slug}: {vid} · {canal} · {titulo}")


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    main()
