# Sonidos de las tomas Atlas de fls_fricks (Gavilán, 26-dic-2026): python sonidos.py sfx (genera los que falten) | python sonidos.py (escribe render/T*_sfx.json)
# Los tiempos cuelgan de las marcas de tomas/_marcas.json (las palabras de la voz): al recorrer `tomas.py` con timeline.json, volver a correr esto.
# «palmada» es nuestra (sintetizada; la de Eleven salió muda). No repite los de efectos.py de Tlacuache (cofre, caballo, madera, votos, monedas, papel, pluma, mamut, golpe, sello, clic, cuerno, romper).
import json, os, sys
A = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/"); sys.path.insert(0, A + "/../../../nucleo"); B = "C:/FabricaPesados/sfx_biblioteca/"; P = os.path.abspath(A + "/../../_atlas_albion/audio").replace("\\", "/") + "/"; N = A + "/audio/"
NUEVOS = {
 "armas_vuelan": ("Dozens of metal swords and armor pieces lifting off wooden racks and rushing away through the air, light metallic clatter, medieval vault", 3.0),
 "llave": ("Large old iron key turning in a heavy lock, one solid clunk, close, dry", 1.2), "porton": ("Heavy wooden castle gate slamming shut with an iron bar dropping, big stone echo", 1.8),
 "reja_sube": ("Iron portcullis rising on rattling chains, medieval castle", 2.6), "golpes_porton": ("Several raiders pounding fists and sword hilts on a thick wooden gate, no voices", 2.6),
 "candado": ("One iron padlock popping open and dropping on a stone floor, short, dry", .9), "palmada": ("One sharp loud hand clap from a group, dry, close to the microphone", 1.0),
 "tela": ("Two large cloth banners dropping and unrolling with a heavy fabric snap", 1.2), "tropel": ("A dozen people in light armor running off across a dirt yard, footsteps fading into the distance, no voices", 2.8),
 "ejercito": ("Huge army of five hundred cheering together in an open field, wide and distant, no words", 3.5), "ola_armadura": ("Hundreds of suits of armor buckling on one after another in a fast wave, metallic ripple moving away", 3.0),
 "hebilla": ("One armor piece strapped on, leather creak and a metal buckle click, close, short", .7), "carreta": ("Loaded wooden cart rolling slowly over cobblestones, creaking wheels", 5.0),
 "noche": ("Night crickets chirping steadily with a burning torch crackling nearby, clear and present", 8.0), "batalla": ("Medieval skirmish in open grassland, axes and swords striking, boots, no words", 3.0),
 "bestia_cae": ("Gigantic beast collapsing onto dry ground, earth-shaking thud, dust and debris settling", 2.4), "plata_viento": ("Thousands of tiny silver coins blown away by a gust of wind, shimmering metallic rain fading out", 2.6),
 "raya": ("Knife scratching one short tally mark on a wooden wall, close, dry", .5), "silla": ("Wooden chair kicked hard and tumbling across a stone floor", 1.1),
 "mata": ("Lonely dry wind with a tumbleweed bouncing across an empty yard", 3.2), "armas_caen": ("A dozen steel weapons falling onto a stone floor at the same moment, loud clatter then silence", 1.8),
 "munecos": ("Wooden training dummies struck by swords three times, dull wood thuds", 1.8), "moneda": ("One silver coin pressed into a palm, single soft clink, close", .5)}
def sfx():
    import requests, tts_eleven as T
    from concurrent.futures import ThreadPoolExecutor
    k = dict(T.cuentas())[4]; os.makedirs(N, exist_ok=True)
    def uno(n):
        p = N + n + ".mp3"
        if os.path.exists(p): return n, "ya"
        r = requests.post(f"{T.URL}/sound-generation?output_format=mp3_44100_128", headers={"xi-api-key": k}, timeout=180, json=dict(text=NUEVOS[n][0], duration_seconds=NUEVOS[n][1], prompt_influence=.5))
        if r.status_code == 200: open(p, "wb").write(r.content)
        return n, r.status_code, r.headers.get("character-cost")
    with ThreadPoolExecutor(3) as e: print(*e.map(uno, NUEVOS), sep="\n")
def nivela():                                              # Eleven los entrega a volúmenes muy distintos: el tramo más fuerte de 0,3 s queda en -17 dB (pico máx. -1)
    import subprocess, numpy as np
    for x in NUEVOS:
        f = N + x + ".mp3"; y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "24000", "-f", "f32le", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout, np.float32); w = 7200
        e = 20 * np.log10(max(np.sqrt((y[i:i + w] ** 2).mean()) for i in range(0, max(1, len(y) - w), 1200)) + 1e-7); g = min(-17 - e, -1 - 20 * np.log10(abs(y).max() + 1e-7))
        print(f"{x:14s} fuerte {e:6.1f} dB  ajuste {g:+.1f}", "<- casi mudo" if g > 22 else "")
        if abs(g) > .6: subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-af", f"volume={g:.2f}dB", "-b:a", "160k", f + ".tmp.mp3"], check=True, stdin=subprocess.DEVNULL); os.replace(f + ".tmp.mp3", f)
