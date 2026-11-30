# -*- coding: utf-8 -*-
"""Recursos oficiales: fotos de jugadores y logos (API pública de LoL Esports, getTeams), lo ya bajado por otros videos
LoL se copia; arte de campeones (Data Dragon). python videos/lol_chovy_solo/recursos.py"""
import glob, json, os, shutil, sys, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tl_josedeodo"))
from recursos import bajar, KEY  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
V = os.path.join(D, "..")
EQUIPOS = {"geng": "GEN", "hanwha-life-esports": "HLE", "bilibili-gaming": "BLG", "dwg-kia": "DK", "t1": "T1", "kt-rolster": "KT",
           "drx": "DRX", "kwangdong-freecs": "DNS", "invictus-gaming": "IG", "griffin": "GRF", "t1-challengers": "T1A"}
JUG = ["Chovy", "Kiin", "Canyon", "Ruler", "Duro", "Knight", "Viper", "Siwoo", "Sharvel", "Cloud", "Career", "Zeka", "Gumayusi",
       "Zeus", "Faker", "Kanavi", "Delight", "Doran", "Rookie", "TheShy", "Bin", "Xun", "ON", "Wei"]
CAMPEONES = ["Syndra", "Orianna", "Annie", "Akali", "Viktor", "TwistedFate", "Corki", "Azir", "Yone", "Taliyah", "Ahri"]


def main():
    jug = os.path.join(D, "pegatinas", "jugadores")
    eq = os.path.join(D, "iconos", "equipos")
    os.makedirs(jug, exist_ok=True)
    os.makedirs(eq, exist_ok=True)
    u = "https://esports-api.lolesports.com/persisted/gw/getTeams?hl=es-MX&id=" + ",".join(EQUIPOS)
    datos = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"x-api-key": KEY}), timeout=60))
    for t in datos["data"]["teams"]:
        cod = EQUIPOS.get(t["slug"])
        if not cod:
            continue
        bajar(t["image"], os.path.join(eq, cod + os.path.splitext(t["image"])[1].lower()))
        for p in t.get("players", []):
            n = p["summonerName"].strip()
            if n in JUG and p.get("image"):
                bajar(p["image"], os.path.join(jug, n + ".png"))
    for n in JUG:   # lo que la API ya no trae: de otros videos LoL (el más nuevo primero)
        dst = os.path.join(jug, n + ".png")
        if not os.path.exists(dst):
            c = sorted(glob.glob(os.path.join(V, "*", "pegatinas", "jugadores", n + "*.png")), key=os.path.getmtime)
            if c:
                shutil.copy(c[-1], dst)
    print("jugadores:", sorted(os.listdir(jug)))
    print("faltan:", [n for n in JUG if not os.path.exists(os.path.join(jug, n + ".png"))])
    print("equipos:", sorted(os.listdir(eq)))
    ver = json.load(urllib.request.urlopen("https://ddragon.leagueoflegends.com/api/versions.json"))[0]
    for c in CAMPEONES:
        bajar(f"https://ddragon.leagueoflegends.com/cdn/{ver}/img/champion/{c}.png", os.path.join(D, "iconos", c + ".png"))
        bajar(f"https://ddragon.leagueoflegends.com/cdn/img/champion/loading/{c}_0.jpg", os.path.join(D, "splash", c + "_carga.jpg"))
        bajar(f"https://ddragon.leagueoflegends.com/cdn/img/champion/splash/{c}_0.jpg", os.path.join(D, "splash", c + ".jpg"))
    print("Data Dragon", ver)


if __name__ == "__main__":
    main()
