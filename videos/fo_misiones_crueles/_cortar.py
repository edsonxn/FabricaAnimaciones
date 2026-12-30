"""Corta de bodega/ el clip de cada beat → medios/scene-NNN.mp4 (1920x1080, 30 fps, sin audio) y llena fuentes.json.
  python _cortar.py            los que falten o hayan cambiado
  python _cortar.py 12 13      solo esos
  python _cortar.py hoja       previews/clips_N.jpg: 4 cuadros por beat con su frase, para mirarlos uno por uno
CORTES[beat] = (archivo de bodega sin .mp4, segundo)  o  [(archivo, segundo, duración), …] para varios tramos."""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
CORTES = {}
if os.path.exists("cortes.json"):
    CORTES = {int(k): v for k, v in json.load(open("cortes.json", encoding="utf-8")).items()}
# id (o id@ini-fin) → (tamaño, y, x[, alto]) del recorte que deja fuera subtítulos, nombre y HUD. TRAMO[(id, desde, hasta)] gana a ZOOM.
F = (.62, .02, .17)       # diálogo de New Vegas y Fallout 3: fuera subtítulos (abajo), nombre (derecha) y HUD
E = (1, 0, 0)             # cuadro entero (paisaje o acción; el HUD del juego vale)
ZOOM = {"bfSvn3rODMM": (.7, 0, .08), "a_BHl_W69rQ": (.72, .02, .1), "_tDdlpBTbmo": F, "DwMXJGm_5xY@446-500": (.72, .06, .12), "avEeK46nIEM@1265-1660": (.72, .02, .26), "ESOE-pEPBUc": (.6, .1, .15), "z8z0GL3nmqI": (.72, .02, .24), "xot6j-NakUM@2198-2345": (.5, .24, .22), "8vI_jVn2Cyc@1950-1990": (.84, .02, .08), "8vI_jVn2Cyc@816-850": (.72, .02, .28), "8vI_jVn2Cyc@100-136": (.76, .02, .2), "dO_gtvPeRt4": (.72, .02, .14), "3Tf0Ld62844@328-337": (.84, .02, .08), "3Tf0Ld62844@340-362": (.84, .02, .08), "3Tf0Ld62844@835-852": (.84, .02, .08), "3Tf0Ld62844@536-546": F, "3Tf0Ld62844@672-704": F, "3Tf0Ld62844@593-607": F, "3Tf0Ld62844@420-440": F, "3Tf0Ld62844@88-106": F, "yQz0C4XX7dc": F, "sW2ce8ORFGI@880-1180": F, "sW2ce8ORFGI@460-560": F, "8-WMFFExLuU": (.72, .06, .14), "TAdvhH21Uvk": (.84, .02, .08), "d9TiGzQERwI": (.84, .02, .08), "JdXzzYSsmQ8": F, "zmaz0EWhpJc": F, "3T8rNNs5Tn0": F, "EyIvylR3Nic": F, "EDJi_-mXuNU": (.72, .1, .14), "K-TjO2bFBf4": (.7, .02, .25), "HtL4fpKOQD4": (.72, .02, .2), "k8LSiUSh8OQ": (.7, .04, .28), "SpcRZqyj1q0": (.7, 0, .28), "ZdNKtDKqr3g@1400-1424": (.56, 0, .38), "trPm3z0IF48": (.6, .02, .2), "NEBOLr22b6Q": (.72, .14, .14), "JFEJJjnLrS4": (.72, .14, .14), "DDc-b8lJ0yA": (.42, 0, .3), "aPhY1_i4yJA@840-905": (.86, 0, .07), "aPhY1_i4yJA@85-270": F, "iu1MeTSQcco@440-780": F, "KqGrSO4fVXw@45-300": (.6, .02, .18), "KqGrSO4fVXw@485-535": (.6, .02, .18), "XAo7WNSobEo@940-1045": (.5, .12, .25), "a_7UuP_am2I@525-601": F, "RVaBme-HL5I": F, "hRjGZZ35Ht8@205-520": F, "-418-k19pEs": F, "qxuvaAjXstE": F, "cJdMU2pB-yE": F, "vNZFR68Fqjc@25-260": F, "i0TVd1-Z8f4": F, "OracYMmSbMA@835-1200": F, "fbyr7SQrhUs": F, "XvmyoU-KhCc": F, "JdSXXBjkWw0@14-82": F, "JdSXXBjkWw0@355-480": F, "bu_eGWtls1I": (.62, .06, .16), "AU5VC3ASVTk": F, "9XS8UvhSm3M": F,
        "Ww57Y7i_kDw@330-560": F, "Ww57Y7i_kDw@1765-1890": F, "siLTU9WGHaQ": (.57, .03, .2), "S9mR0rXQYHY": (.57, .02, .2), "V2Jz7maT5n8": (.74, .13, .13), "0rp5DNroxCE": F,
        "OsfjbTeoI3E": F, "AjOLkS1uLAs": F, "KUU_RJEfpUI@415-812": F, "zXmCQ4GQ3AU": F,
        "s2iATBrIXrA": (.57, .02, .2), "pmNw6SKrKGs": (.6, .02, .2), "9Jo36FgCLzw": (.56, .07, .2)}
