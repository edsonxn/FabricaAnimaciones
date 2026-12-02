# -*- coding: utf-8 -*-
"""Hoja «CADA IMAGEN ES DE LO QUE SE NOMBRA» (regla 6-nov-2026; copiado de wow_ajustes_macros/_peg_check.py, 2-dic-2026).
Sin efectos.py con pegatinas todavía (25-nov): cada pegatina con su escena y su identidad de pegatinas/_creditos.json (qué es y de dónde
sale); las fotos de equipado (eq_*.jpg) y las tarjetas de comentarios (com_*) van al final. Con PEG_EFECTOS=1 y efectos.py escrito: cada
pegatina con la(s) frase(s) de la voz que la llaman.
previews/pegatinas_check_NN.jpg (24 por hoja).
    python _peg_check.py"""
import json
import os
import re
import textwrap

from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
PEG = os.path.join(AQUI, "pegatinas")
arch = {f.rsplit(".", 1)[0]: f for f in os.listdir(PEG) if f.endswith((".png", ".jpg"))}
slugs = set(arch)
usos = {}
EF = os.path.join(AQUI, "efectos.py")
if os.path.isfile(EF) and os.environ.get("PEG_EFECTOS"):
    for ln in open(EF, encoding="utf-8"):
        if ln.lstrip().startswith("#"):
            continue
        cads = re.findall(r'"([^"]+)"', ln)
        hits = [c for c in cads if c in slugs or "com_" + c in slugs]
        if not hits:
            continue
        frase = next((c for c in cads if c not in slugs and " " in c), cads[0])
        for h in hits:
            h = h if h in slugs else "com_" + h
            usos.setdefault(h, [])
            if frase not in usos[h]:
                usos[h].append(frase)
if not usos:
    cred = json.load(open(os.path.join(PEG, "_creditos.json"), encoding="utf-8"))
    for s, c in cred.items():
        if s in slugs:
            usos[s] = [f"[{c.get('escena', '?')}] {c.get('identidad', '')}"]
        if c.get("equipado"):
            usos["eq_" + s] = [f"[{c.get('escena', '?')}] ASÍ SE VE PUESTO: {c.get('nota_equipado', '')}"]
    coms = os.path.join(PEG, "_comentarios.txt")
    for ln in (open(coms, encoding="utf-8") if os.path.isfile(coms) else []):
        p = ln.split(" → ")
        if len(p) >= 6 and p[0].endswith(".png"):
            usos[p[0][:-4]] = [f"[{p[3]} · {p[4]}] {p[1]}: {p[5].split(' · ', 1)[-1][:110]}"]
    for s in slugs:
        if s.startswith("com_") and s not in usos:
            usos[s] = ["[comentario] tarjeta de comentario (otro paso)"]
F = ImageFont.truetype("arial.ttf", 17)
FB = ImageFont.truetype("arialbd.ttf", 19)
CW, CH, COLS, POR = 400, 330, 6, 24
orden = lambda kv: (kv[0].startswith("com_"), kv[0].startswith("eq_"), not kv[0].startswith("o_"), kv[0])
items = sorted(usos.items(), key=orden)
for k in range(0, len(items), POR):
    lote = items[k:k + POR]
    filas = (len(lote) + COLS - 1) // COLS
    hoja = Image.new("RGB", (CW * COLS, CH * filas), (25, 25, 25))
    d = ImageDraw.Draw(hoja)
    for i, (s, frases) in enumerate(lote):
        x, y = (i % COLS) * CW, (i // COLS) * CH
        im = Image.open(os.path.join(PEG, arch[s])).convert("RGBA")
        im.thumbnail((CW - 20, 200))
        fondo = Image.new("RGBA", im.size, (70, 70, 70, 255))
        fondo.alpha_composite(im)
        hoja.paste(fondo.convert("RGB"), (x + (CW - im.width) // 2, y + 6))
        d.text((x + 8, y + 210), s, font=FB, fill=(255, 220, 80))
        t = " | ".join(frases)
        for j, l in enumerate(textwrap.wrap(t, 40)[:4]):
            d.text((x + 8, y + 236 + j * 21), l, font=F, fill=(230, 230, 230))
    out = os.path.join(AQUI, "previews", f"pegatinas_check_{k // POR + 1:02d}.jpg")
    hoja.save(out, quality=82)
    print(out)
print(len(items), "imágenes")

# --- hoja compacta previews/pegatinas_check.jpg (640 de ancho, 5 por fila): personajes con su CARA (caras/<slug>.png = lo que va en
#     las tarjetas, regla R44), lo demás con la pegatina; nombre debajo. Sin tarjetas de comentarios.
CAR = os.path.join(AQUI, "caras")
todas = sorted((s for s in arch if not s.startswith("com_")), key=lambda s: (s.startswith("o_"), s.startswith("logro"), s))
CW2, CH2, C2 = 128, 150, 5
F2 = ImageFont.truetype("arialbd.ttf", 12)
h = Image.new("RGB", (CW2 * C2, CH2 * ((len(todas) + C2 - 1) // C2)), (35, 35, 35))
d = ImageDraw.Draw(h)
for i, s in enumerate(todas):
    x, y = (i % C2) * CW2, (i // C2) * CH2
    c = os.path.join(CAR, s + ".png")
    im = Image.open(c if os.path.isfile(c) else os.path.join(PEG, arch[s])).convert("RGBA")
    im.thumbnail((CW2 - 8, CH2 - 26))
    fondo = Image.new("RGBA", im.size, (75, 75, 75, 255))
    fondo.alpha_composite(im)
    h.paste(fondo.convert("RGB"), (x + (CW2 - im.width) // 2, y + 4))
    d.text((x + 3, y + CH2 - 20), s[:20], font=F2, fill=(255, 220, 80))
h.save(os.path.join(AQUI, "previews", "pegatinas_check.jpg"), quality=85)
print("previews/pegatinas_check.jpg", h.size, len(todas))
