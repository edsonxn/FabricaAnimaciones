# -*- coding: utf-8 -*-
"""Pegatinas de wow_mazmorras_secretos: SOLO imágenes reales del juego. Identidad = id de Wowhead Forever, no el nombre del archivo.
- ICONOS: tooltip es-MX de Wowhead Forever → ícono oficial (zamimg, 56 px) ×4 con Real-ESRGAN por PROCESADOR.
- MODELOS: modelo 3D del PNJ en Wowhead Forever (webthumb classicplus, fondo transparente) ×3. displayId: mapa mundial de Wowhead Forever
  (fuente/world_map.txt, campo «model») o la ficha del raro en ForeverDB (img/creatures/<displayId>), comprobado contra la captura de la wiki.
- CAPTURAS: archivo de la infobox de warcraft.wiki.gg, sin fondo (rembg isnet: birefnet pasa de 8 GB en el carril). · CLIPS: cuadro real a 1080p de bodega/_crudo, recortado y sin fondo.
  python _pegatinas.py [slug …]      → pegatinas/<slug>.png + pegatinas/_creditos.json (los personajes, además, caras/<slug>.png)
  python _pegatinas.py hoja          → previews/pegatinas_check.jpg
Dentro de:  python nucleo/atlas3d/carril_cpu.py --yo wow_mazmorras_secretos "python videos/wow_mazmorras_secretos/_pegatinas.py" """
import io, json, os, sys, urllib.parse, urllib.request
os.environ["CUDA_VISIBLE_DEVICES"] = "-1"   # la tarjeta es de otro video
import numpy as np
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D); sys.path[:0] = [D, os.path.join(D, "..", "..", "nucleo", "atlas3d")]
from _imgs import UA, j, w
for c in ("pegatinas", "caras", "previews", "pegatinas/_orig"): os.makedirs(c, exist_ok=True)

