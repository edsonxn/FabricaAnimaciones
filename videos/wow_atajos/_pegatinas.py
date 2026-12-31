# -*- coding: utf-8 -*-
"""Pegatinas de wow_atajos: SOLO imágenes reales del juego. Identidad = id de Wowhead Forever, no el nombre del archivo.
- ICONOS: tooltip es-MX de Wowhead Forever → ícono oficial (zamimg, 56 px) ×4 con Real-ESRGAN por PROCESADOR.
- MODELOS: modelo 3D del PNJ en Wowhead Forever (webthumb classicplus, fondo transparente) ×3. displayId: mapa mundial de Wowhead Forever
  (fuente/world_map.txt, campo «model») o la ficha del raro en ForeverDB (img/creatures/<displayId>), comprobado contra la captura de la wiki.
- CAPTURAS: archivo de la infobox de warcraft.wiki.gg, sin fondo (rembg isnet: birefnet pasa de 8 GB en el carril). · CLIPS: cuadro real a 1080p de bodega/_crudo, recortado y sin fondo.
  python _pegatinas.py [slug …]      → pegatinas/<slug>.png + pegatinas/_creditos.json (los personajes, además, caras/<slug>.png)
  python _pegatinas.py hoja          → previews/pegatinas_check.jpg
Dentro de:  python nucleo/atlas3d/carril_cpu.py --yo wow_atajos "python videos/wow_atajos/_pegatinas.py" """
import io, json, os, sys, urllib.parse, urllib.request
os.environ["CUDA_VISIBLE_DEVICES"] = "-1"   # la tarjeta es de otro video
import numpy as np
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D); sys.path[:0] = [D, os.path.join(D, "..", "..", "nucleo", "atlas3d")]
from _imgs import UA, j, w
for c in ("pegatinas", "caras", "previews", "pegatinas/_orig"): os.makedirs(c, exist_ok=True)

ICONOS = {   # slug: (id, nombre es-MX del tooltip, frase)
    "llave_taller": (6893, "Llave de taller", "p7_0"), "llave_forja": (11000, "Llave de Forjatiniebla", "p6_0"), "ferrovil": (10999, "Ferrovil", "p6_3"),
    "cetro": (17191, "Cetro de Celebras", "p5_0"), "vara": (17702, "Vara de Celebras", "p5_2"), "diamante": (17703, "Diamante de Celebras", "p5_2"),
    "transpondedor": (9173, "Transpondedor goblin", "p4_0"), "gadgetzan": (260819, None, "p3_2"), "vista_eterna": (260820, None, "p3_2"),
    "hogar": (6948, "Piedra de hogar", "p3_3"), "fragmento": (6265, "Fragmento de alma", "p11_2"), "llave_garganta": (5396, None, "p10_1"),
}
HECHIZOS = {"volador": (1225490, "Volador frecuente", "p12_0"), "invocacion": (698, "Ritual de invocación", "p11_2")}
MODELOS = {   # slug: (displayId, npc, nombre, frase)
    "franclorn": (8698, 8888, "Franclorn Forjador", "p6_1"), "scooty": (7036, 7853, "Scooty", "p4_3"), "nogg": (7135, 3412, "Nogg", "p4_2"), "sovik": (7136, 3413, "Sovik", "p4_3"),
}
_W = "infobox de su página en warcraft.wiki.gg"
CAPTURAS = {   # slug: (archivo de la wiki, identidad, frase)
    "electrocutor": ("Electrocutioner 6000.jpg", "Electrocutor 6000 (npc 6235): " + _W, "p7_1"),
    "finoso": ("Fineous Darkvire.jpg", "Finoso Virunegro (npc 9056): " + _W, "p6_3"),
    "celebras": ("Celebras.jpg", "Celebras el Redimido (npc 13716): " + _W, "p5_2"),
    "theradras": ("Theradras.jpg", "Princesa Theradras (npc 12201): " + _W, "p5_1"),
    "piedra_encuentro": ("Meeting stone.jpg", "Piedra de encuentro: " + _W, "p11_1"),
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
    L = [s for s in [*ICONOS, *HECHIZOS, *MODELOS, *CAPTURAS, *CLIPS] if os.path.exists(f"pegatinas/{s}.png")]; W, H = 270, 320
    S = Image.new("RGB", (7 * W, ((len(L) + 6) // 7) * H), (45, 95, 70)); d = ImageDraw.Draw(S)
    for i, s in enumerate(L):
        x, y = i % 7 * W, i // 7 * H; im = Image.open(f"pegatinas/{s}.png").convert("RGBA"); im.thumbnail((W - 16, 224)); S.paste(im, (x + (W - im.width) // 2, y + 4), im)
        q = C[s]["identidad"]; fr = C[s]["frase"]; d.text((x + 5, y + 230), f"{s} · {C[s]['tam']}", font=F, fill="yellow")
        d.text((x + 5, y + 248), q[:34], font=F, fill="white"); d.text((x + 5, y + 265), q[34:68], font=F, fill="white"); d.text((x + 5, y + 283), f"{fr}", font=F, fill=(190, 230, 255))
    S.save("previews/pegatinas_check.jpg", quality=88); print(len(L), "pegatinas en la hoja")


if __name__ == "__main__":
    hoja() if sys.argv[1:] == ["hoja"] else main(set(sys.argv[1:]))