TRAMO = {("JdSXXBjkWw0@14-82", 16, 17): (.53, .19, .12), ("i0TVd1-Z8f4", 1131, 1134): (.64, .02, .18), ("XvmyoU-KhCc", 481, 492): (.62, .02, .12), ("ESOE-pEPBUc", 16.1, 20.4): (.36, .42, .3), ("_tDdlpBTbmo", 222, 243): (.72, .14, .14), ("xot6j-NakUM@2198-2345", 70, 83): (.32, .36, .35), ("xot6j-NakUM@2198-2345", 112, 126): (.3, .47, .36), ("dO_gtvPeRt4", 803, 810): (.72, .02, .02), ("8vI_jVn2Cyc@1950-1990", 26, 40): (.72, .02, .06), ("avEeK46nIEM@1265-1660", 100, 135): (.72, .02, .02), ("avEeK46nIEM@1265-1660", 298, 304): (.72, .02, .02), ("OsfjbTeoI3E", 73, 80): (.55, .26, .27), ("EDJi_-mXuNU", 30, 34): (.84, .06, .08), ("ESOE-pEPBUc", 26, 44): (.55, 0, .12), ("z8z0GL3nmqI", 0, 3): (.58, .02, .13), ("dO_gtvPeRt4", 1160, 1183): (.72, .02, .26), ("dO_gtvPeRt4", 1070, 1145): (.72, .02, .26), ("dO_gtvPeRt4", 890, 912): (.7, .02, .28), ("dO_gtvPeRt4", 810, 867): (.72, .02, .02), ("sW2ce8ORFGI@460-560", 47, 99): (.84, .02, .08), ("d9TiGzQERwI", 826, 832): (.6, 0, .2), ("EDJi_-mXuNU", 63, 68.5): (.66, .28, .14), ("d9TiGzQERwI", 472, 484): (.62, .14, .37), ("d9TiGzQERwI", 856, 965): F, ("d9TiGzQERwI", 655, 780): F, ("K-TjO2bFBf4", 724, 734.5): (.7, .02, .1), ("K-TjO2bFBf4", 755, 790): (.7, .02, .06), ("9XGensO3O8M", 0, 12): (.84, 0, .08), ("SpcRZqyj1q0", 24.5, 50): (.72, 0, .06), ("SpcRZqyj1q0", 360, 400): (.7, 0, .15), ("SpcRZqyj1q0", 150, 175): (.7, 0, .05), ("SpcRZqyj1q0", 16, 24): (.7, .02, .15), ("SpcRZqyj1q0", 0, 16): (.68, .0, .16), ("k8LSiUSh8OQ", 34, 41): (.74, 0, .1), ("trPm3z0IF48", 478, 565): (.42, 0, .3), ("trPm3z0IF48", 365, 410): (.42, 0, .3), ("DDc-b8lJ0yA", 82, 94): (.8, 0, .1), ("DDc-b8lJ0yA", 99, 125): (.62, .19, .19), ("iu1MeTSQcco@440-780", 88, 92.5): (.8, .15, .1), ("aPhY1_i4yJA@840-905", 31, 46): (.55, .24, .22), ("KqGrSO4fVXw@45-300", 0, 14): (.86, 0, .07), ("iu1MeTSQcco@440-780", 70, 130): (.86, 0, .07), ("aPhY1_i4yJA@85-270", 119, 127): (.5, .32, .27), ("aPhY1_i4yJA@85-270", 86, 135): (.86, 0, .07), ("aPhY1_i4yJA@85-270", 70, 76): E, ("XAo7WNSobEo@940-1045", 61.5, 80): (.66, 0, .17), ("XvmyoU-KhCc", 479, 483.9): (.66, .15, .05), ("lOpbwztgdak@1870-2060", 176, 182): (.8, .12, .15), ("qxuvaAjXstE", 530, 548): (.84, .02, .08), ("qxuvaAjXstE", 484, 492): (.84, .02, .08), ("qxuvaAjXstE", 213, 245): (.84, .02, .08), ("qxuvaAjXstE", 186, 197): (.84, .02, .08), ("i0TVd1-Z8f4", 1131, 1136): E, ("i0TVd1-Z8f4", 1117.4, 1121.3): (.7, .16, .1), ("i0TVd1-Z8f4", 1092, 1099.5): E, ("i0TVd1-Z8f4", 350, 1000): E, ("OracYMmSbMA@835-1200", 94, 300): (.56, .02, .32), ("OracYMmSbMA@835-1200", 320, 340): (.56, .02, .38), ("9Jo36FgCLzw", 344, 378): (.56, .07, .3), ("AU5VC3ASVTk", 250, 330): (.84, .02, .08), ("fbyr7SQrhUs", 145, 157): (.8, .06, .1), ("OsfjbTeoI3E", 40, 60): (.64, .12, .34), ("lOpbwztgdak@36-200", 0, 28): F, ("lOpbwztgdak@1870-2060", 160, 168): (.8, .06, .02),
         ("KUU_RJEfpUI@415-812", 230, 300): (.58, .02, .13), ("s2iATBrIXrA", 60, 76): (.5, .4, .26), ("s2iATBrIXrA", 158, 168): (.84, .02, .08), ("fbyr7SQrhUs", 157, 161): (.8, .06, .1), ("fbyr7SQrhUs", 508, 512): E, ("9XS8UvhSm3M", 28, 36): (.84, .02, .08),
         ("siLTU9WGHaQ", 60, 80): (.84, .02, .08)}
