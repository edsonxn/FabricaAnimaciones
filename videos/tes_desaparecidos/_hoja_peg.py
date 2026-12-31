# -*- coding: utf-8 -*-
"""previews/pegatinas_check.jpg: cada pegatina con la frase del guion que la llama (R32/R44)."""
import glob, os
from PIL import Image, ImageDraw, ImageFont
K = {"haming": "intro_0 p1_1", "torolf": "p1_2", "froki": "p1_3", "alduin": "intro_1 p1_2", "wyndelius": "intro_3 p14", "fjola": "intro_3 p6_3", "varona": "intro_3 p2", "cuchara": "intro_4", "leifnarr": "p15_2", "grosta": "p15_1", "garra_zafiro": "p14_2", "pocion_filtro": "p14_2",
     "valdr": "p13_1", "ari": "p13_1", "niels": "p13_1", "oso": "p13_2", "spriggan": "p13_2", "daga_valdr": "p13_3", "firir": "p12_1", "nota_rota": "p12_1", "falmer": "p12_1 p10_1", "eydis": "p12_3", "skuli": "p12_3", "cucharon": "p12_5",
     "angeline": "p11_1", "aldis": "p11_2", "skooma": "p11_4", "derkeethus": "p10", "ganzua": "p10_3", "vigilancia": "p10_4", "meeko": "p10_4", "isabelle": "p9_0", "ranmir": "p9_1", "vex": "p9_2", "carta_isabelle": "p9_3", "espada_vinculada": "p9_4",
     "torkild": "p8_0", "wulf": "p8_1", "hombre_oso": "p8_2", "selveni": "p7_1", "orfanato": "p7_2", "constance": "p7_3", "christer": "p6_1", "mistwatch": "p6_1", "anillo_fjola": "p6_3", "graciano_esqueleto": "p5_2", "crescio": "p5_1", "graciano_bloodmoon": "p5_3",
     "sibbi": "p4_1", "lynly": "p4_2", "zafiro": "p3_1", "glover": "p3_2", "gema_zafiro": "p3_4", "neloth": "p2_1", "engendro_ceniza": "p2_2", "canis": "p2_4", "tel_mithryn": "p2_1", "radio_yermo": "cierre_2"}
fs = [s for s in K if os.path.exists(f"pegatinas/{s}.png")]; print("sin imagen:", [s for s in K if s not in fs])
W, s = 9, 210; fo = ImageFont.truetype("arialbd.ttf", 16); im = Image.new("RGB", (W * s, -(-len(fs) // W) * (s + 40)), (90, 90, 100)); d = ImageDraw.Draw(im)
for i, f in enumerate(fs):
    a = Image.open(f"pegatinas/{f}.png").convert("RGBA"); a.thumbnail((s - 8, s - 8)); X, Y = i % W * s, i // W * (s + 40); im.paste(a, (X + (s - a.width) // 2, Y), a)
    d.text((X + 4, Y + s - 4), f, font=fo, fill=(255, 230, 80)); d.text((X + 4, Y + s + 14), K[f], font=fo, fill="white")
im.save("previews/pegatinas_check.jpg", quality=88)
