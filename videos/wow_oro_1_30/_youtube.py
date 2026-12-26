# -*- coding: utf-8 -*-
"""youtube.json con los capítulos sacados de timeline.json (repetir si cambia la voz). Nombres de objetos: _nombres.json (fichas oficiales por idioma)."""
import json
tl = json.load(open("timeline.json", encoding="utf-8"))
T = {e["id"]: e["t0"] for e in tl["escenas"]}
N = json.load(open("_nombres.json", encoding="utf-8"))
SIG = "https://youtu.be/CbnudYROkzs"          # 15 farmeos del 30 al 50
SERIE = "https://www.youtube.com/@NadieLeeLaMision"   # ⚠ cambiar por el enlace de «Siete costillas» en cuanto exista (estreno dom 27-dic 12:00)
m = lambda k: "0:00" if k == "gancho" else f"{int(T[k] // 60)}:{int(T[k] % 60):02d}"
n = lambda k, l: N[k][l]
C = {   # puesto: (es, en, pt, ru, id, ar)
    15: (n("liquen", "mx") + " · nivel 1", n("liquen", "en") + " · level 1", n("liquen", "pt") + " · nível 1", n("liquen", "ru") + " · 1-й уровень"),
    14: ("Jabalíes de Durotar · 6-12 · Horda", "Durotar boars · 6-12 · Horde", "Javalis de Durotar · 6-12 · Horda", n("jabali", "ru") + ", Дуротар · 6-12 · Орда"),
    13: ("Circuito del cobre en Elwynn · 1-12 · Alianza", "Elwynn copper loop · 1-12 · Alliance", n("mena_cobre", "pt") + " em Elwynn · 1-12 · Aliança", n("mena_cobre", "ru") + ", Элвиннский лес · 1-12 · Альянс"),
    12: ("Vender mascotas · cualquier nivel", "Reselling vendor pets · any level", "Revender mascotes · qualquer nível", "Перепродажа питомцев · любой уровень"),
    11: ("Coyotes de los Páramos de Poniente · 10-12", "Westfall coyotes · 10-12", n("coyote", "pt") + ", Cerro Oeste · 10-12", n("coyote", "ru") + ", Западный Край · 10-12"),
    10: (n("pez", "mx") + " de Los Baldíos · 10+", n("pez", "en") + ", The Barrens · 10+", n("pez", "pt") + ", Sertões · 10+", n("pez", "ru") + ", Степи · 10+"),
    9: ("Libranzas lacradas · 10+", "Sealed Writs · 10+", n("libranza", "pt") + " · 10+", n("libranza", "ru") + " · 10+"),
    8: ("Diablos de polvo de Poniente · 18-20", "Westfall dust devils · 18-20", n("polvo", "pt") + ", Cerro Oeste · 18-20", n("polvo", "ru") + ", Западный Край · 18-20"),
    7: ("Crías de dragón de Los Humedales · 24-27", "Wetlands whelps · 24-27", n("glandula", "pt") + ", Pantanal · 24-27", n("glandula", "ru") + ", Болотина · 24-27"),
    6: ("Planos de campamento · mazmorras 17+", "Camp plans · dungeons 17+", "Plantas de acampamento · masmorras 17+", "Чертежи лагеря · подземелья 17+"),
    5: ("Mina de la Costa del Oro · 14-18 · Alianza", "Gold Coast Quarry · 14-18 · Alliance", "Mina da costa, Cerro Oeste · 14-18 · Aliança", "Шахта на побережье, Западный Край · 14-18 · Альянс"),
    4: ("Castillo de Durnholde · 20-24", "Durnholde Keep · 20-24", "Durnholde, Contraforte de Eira dos Montes · 20-24", "Дарнхольд, Предгорья Хилсбрада · 20-24"),
    3: ("Cóndores temibles de Crestagrana · 17-20", "Redridge condors · 17-20", n("condor", "pt") + ", Montanhas Cristarrubra · 17-20", n("condor", "ru") + ", Красногорье · 17-20"),
    2: ("Bael Modan · 21-25 · Horda", "Bael Modan · 21-25 · Horde", "Bael Modan, Sertões · 21-25 · Horda", "Бейл Модан, Степи · 21-25 · Орда"),
    1: ("Cavernas de Rethban · 18-22", "Rethban Caverns · 18-22", n("mena_estano", "pt") + ", Montanhas Cristarrubra · 18-22", n("mena_estano", "ru") + ", Красногорье · 18-22")}


def cap(j, ini, cu, fin):
    return "\n".join([f"0:00 {ini}"] + [f"{m(f'p{i}')} #{i} {C[i][j]}" for i in range(15, 0, -1)] + [f"{m('cuentas')} {cu}", f"{m('trailer')} Siete costillas · Nadie Lee la Misión", f"{m('cierre')} {fin}"])