GAMA = {"_tDdlpBTbmo": 1.5, "ESOE-pEPBUc": 1.3, "8vI_jVn2Cyc@816-850": 1.4, "DwMXJGm_5xY@446-500": 1.3, "avEeK46nIEM@1265-1660": 1.25, "yQz0C4XX7dc": 1.9, "sW2ce8ORFGI@880-1180": 1.25, "JdXzzYSsmQ8": 1.0, "zmaz0EWhpJc": 1.2, "8-WMFFExLuU": 1.6, "EyIvylR3Nic": 1.5, "TAdvhH21Uvk": 1.7, "d9TiGzQERwI": 1.6, "EDJi_-mXuNU": 1.2, "HtL4fpKOQD4": 1.5, "k8LSiUSh8OQ": 1.3, "SpcRZqyj1q0": 1.3, "iu1MeTSQcco@440-780": 1.45, "vNZFR68Fqjc@25-260": 1.35, "XAo7WNSobEo@940-1045": 1.4, "daW4y-Lb4jI": 1.4, "zRJP8JxpQfk": 1.25, "-418-k19pEs": 1.2, "09rc-uljBa8": 1.3, "qxuvaAjXstE": 1.15, "bu_eGWtls1I": 1.4, "s2iATBrIXrA": 1.5, "9Jo36FgCLzw": 1.3, "pmNw6SKrKGs": 1.25, "zXmCQ4GQ3AU": 1.35, "JdSXXBjkWw0@14-82": 1.3, "Ww57Y7i_kDw@330-560": 1.35, "9XS8UvhSm3M": 1.15, "V2Jz7maT5n8": 1.4, "Ww57Y7i_kDw@1765-1890": 1.4}    # id → gamma (tramos oscuros)


def FIL(a, t=0):
    z = ""; c = next((v for (m, x, y), v in TRAMO.items() if m == a and x <= t < y), ZOOM.get(a))
    if c:
        k, y, x, kh = (*c, c[0])[:4]; z = f"crop=iw*{k}:ih*{kh}:iw*{x}:ih*{y},"
    z += "scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080"
    g = next((v for (m, x, y), v in GAMA_T.items() if m == a and x <= t < y), GAMA.get(a))
    if g: g = (g if isinstance(g, tuple) else (g, 1.05, 1)) + (0,); z += f",eq=gamma={g[0]}:contrast={g[1]}:saturation={g[2]}:brightness={g[3]}"
    return z


