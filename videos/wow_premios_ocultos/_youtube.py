# -*- coding: utf-8 -*-
"""youtube.json con los capítulos sacados de timeline.json (repetir si cambia la voz). Nombres oficiales de Wowhead Forever (_nombres.json)."""
import json
tl = json.load(open("timeline.json", encoding="utf-8")); T = {e["id"]: e["t0"] for e in tl["escenas"]}
N = {k: {i: n.strip("[]") for i, n in v.items()} for k, v in json.load(open("_nombres.json", encoding="utf-8")).items()}
m = lambda k: "0:00" if k == "gancho" else f"{int(T[k] // 60)}:{int(T[k] % 60):02d}"
ANT, RUTA = "https://youtu.be/%s" % json.load(open("_enlaces.json"))["viaje"], "https://youtu.be/Rcu_3ztFANk"
FAC = {"H": dict(es="Horda", en="Horde", pt="Horda", ru="Орда", id="Horde"), "A": dict(es="Alianza", en="Alliance", pt="Aliança", ru="Альянс", id="Alliance")}
P = [(10, "284666", "Silbato de lobo", 19, ""), (9, "282637", "Dos mascotas: Huevo tembloroso y Prole de zancaalta", 16, ""), (8, "281059", "Hoja suelta de Talaclaros", 5, "H"),
     (7, "285089+281598", "Dos joyas que te hacen correr más", 34, ""), (6, "286541", "Pichel de Bael'dun", 22, "H"), (5, "275729", "Hoja propulsora oxidada", 54, "A"),
     (4, "219345", "Lazo infernal", 45, ""), (3, "213105", "Shawarmagedón", 32, ""), (2, "274761", "Localizador de sacerdote con paracaídas", 50, ""), (1, "221315", "Símbolos de viajante", 48, "")]
NIV = dict(es="nivel", en="level", pt="nível", ru="уровень", id="level", ar="level")
def cap(l, ini, fin):
    b = {"id": "en", "ar": "en"}.get(l, l); L = [f"0:00 {ini}"]
    for n, i, es, niv, f in P:
        x = es if l == "es" else " + ".join(N[b][q] for q in i.split("+"))
        L.append(f"{m(f'p{n}')} #{n} {x} · {NIV[l]} {niv}+" + (f" · {FAC[f][l if l in FAC[f] else 'en']}" if f else ""))
    return "\n".join(L + [f"{m('cierre')} {fin}"])
TAGS = "#WoWForever #WorldofWarcraft #WoWClassic"
def D(l, intro, ant, ruta, tcap, ini, fin, sale): return f"{intro}\n\n{ant}: {ANT}\n{ruta}: {RUTA}\n\n{tcap}\n{cap(l, ini, fin)}\n\n{sale}\n\n{TAGS}"
ES = D("es", "10 premios escondidos de World of Warcraft Forever, desde el nivel 5 hasta el 54, con el lugar exacto de cada uno en pantalla: un silbato que llama a un lobo, una maza de fuego que te da un ogro cocinero, una espada que también es una hélice, un sacerdote que baja en paracaídas y unos símbolos para dejarles mensajes a otros jugadores.",
       "La lista anterior, 10 premios que valen el viaje", "La RUTA del 1 al 60, zona por zona", "CAPÍTULOS", "10 premios que casi todos se saltan", "La próxima lista sale de tus comentarios",
       "¿Conoces un premio escondido que no salió? Escríbelo en los comentarios: de ahí sale la próxima lista.")
EN = D("en", "10 hidden rewards in World of Warcraft Forever, from level 5 to 54, with the exact location of each one on screen: a whistle that calls a wolf, a fire mace you get from an ogre cook, a sword that doubles as a propeller, a priest who parachutes in, and symbols that leave messages for other players.",
       "The previous list, 10 quest rewards worth the trip", "The 1-60 ROUTE, zone by zone", "CHAPTERS", "10 rewards most players walk past", "The next list comes from your comments", "Know a hidden reward we missed? Tell us in the comments.")
