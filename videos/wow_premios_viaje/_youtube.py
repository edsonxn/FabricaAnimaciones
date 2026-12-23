# -*- coding: utf-8 -*-
"""youtube.json con los capítulos sacados de timeline.json (repetir si cambia la voz). Nombres: es-MX, en, pt oficiales de Wowhead Forever."""
import json
tl = json.load(open("timeline.json", encoding="utf-8"))
T = {e["id"]: e["t0"] for e in tl["escenas"]}
m = lambda k: "0:00" if k == "gancho" else f"{int(T[k] // 60)}:{int(T[k] % 60):02d}"
RUTA = "https://youtu.be/Rcu_3ztFANk"
NOM = {  # n: (es, en, pt)
    10: ("Gorgojo gordo y flojo (mascota)", "Weevil K. Neevil (pet)", "Bezorra A. Trevida (mascote)"),
    9: ("Faltriquera de seda de araña · Horda", "Spidersilk Pouch · Horde", "@276891 · Horda"),
    8: ("Luz de Elune · Alianza", "Light of Elune · Alliance", "@5816 · Aliança"),
    7: ("Cronómetro ingenioso", "Nifty Stopwatch", "@2820"),
    6: ("Réplica de la vara de Dartol · Alianza", "Replica Dartol's Rod · Alliance", "Réplica do Bastão de Dartol · Aliança"),
    5: ("Brújula de Smotts", "Smotts' Compass", "@4130"),
    4: ("Runa del capitán de la guardia y Medallón Vilrama", "Rune of the Guard Captain and Vilebranch Medallion", "Runa do Capitão da Guarda e Medalhão Ramatorpe"),
    3: ("Morral de expedicionario", "Explorer's Knapsack", "@11324"),
    2: ("La bolsa roja", "Red Bag", "@226697"),
    1: ("Bolsón postal de Hyjal", "Hyjal Postal Satchel", "Algibeira Postal de Hyjal")}
PT = {k: v.strip("[]") for k, v in json.load(open("_nombres_pt.json", encoding="utf-8")).items()}
def cap(j, ini, fin):
    L = [f"0:00 {ini}"]
    for n in range(10, 0, -1):
        x = NOM[n][j]
        if x.startswith("@"):
            i, *r = x[1:].split(" ", 1); x = PT[i] + (" " + r[0] if r else "")
        L.append(f"{m(f'p{n}')} #{n} {x}")
    return "\n".join(L + [f"{m('cierre')} {fin}"])
TAGS = "#WoWForever #WorldofWarcraft #WoWClassic"
ES = f"""10 premios de misión de World of Warcraft Forever que valen el viaje: bolsas de hasta 18 casillas, una brújula que señala cofres del tesoro, un cronómetro para correr más rápido, una vara que te convierte en fúrbolg y una mascota que no hace absolutamente nada. En cada parada: el nivel, la facción, la ruta sobre el mapa y para quién NO merece la pena.

¿Vas subiendo de nivel? La RUTA del 1 al 60 en WoW Forever, zona por zona: {RUTA}

CAPÍTULOS
{cap(0, "10 premios, 14 zonas", "Cierre")}

Cuéntame en los comentarios cuál vas a buscar primero. Todos se leen.

{TAGS}"""
EN = f"""10 World of Warcraft Forever quest rewards worth the trip: bags of up to 18 slots, a compass that points to treasure chests, a stopwatch that makes you run faster, a rod that turns you into a furbolg and a pet that does absolutely nothing. For every stop: level, faction, the route on the map and who should skip it.

Leveling up? The WoW Forever 1-60 ROUTE, zone by zone: {RUTA}

CHAPTERS
{cap(1, "10 rewards, 14 zones", "Outro")}

{TAGS}"""
P = f"""10 recompensas de missão de World of Warcraft Forever que valem a viagem: bolsas de até 18 espaços, uma bússola que aponta baús do tesouro, um cronômetro para correr mais rápido, um bastão que transforma você em furbolg e um mascote que não faz absolutamente nada. Em cada parada: o nível, a facção, a rota no mapa e para quem NÃO vale a pena.

Está upando? A ROTA do 1 ao 60 no WoW Forever, zona por zona: {RUTA}

CAPÍTULOS
{cap(2, "10 recompensas, 14 zonas", "Encerramento")}

{TAGS}"""
AR = f"""10 مكافآت مهام في World of Warcraft Forever تستحق الرحلة: حقائب تصل إلى 18 خانة، وبوصلة تشير إلى صناديق الكنز، وساعة توقيت تجعلك تركض أسرع، وعصا تحولك إلى فوربولغ، وحيوان أليف لا يفعل شيئًا على الإطلاق. في كل محطة: المستوى والفصيل والطريق على الخريطة ومن لا تستحق منه العناء.

مسار المستويات من 1 إلى 60 في WoW Forever منطقة بمنطقة: {RUTA}

الفصول
{cap(1, "10 مكافآت و14 منطقة", "الخاتمة")}

{TAGS}"""
Y = dict(titulo="10 PREMIOS de WoW Forever que valen el VIAJE",
         titulos_alternativos=["10 MISIONES de WoW Forever con premios que NADIE busca", "WoW Forever: 10 PREMIOS que casi todos se saltan"],
         descripcion=ES, etiquetas=["wow forever", "world of warcraft forever", "wow forever misiones", "wow forever recompensas", "wow forever bolsas",
                                    "wow forever guia", "wow classic", "brujula de smotts", "monte hyjal", "wow en español", "cronicas de warcraft"],
         promocion_pagada=False, categoria=20, idioma="es", idioma_audio="es", miniatura="salida/miniatura.jpg", subtitulos="salida/wow_premios_viaje.srt",
         idiomas={"en-US": dict(titulo="10 WoW Forever REWARDS Worth the TRIP", descripcion=EN, miniatura="salida/miniatura_en.jpg"),
                  "pt-BR": dict(titulo="10 RECOMPENSAS do WoW Forever que valem a VIAGEM", descripcion=P, miniatura="salida/miniatura_pt.jpg"),
                  "ar": dict(titulo="10 مكافآت تستحق الرحلة في WoW Forever", descripcion=AR, miniatura="salida/miniatura_ar.jpg")})
json.dump(Y, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k, t in [("es", Y["titulo"])] + [(k, v["titulo"]) for k, v in Y["idiomas"].items()]:
    print(k, len(t))
print(cap(2, "ini", "fin"))