ICONOS = {   # slug: (id, nombre es-MX del tooltip o None si Wowhead aún no lo traduce, frase)
    "tomo": (276561, "Tomo oscuro", "p1_1"), "tomo_dalaran": (275989, "Tomo de Dalaran", "p1_2"), "llave_cloacas": (277507, "Llave de las Cloacas de Dalaran", "p1_7"),
    "documentos": (274041, "Caja de documentos", "p2_3"), "cabeza_abominable": (280438, "Cabeza abominable", "p3_3"), "llave_arca": (11078, "Llave del arca de reliquias", "p6_1"),
    "corazon": (11309, "El corazón de la montaña", "p6_3"), "anillo_magma": (22255, None, "p6_4"), "carne": (249695, "Carne corrupta", "p7_1"), "vaina": (249900, "Vaina de semilla regurgitada", "p7_2"),
    "retono": (249898, None, "p7_3"), "sello_asc": (12344, None, "p10_1"), "medallon": (7740, "Medallón de Gni'kiv", "p8_5"), "baston_tsol": (7741, "El bastón de Tsol", "p8_5"),
    "baston_pre": (7733, "Bastón de Prehistoria", "p8_5"), "escudo_olaf": (9404, None, "p8_3"), "molde": (267137, "Moldeado de Krol'dok", "p11_1"), "llave_krol": (267089, "Llave de base Krol'dok", "p11_2"),
    "sangre": (13523, "Sangre inocente", "p12_3"), "pica": (12533, "Pica férrea", "p15_1"), "cabeza_omokk": (12534, "Cabeza de Omokk", "p15_1"), "reliquia": (270865, "Reliquia de titán", "p17_3"),
    "fragmento_r": (10441, "Fragmento resplandeciente", "p19_3"), "daga_lyn": (273053, None, "p1_6"), "guantes_lyn": (273054, None, "p1_6"), "escudo_lyn": (273055, None, "p1_6"),
    "toga": (274611, None, "p4_4"), "capa": (274612, None, "p4_4"), "corazon_prim": (274615, None, "p4_4"), "sulthraze": (9372, None, "p13_4"),
}
HECHIZOS = {"bendicion": (8733, None, "p18_2")}
MODELOS = {}
CAPTURAS = {}
RECUADROS = {"constructo": ("constructo__0", (.3, .07, .78, .6), "Estatua de la Cámara Negra (Warbringer Construct)", "p6_2"),   # slug: (archivo de pegatinas/_orig, recorte en fracciones, identidad, frase) · fichas de Wowpedia, miradas en previews/retratos_N.jpg
    "mutanus": ("mutanus__1", (0, 0, 1, .95), "Mutanus el Devorador", "p19_2"), "gelihast": ("gelihast__0", (0, 0, .86, 1), "Gelihast", "p18_1"), "aquanis": ("aquanis__0", (0, .05, 1, .95), "Barón Aquanis", "p18_3"),
    "ribalimpia": ("ribalimpia__3", (.12, 0, .95, .62), "Alto inquisidor Ribalimpia", "p16_2"), "mograine": ("mograine__0", (.1, .12, .95, .8), "Mograine", "p16_1"), "urok": ("urok__0", (0, 0, 1, 1), "Urok Aullasino", "p15_1"),
    "omokk": ("omokk__1", (0, 0, 1, 1), "Omokk", "p15_1"), "atalalarion": ("atalalarion__0", (0, 0, 1, 1), "Atal'alarion", "p14_3"), "bly": ("bly__0", (0, 0, 1, .6), "Sargento Bly", "p13_1"),
    "weegli": ("weegli__0", (.18, .05, 1, .72), "Weegli", "p13_2"), "ukorz": ("ukorz__0", (.08, 0, 1, .72), "Ukorz Cabellarena", "p13_3"), "jandice": ("jandice__1", (.2, 0, 1, .55), "Jandice Barov", "p12_1"),
    "kirtonos": ("kirtonos__0", (.05, 0, .95, 1), "Kirtonos", "p12_3"), "vael": ("vael__0", (0, 0, 1, 1), "Vaelastrasz", "p10_3"), "rend": ("rend__0", (.08, 0, .95, .8), "Rend Puño Negro", "p10_3"),
    "baelog": ("baelog__0", (0, 0, 1, .72), "Baelog", "p8_1"), "eric": ("eric__0", (0, 0, 1, .72), "Eric el Veloz", "p8_1"), "olaf": ("olaf__0", (0, 0, 1, .72), "Olaf", "p8_1"),
    "hierraya": ("hierraya__0", (0, 0, 1, .6), "Hierraya", "p8_5"), "revelosh": ("revelosh__0", (0, 0, 1, .9), "Revelosh", "p8_5"), "magni": ("magni__3", (.05, 0, .95, .85), "Rey Magni", "p20_2"),
    "baron": ("baron__0", (0, 0, 1, .62), "Barón Osahendido", "p5_1"), "garithos": ("garithos__0", (.04, .04, .96, .96), "Garithos (Warcraft III)", "p3_4"), "garithos_c": ("garithos__1", (0, 0, 1, 1), "Garithos a caballo (Warcraft III)", "p3_4"),
    "doomgrip": ("doomgrip__0", (.12, 0, 1, .8), "El vigilante", "p6_3"), "falla": ("falla__0", (.08, 0, 1, .7), "Falla", "p19_3"), "faranell": ("faranell__1", (.1, 0, 1, .66), "Maestro boticario Faranell", "p3_3"),
    "naxx": ("naxx__0", (0, 0, 1, 1), "Naxxramas", "p5_3"), "gillijim": ("gillijim__0", (0, .1, 1, 1), "Isla de Gillijim en el mapa viejo", "p4_1"), "ambar": ("ambar__0", (0, 0, 1, .95), "Molino Ámbar", "p1_2"),
    "vikingos": ("vikingos__1", (0, 0, 1, 1), "The Lost Vikings (captura del juego)", "p8_2"), "camaranegra": ("camaranegra__0", (0, 0, 1, 1), "La Cámara Negra", "p6_0"),
}
CLIPS, CARAS = {}, {}
_m = None


def baja(u): return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read()