GAMA_T = {("KUU_RJEfpUI@415-812", 126, 131): 1.5, ("JFEJJjnLrS4", 60, 66): 1.6, ("9Jo36FgCLzw", 344, 378): 2.1, ("sW2ce8ORFGI@460-560", 59, 99): 1.4, ("DDc-b8lJ0yA", 82, 94): 1.4, ("trPm3z0IF48", 600, 660): 1.5, ("qxuvaAjXstE", 945, 970): (1.3, 2.2, 1.0, .58), ("qxuvaAjXstE", 549, 700): (1.3, 2.2, 1.0, .58), ("qxuvaAjXstE", 30, 150): (1.3, 2.2, 1.0, .58), ("i0TVd1-Z8f4", 0, 350): 1.2, ("AU5VC3ASVTk", 0, 200): 1.6, ("fbyr7SQrhUs", 145, 160): 1.3, ("fbyr7SQrhUs", 370, 400): 1.25}  # (id, desde, hasta) → gamma
BEATS = json.load(open("beats.json", encoding="utf-8")) if os.path.exists("beats.json") else []; NB = {int(b["id"][-3:]): b for b in BEATS}
META = json.load(open("bodega/_meta.json", encoding="utf-8"))
os.makedirs("medios", exist_ok=True)
FU = json.load(open("fuentes.json", encoding="utf-8")) if os.path.exists("fuentes.json") else {}


def _ini(n):   # segundo del video original en que empieza el tramo id@ini-fin
    if "@" not in n: return 0.0
    s = 0.0
    for p in n.split("@")[1].split("-")[0].split(":"): s = s * 60 + float(p)
    return s


def corta(k):
    b = NB[k]; dur = b["t1"] - b["t0"] + 0.4; c = CORTES[k]
    tr = [(c[0], c[1], dur)] if isinstance(c[0], str) else [(a, s, (d if i < len(c) - 1 else dur - sum(x[2] for x in c[:-1]))) for i, (a, s, d) in enumerate(c)]
    dst = f"medios/scene-{k:03d}.mp4"; firma = json.dumps([list(t[:2]) + [round(t[2], 2), FIL(t[0], t[1])] for t in tr])
    if os.path.exists(dst) and FU.get(b["id"], {}).get("_corte") == firma and not sys.argv[1:]: return
    ent, fil = [], []
    for i, (a, s, d) in enumerate(tr):
        ent += ["-ss", f"{s:.2f}", "-t", f"{d:.2f}", "-i", f"bodega/{a}.mp4"]
        fil.append(f"[{i}:v]{FIL(a, s)},fps=30,setsar=1[v{i}]")
    fil.append("".join(f"[v{i}]" for i in range(len(tr))) + f"concat=n={len(tr)}:v=1:a=0[v]")
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-threads", "4", *ent, "-filter_complex", ";".join(fil), "-map", "[v]", "-an",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", dst], capture_output=True, text=True)
    if r.returncode: print("MAL", k, r.stderr[-200:]); return
    a, s, _ = tr[0]; m = META.get(a, {})
    FU[b["id"]] = {"video": a.split("@")[0], "desde": round(_ini(a) + s, 1), "titulo": m.get("titulo", ""), "canal": m.get("canal", ""), "q": "a mano (bodega)", "_corte": firma}


def hoja():
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 15); ks = [k for k in sorted(NB) if os.path.exists(f"medios/scene-{k:03d}.mp4")]
    for n in range(0, len(ks), 12):
        H = Image.new("RGB", (1320, 12 * 206)); d = ImageDraw.Draw(H)
        for r, k in enumerate(ks[n:n + 12]):
            b = NB[k]; L = b["t1"] - b["t0"]
            d.text((4, r * 206 + 2), f"{k} · {b['t0']:.0f}-{b['t1']:.0f}s · {b['texto'][:150]}", font=f, fill="yellow")
            for c in range(4):
                p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{L * (c + .5) / 4:.2f}", "-i", f"medios/scene-{k:03d}.mp4", "-threads", "4", "-frames:v", "1", "-vf", "scale=328:184", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
                if len(p) == 328 * 184 * 3: H.paste(Image.frombytes("RGB", (328, 184), p), (c * 330, r * 206 + 20))
        H.save(f"previews/clips_{n // 12 + 1}.jpg", quality=86); print("hoja", n // 12 + 1)


if __name__ != "__main__": pass
elif sys.argv[1:2] == ["hoja"]: hoja()
else:
    ks = [int(a) for a in sys.argv[1:]] or sorted(CORTES)
    from _uno import uno
    with uno(), ThreadPoolExecutor(1) as ex: list(ex.map(corta, ks))
    json.dump(FU, open("fuentes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("cortados", len(ks), "· sin corte:", [k for k in NB if k not in CORTES])