PT = D("pt", "10 recompensas escondidas do World of Warcraft Forever, do nível 5 ao 54, com o lugar exato de cada uma na tela: um apito que chama um lobo, uma maça de fogo dada por um ogro cozinheiro, uma espada que também é hélice, um sacerdote que desce de paraquedas e símbolos para deixar mensagens a outros jogadores.",
       "A lista anterior, 10 recompensas que valem a viagem", "A ROTA do 1 ao 60, zona por zona", "CAPÍTULOS", "10 recompensas que quase todos ignoram", "A próxima lista sai dos seus comentários", "Conhece uma recompensa escondida que faltou? Escreva nos comentários.")
RU = D("ru", "10 скрытых наград World of Warcraft Forever, с 5 по 54 уровень, с точным местом каждой на экране: свисток, который зовёт волка, огненная булава от огра-повара, меч-пропеллер, жрец на парашюте и символы, чтобы оставлять сообщения другим игрокам.",
       "Прошлый список: 10 наград, ради которых стоит ехать", "МАРШРУТ с 1 по 60 уровень, по зонам", "ЭПИЗОДЫ", "10 наград, мимо которых все проходят", "Следующий список — из ваших комментариев", "Знаете скрытую награду, которой здесь нет? Напишите в комментариях.")
ID = D("id", "10 hadiah tersembunyi di World of Warcraft Forever, dari level 5 sampai 54, lengkap dengan lokasi tepatnya di layar: peluit pemanggil serigala, gada api dari ogre juru masak, pedang yang juga baling-baling, priest yang turun dengan parasut, dan simbol untuk meninggalkan pesan bagi pemain lain.",
       "Daftar sebelumnya, 10 hadiah yang layak dikejar", "RUTE level 1-60, zona demi zona", "BAB", "10 hadiah yang dilewatkan hampir semua orang", "Daftar berikutnya dari komentar kalian", "Tahu hadiah tersembunyi lain? Tulis di komentar.")
AR = D("ar", "10 مكافآت مخفية في World of Warcraft Forever من المستوى 5 إلى 54، مع المكان الدقيق لكل واحدة على الشاشة: صافرة تستدعي ذئبًا، وصولجان ناري من غول طباخ، وسيف يعمل كمروحة، وكاهن يهبط بالمظلة، ورموز تترك بها رسائل للاعبين الآخرين.",
       "القائمة السابقة: 10 مكافآت تستحق الرحلة", "مسار المستويات من 1 إلى 60 منطقة بمنطقة", "الفصول", "10 مكافآت يتجاوزها الجميع تقريبًا", "القائمة القادمة من تعليقاتكم", "هل تعرف مكافأة مخفية أخرى؟ اكتبها في التعليقات.")
mi = lambda s: f"salida/miniatura{s}.jpg"
Y = dict(titulo="10 PREMIOS OCULTOS de WoW Forever y dónde están",
         titulos_alternativos=["WoW Forever: 10 PREMIOS OCULTOS y su lugar exacto", "10 PREMIOS de WoW Forever que casi todos se saltan"], descripcion=ES,
         etiquetas=["wow forever", "world of warcraft forever", "wow forever premios ocultos", "wow forever secretos", "wow forever misiones", "wow forever mascotas", "wow forever guia", "shawarmagedon",
                    "profundidades de roca negra", "wow classic", "wow en español", "cronicas de warcraft"],
         promocion_pagada=False, categoria=20, idioma="es", idioma_audio="es", miniatura=mi(""), subtitulos="salida/10_PREMIOS_OCULTOS_de_WoW_Forever_y_donde_estan.srt",
         idiomas={"en-US": dict(titulo="10 HIDDEN REWARDS in WoW Forever and Where", descripcion=EN, miniatura=mi("_en")),
                  "pt-BR": dict(titulo="10 PRÊMIOS OCULTOS do WoW Forever e onde estão", descripcion=PT, miniatura=mi("_pt")),
                  "ar": dict(titulo="10 مكافآت مخفية في WoW Forever وأماكنها", descripcion=AR, miniatura=mi("_ar")),
                  "id": dict(titulo="10 HADIAH TERSEMBUNYI WoW Forever dan Lokasinya", descripcion=ID, miniatura=mi("_id")),
                  "ru": dict(titulo="10 СКРЫТЫХ НАГРАД WoW Forever и где они", descripcion=RU, miniatura=mi("_ru"))})
json.dump(Y, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k, t, d in [("es", Y["titulo"], ES)] + [(k, v["titulo"], v["descripcion"]) for k, v in Y["idiomas"].items()]: print(k, len(t), len(d))
print(cap("es", "ini", "fin"))