def x4(im):
    """RGBA ×4 con Real-ESRGAN en el procesador (color sobre su propio borde, transparencia aparte)."""
    global _m
    import cv2, torch, reescalar as R
    torch.set_num_threads(4)
    if _m is None:
        _m = R.RRDBNet(); s = torch.load(R.PESOS, map_location="cpu", weights_only=True); _m.load_state_dict(s.get("params_ema", s.get("params", s)), strict=True); _m.eval()
    a = np.asarray(im.convert("RGBA")); rgb, al = a[..., :3].copy(), a[..., 3]
    if al.min() < 250:   # relleno del borde para que no salga halo
        rgb = cv2.inpaint(rgb, (al < 200).astype("uint8"), 3, cv2.INPAINT_TELEA) if max(rgb.shape) < 700 else rgb
    with torch.no_grad(): o = _m(torch.from_numpy(rgb.copy()).permute(2, 0, 1).float().div(255)[None])[0].clamp(0, 1).mul(255).byte().permute(1, 2, 0).numpy()
    b = cv2.resize(rgb, (o.shape[1], o.shape[0]), interpolation=cv2.INTER_LANCZOS4); o = cv2.addWeighted(np.ascontiguousarray(o), .85, b, .15, 0)
    A = cv2.resize(al, (o.shape[1], o.shape[0]), interpolation=cv2.INTER_CUBIC)
    return Image.fromarray(np.dstack([o, A]))


def recorta(im, mg=6):
    b = im.getchannel("A").point(lambda a: 255 if a > 20 else 0).getbbox()
    return im.crop((max(0, b[0] - mg), max(0, b[1] - mg), min(im.width, b[2] + mg), min(im.height, b[3] + mg))) if b else im


def sin_fondo(im):
    from rembg import new_session, remove
    import cv2
    a = np.asarray(remove(im.convert("RGB"), session=new_session("isnet-general-use", providers=["CPUExecutionProvider"]))).copy()
    al = np.clip((a[..., 3].astype("float32") - 70) * 255 / 150, 0, 255).astype("uint8")   # fuera el velo de fondo
    n, et, st, _ = cv2.connectedComponentsWithStats((al > 60).astype("uint8"))
    if n > 1: al[et != 1 + st[1:, 4].argmax()] = 0    # solo la pieza principal
    a[..., 3] = al
    return recorta(Image.fromarray(a))