TAGS = "#WoWForever #WorldofWarcraft #WoWClassic"
ES = f"""15 maneras de ganar ORO del nivel 1 al 30 en World of Warcraft Forever: el lugar exacto, el nivel, la facción y cuánto paga cada una, del que menos rinde al que más. Cobre en Elwynn, jabalíes en Durotar, conejos que se venden al triple, el Pez descarriado de Los Baldíos, la seda de Durnholde y una cueva de Crestagrana donde alguien sacó más de 4 de oro en media hora.

Los precios son de la subasta de mediados y finales de diciembre de 2026: cambian cada día, así que mira la tuya antes de salir a farmear.
Data by Umbral Market.

¿Ya llegaste al 30? Los 15 FARMEOS de ORO del 30 al 50: {SIG}

CAPÍTULOS
{cap(0, "10 de oro sin subir del nivel 1", "Cuántas horas hasta la montura", "Cierre")}

Cuéntame en los comentarios en qué nivel vas y cuál vas a probar esta noche. Todos se leen.

¿Para quién eran las costillas? El capítulo completo de «Siete costillas», ficción basada en una misión real, en nuestro canal nuevo, Nadie Lee la Misión: {SERIE}

{TAGS}"""
EN = f"""15 ways to make GOLD from level 1 to 30 in World of Warcraft Forever: the exact spot, the level, the faction and what each one pays, from worst to best.

Auction prices are from December 2026 and change every day: check yours first. Data by Umbral Market.

Already level 30? 15 GOLD farms from 30 to 50: {SIG}

CHAPTERS
{cap(1, "10 gold without leaving level 1", "How many hours until your mount", "Outro")}

Full episode of "Siete costillas" on our new channel, Nadie Lee la Misión (a WoW fiction series, in Spanish): {SERIE}

{TAGS}"""
PT = f"""15 maneiras de ganhar OURO do nível 1 ao 30 no World of Warcraft Forever: o lugar exato, o nível, a facção e quanto cada uma paga, da pior para a melhor.

Os preços da casa de leilões são de dezembro de 2026 e mudam todo dia: confira o seu servidor antes. Data by Umbral Market.

Já chegou ao 30? 15 farms de OURO do 30 ao 50: {SIG}

CAPÍTULOS
{cap(2, "10 de ouro sem sair do nível 1", "Quantas horas até a montaria", "Encerramento")}

Episódio completo de «Siete costillas» no nosso canal novo, Nadie Lee la Misión (série de ficção de WoW, em espanhol): {SERIE}

{TAGS}"""
RU = f"""15 способов заработать ЗОЛОТО с 1 по 30 уровень в World of Warcraft Forever: точное место, уровень, фракция и сколько платит каждый, от худшего к лучшему.

Цены аукциона за декабрь 2026 года меняются каждый день: проверьте свой сервер. Data by Umbral Market.

Уже 30-й уровень? 15 мест фарма золота с 30 по 50: {SIG}

ЭПИЗОДЫ
{cap(3, "10 золотых на 1-м уровне", "Сколько часов до ездового животного", "Финал")}

Полная серия «Siete costillas» на нашем новом канале Nadie Lee la Misión (художественный сериал по WoW, на испанском): {SERIE}

{TAGS}"""
ID = f"""15 cara mendapatkan GOLD dari level 1 sampai 30 di World of Warcraft Forever: lokasi tepatnya, level, faksi, dan berapa hasilnya, dari yang terendah sampai yang tertinggi.

Harga auction house dari Desember 2026 dan berubah setiap hari: cek dulu di servermu. Data by Umbral Market.

Sudah level 30? 15 farming GOLD level 30-50: {SIG}

BAB
{cap(1, "10 gold tanpa naik dari level 1", "Berapa jam sampai punya mount", "Penutup")}

Episode lengkap "Siete costillas" ada di channel baru kami, Nadie Lee la Misión (serial fiksi WoW, berbahasa Spanyol): {SERIE}

{TAGS}"""
AR = f"""15 طريقة لجمع الذهب من المستوى 1 إلى 30 في World of Warcraft Forever: المكان بالضبط والمستوى والفصيل وكم تربح من كل طريقة، من الأقل إلى الأكثر.

أسعار المزاد من ديسمبر 2026 وتتغير كل يوم، فتحقق من خادمك أولاً. Data by Umbral Market.

وصلت إلى المستوى 30؟ 15 مكاناً لجمع الذهب من 30 إلى 50: {SIG}

الفصول
{cap(1, "10 ذهب في المستوى 1", "كم ساعة حتى تشتري المطية", "الخاتمة")}

الحلقة الكاملة من «Siete costillas» على قناتنا الجديدة Nadie Lee la Misión (مسلسل خيالي من عالم WoW بالإسبانية): {SERIE}

{TAGS}"""
Y = dict(titulo="15 FARMEOS de ORO del 1 al 30 en WoW Forever",
         titulos_alternativos=["ORO en WoW Forever del 1 al 30: 15 lugares EXACTOS", "WoW Forever: 10 de ORO en nivel 1 y 14 farmeos más"],
         descripcion=ES, etiquetas=["wow forever", "world of warcraft forever", "wow forever oro", "farmear oro wow forever", "oro wow forever", "guia de oro wow",
                                    "wow forever nivel bajo", "wow classic oro", "como ganar oro wow", "wow en español", "cronicas de warcraft"],
         promocion_pagada=False, categoria=20, idioma="es", idioma_audio="es", miniatura="salida/miniatura.jpg", subtitulos="salida/wow_oro_1_30.srt",
         idiomas={"en-US": dict(titulo="15 GOLD FARMS from 1 to 30 in WoW Forever", descripcion=EN, miniatura="salida/miniatura_en.jpg"),
                  "pt-BR": dict(titulo="15 FARMS de OURO do 1 ao 30 no WoW Forever", descripcion=PT, miniatura="salida/miniatura_pt.jpg"),
                  "ar": dict(titulo="15 طريقة لجمع الذهب من 1 إلى 30 في WoW Forever", descripcion=AR, miniatura="salida/miniatura_ar.jpg"),
                  "id": dict(titulo="15 Farming GOLD Level 1-30 di WoW Forever", descripcion=ID, miniatura="salida/miniatura_id.jpg"),
                  "ru": dict(titulo="15 мест ФАРМА ЗОЛОТА 1-30 в WoW Forever", descripcion=RU, miniatura="salida/miniatura_ru.jpg")})
json.dump(Y, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k, t in [("es", Y["titulo"])] + [(k, v["titulo"]) for k, v in Y["idiomas"].items()]:
    print(k, len(t))
print(cap(0, "ini", "cu", "fin"))