def lista():
    M = json.load(open(A + "/tomas/_marcas.json", encoding="utf8")); L = json.load(open(A + "/tomas/_lista.json", encoding="utf8")); n = lambda x: N + x + ".mp3"; b = lambda x: B + x + ".mp3"; p = lambda x: P + x + ".mp3"
    m = {k: dict(v, d=L[k][1] - L[k][0]) for k, v in M.items()}; a, w, q, f, c, o, h, g, t, s, r = (m[k] for k in ("T1", "T2a", "T2b", "T3a", "T3b", "T4a", "T4b", "T5a", "T5b", "T6", "R"))
    cand = lambda i: f["aplauso"] + .1 + (f["fin"] - 1.35 - f["aplauso"]) * i / 4   # mismo instante en que se abre cada candado en fls_t3.js
    S = dict(
     T1=[(n("armas_vuelan"), a["plata"] - .4, .4), (p("monedas_hoyo"), a["espada"] + .3, .32), (n("armas_vuelan"), a["rompe"], .22), (p("vitoreo"), a["voto"], .34), (b("wow_tres_noches__papel"), a["nota"] - .5, .4), (b("tes_cosas_nunca__cofre_vacio"), a["vacio"] + .6, .35), (n("moneda"), a["probo"] - .9, .4), (n("tropel"), a["todos"] - .3, .2)],
     T2a=[(p("emboscada"), w["mata"] - .1, .5), (n("hebilla"), w["ropa"], .4), (p("arrebata"), w["carga"], .36), (b("wow_tres_noches__espada"), w["espada"], .34), (n("hebilla"), w["armor"], .42)],
     T2b=[(p("tierra"), q["bases"] - .2, .32), (p("estacas"), q["medio"] + .5, .34), (p("techo"), q["banco"] - .1, .36), (n("porton"), q["muros"] - .1, .42), (n("golpes_porton"), q["muros"] + 1.1, .34), (n("llave"), q["abre"], .5)],
     T3a=[(p("emboscada"), f["matan"] - .1, .26), (n("tela"), f["clap"] - .3, .42), (b("duo_promo_60__cartas"), f["convence"], .4), (b("duo_promo_60__cartas"), f["convence"] + .5, .36), (n("palmada"), f["dentro"], .3)] + [(n("palmada"), cand(i) - .42, .34) for i in range(5)] + [(n("candado"), cand(i), .34) for i in range(5)] + [(n("reja_sube"), f["fin"] - .95, .3)],
     T3b=[(n("munecos"), c["eventos"] + .95, .36), (p("vitoreo"), c["gano"], .36)] + [(n("moneda"), c["sosp"] + .5 + i * .75, .42) for i in range(4)],   # v2: un solo golpe al muñeco; las monedas caen de sosp+.5 a sosp+3.5
     T4a=[(n("noche"), 0, .22), (n("noche"), 7.4, .2), (n("carreta"), o["oficial"] - .9, .34)],
     T4b=[(n("hebilla"), x, .42) for x in (h["botas"], h["casco"] + .1, h["casco"] + .38)] + [(b("wow_tres_noches__espada"), h["espada"], .32), (n("ola_armadura"), h["viste"], .42), (n("ejercito"), h["celebra"] - .1, .34)],
     T5a=[(n("batalla"), .1, .3), (n("bestia_cae"), g["cae"] + 1.0, .5), (n("plata_viento"), g["caro"] - .1, .42)],
     T5b=[(n("raya"), .25 + i * .42, .3) for i in range(4)] + [(b("tes_cosas_nunca__cofre_vacio"), t["momento"] + .6, .34), (n("silla"), t["rencor"] + .6, .46), (p("arrebata"), t["permisos"] + .4, .28), (b("wow_tres_noches__losa"), t["igual"] - .1, .4)],
     T6=[(p("vitoreo"), s["duerme"], .24), (n("armas_vuelan"), s["llena"] - .2, .36), (p("arrebata"), s["toma"] + .4, .3), (n("tropel"), s["usa"] - .85, .36), (n("mata"), s["trae"] + 1.0, .34)],
     R=[(n("armas_caen"), r["confianza"] + .35, .42)])
    os.makedirs(A + "/render", exist_ok=True)
    for k, v in S.items():
        v = sorted([round(max(1 / 30, x[1]), 3), x[0], x[2]] for x in v); falta = [x[1] for x in v if not os.path.exists(x[1])]; tarde = [x for x in v if x[0] > m[k]["d"] - .15]
        json.dump(v, open(f"{A}/render/{k}_sfx.json", "w", encoding="utf8"), indent=1); print(k, len(v), "sonidos", "FALTA " + str(falta) if falta else "", "FUERA " + str(tarde) if tarde else "")
if __name__ == "__main__": (sfx(), nivela()) if "sfx" in sys.argv else lista()