def guarda(s, im, cred, **k):
    im.thumbnail((1000, 1000), Image.LANCZOS); im.save(f"pegatinas/{s}.png"); cred[s] = dict(k, tam=f"{im.width}x{im.height}"); print("ok", s, im.size, flush=True)
    json.dump(cred, open("pegatinas/_creditos.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if s in CARAS:
        x0, y0, x1, y1 = CARAS[s]; im.crop((int(x0 * im.width), int(y0 * im.height), int(x1 * im.width), int(y1 * im.height))).save(f"caras/{s}.png")


def main(solo):
    fc = "pegatinas/_creditos.json"; cred = json.load(open(fc, encoding="utf-8")) if os.path.exists(fc) else {}
    va = lambda s: s in solo or (not solo and (s not in cred or not os.path.exists(f"pegatinas/{s}.png")))
    ya = lambda s: s not in solo and os.path.exists(f"pegatinas/{s}.png")   # hecha en una pasada cortada: solo falta su crédito
    for s, (i, nom, fr) in ICONOS.items():
        if not va(s): continue
        d = j(f"https://nether.wowhead.com/forever/mx/tooltip/item/{i}"); u = f"https://wow.zamimg.com/images/wow/icons/large/{d['icon']}.jpg"
        if nom and d["name"] != nom: print("⚠ NOMBRE", s, d["name"], "≠", nom)
        im = Image.open(f"pegatinas/{s}.png") if ya(s) else x4(Image.open(io.BytesIO(baja(u)))).resize((400, 400), Image.LANCZOS)
        guarda(s, im, cred, tipo="objeto (ícono oficial)", identidad=f"objeto {i}: «{d['name']}»", url=u, ficha=f"https://www.wowhead.com/forever/item={i}", frase=fr)
    for s, (i, nom, fr) in HECHIZOS.items():
        if not va(s): continue
        d = j(f"https://nether.wowhead.com/forever/mx/tooltip/spell/{i}"); u = f"https://wow.zamimg.com/images/wow/icons/large/{d['icon']}.jpg"
        im = Image.open(f"pegatinas/{s}.png") if ya(s) else x4(Image.open(io.BytesIO(baja(u)))).resize((400, 400), Image.LANCZOS)
        guarda(s, im, cred, tipo="hechizo (ícono oficial)", identidad=f"hechizo {i}: «{d['name']}»", url=u, ficha=f"https://www.wowhead.com/forever/spell={i}", frase=fr)
    for s, (did, npc, nom, fr) in MODELOS.items():
        if not va(s): continue
        u = f"https://wow.zamimg.com/modelviewer/classicplus/webthumbs/npc/{did % 256}/{did}.webp"
        im = Image.open(f"pegatinas/{s}.png") if ya(s) else x4(recorta(Image.open(io.BytesIO(baja(u))).convert("RGBA"), 3))
        guarda(s, im, cred, tipo="modelo 3D del juego", identidad=f"npc {npc}: {nom}; displayId {did}", url=u, ficha=f"https://www.wowhead.com/forever/npc={npc}", frase=fr)
    for s, (f, que, fr) in CAPTURAS.items():
        if not va(s): continue
        p = next(iter(w(action="query", titles="File:" + f, prop="imageinfo", iiprop="url")["query"]["pages"].values()))["imageinfo"][0]["url"]
        im = Image.open(io.BytesIO(baja(p))).convert("RGB"); im.save(f"pegatinas/_orig/{s}_wiki.png"); im = sin_fondo(im)
        if max(im.size) < 700: im = x4(im)
        guarda(s, im, cred, tipo="captura del juego", identidad=que, url=p, frase=fr)
    for s, (f, (x0, y0, x1, y1), que, fr) in RECUADROS.items():
        if not va(s): continue
        im = Image.open(f"pegatinas/_orig/{f}.png").convert("RGB"); w0, h0 = im.size; im = im.crop((int(x0 * w0), int(y0 * h0), int(x1 * w0), int(y1 * h0)))
        im = im.resize((im.width * 3, im.height * 3), Image.NEAREST) if s == "vikingos" else x4(im).convert("RGB") if max(im.size) < 620 else im
        im.thumbnail((1000, 1000), Image.LANCZOS); m = Image.new("L", im.size); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), im.width // 24, fill=255); im.putalpha(m)
        guarda(s, im, cred, tipo="captura del juego (recuadro)", identidad=que, url="ficha de Wowpedia: " + f, frase=fr)
    import subprocess
    for s, (f, t, (x0, y0, x1, y1), que, fr, *z) in CLIPS.items():
        if not va(s) or not os.path.exists(f"bodega/_crudo/{f}.mp4"): continue
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", f"bodega/_crudo/{f}.mp4", "-frames:v", "1", "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True).stdout
        im = Image.open(io.BytesIO(r)).convert("RGB").crop((x0, y0, x1, y1)); im.save(f"pegatinas/_orig/{s}_clip.png")
        if max(im.size) < 700: im = x4(im).convert("RGB")
        m = Image.new("L", im.size); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), im.width // 18, fill=255); im.putalpha(m)
        guarda(s, im, cred, tipo="cuadro de un clip real (recuadro)", identidad=que, url=f"https://youtu.be/{f.split('@')[0]}", frase=fr)


def hoja():
    F = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 15); C = json.load(open("pegatinas/_creditos.json", encoding="utf-8"))
    L = [s for s in [*ICONOS, *HECHIZOS, *MODELOS, *CAPTURAS, *RECUADROS, *CLIPS] if os.path.exists(f"pegatinas/{s}.png")]; W, H = 270, 320
    S = Image.new("RGB", (7 * W, ((len(L) + 6) // 7) * H), (45, 95, 70)); d = ImageDraw.Draw(S)
    for i, s in enumerate(L):
        x, y = i % 7 * W, i // 7 * H; im = Image.open(f"pegatinas/{s}.png").convert("RGBA"); im.thumbnail((W - 16, 224)); S.paste(im, (x + (W - im.width) // 2, y + 4), im)
        q = C[s]["identidad"]; fr = C[s]["frase"]; d.text((x + 5, y + 230), f"{s} · {C[s]['tam']}", font=F, fill="yellow")
        d.text((x + 5, y + 248), q[:34], font=F, fill="white"); d.text((x + 5, y + 265), q[34:68], font=F, fill="white"); d.text((x + 5, y + 283), f"{fr}", font=F, fill=(190, 230, 255))
    S.save("previews/pegatinas_check.jpg", quality=88); print(len(L), "pegatinas en la hoja")


if __name__ == "__main__":
    hoja() if sys.argv[1:] == ["hoja"] else main(set(sys.argv[1:]))
