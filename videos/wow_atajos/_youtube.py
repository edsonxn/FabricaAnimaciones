# -*- coding: utf-8 -*-
"""Arma youtube.json (ES + en-US, pt-BR, ar, id, ru; §R70) con CAPÍTULOS del timeline.json y créditos de fuentes.json.
Correr con los clips puestos y otra vez tras el render final.   python _youtube.py"""
import json
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))
ANT, RUTA = "https://youtu.be/MNY1NqLXvKs", "https://youtu.be/Rcu_3ztFANk"
CAP = {  # id → (es, en, pt, ar, id, ru)
    "gancho": ("12 atajos que casi nadie usa", "12 shortcuts almost nobody uses", "12 atalhos que quase ninguém usa", "12 طريقًا مختصرًا لا يستخدمه أحد تقريبًا", "12 jalan pintas yang jarang dipakai", "12 коротких путей, о которых почти никто не знает"),
    "p12": ("#12 Volador frecuente", "#12 Frequent Flier", "#12 Voador Frequente", "#12 ‏Frequent Flier", "#12 Frequent Flier", "#12 Полеты со скидкой"),
    "p11": ("#11 El brujo", "#11 The warlock", "#11 O bruxo", "#11 الـWarlock", "#11 Warlock", "#11 Чернокнижник"),
    "p10": ("#10 La Garganta de Fuego sin llave", "#10 Searing Gorge without the key", "#10 Searing Gorge sem chave", "#10 ‏Searing Gorge بلا مفتاح", "#10 Searing Gorge tanpa kunci", "#10 Тлеющее ущелье без ключа"),
    "p9": ("#9 El barco de un solo sentido · Alianza", "#9 The one-way boat · Alliance", "#9 O barco de mão única · Aliança", "#9 القارب ذو الاتجاه الواحد · Alliance", "#9 Kapal satu arah · Alliance", "#9 Корабль в одну сторону · Альянс"),
    "p8": ("#8 Los Claros del Río", "#8 The Riverglades crossroads", "#8 O cruzamento de Riverglades", "#8 مفترق طرق Riverglades", "#8 Persimpangan Riverglades", "#8 Riverglades — перекрёсток четырёх зон"),
    "p7": ("#7 Llave de taller (Gnomeregan)", "#7 Workshop Key (Gnomeregan)", "#7 Chave da Oficina (Gnomeregan)", "#7 ‏Workshop Key ‏(Gnomeregan)", "#7 Workshop Key (Gnomeregan)", "#7 Ключ от мастерской (Гномреган)"),
    "p6": ("#6 Llave de Forjatiniebla", "#6 Shadowforge Key", "#6 Chave de Umbraforja", "#6 ‏Shadowforge Key", "#6 Shadowforge Key", "#6 Ключ Тенегорна"),
    "p5": ("#5 Cetro de Celebras (Maraudon)", "#5 Scepter of Celebras (Maraudon)", "#5 Cetro de Celebras (Maraudon)", "#5 ‏Scepter of Celebras ‏(Maraudon)", "#5 Scepter of Celebras (Maraudon)", "#5 Скипетр Селебраса (Мародон)"),
    "p4": ("#4 Transpondedor goblin · Horda", "#4 Goblin Transponder · Horde", "#4 Transponder Goblínico · Horda", "#4 ‏Goblin Transponder · Horde", "#4 Goblin Transponder · Horde", "#4 Гоблинский импульсный повторитель · Орда"),
    "p3": ("#3 Los teletransportes de ingeniero · nivel 55", "#3 Engineer teleports · level 55", "#3 Teleportes de engenheiro · nível 55", "#3 أجهزة النقل الهندسية · المستوى 55", "#3 Teleport insinyur · level 55", "#3 Инженерные телепорты · 55 уровень"),
    "p2": ("#2 El fantasma de las Cavernas del Túmulo", "#2 The ghost of the Barrow Deeps", "#2 O fantasma das Barrow Deeps", "#2 شبح Barrow Deeps", "#2 Hantu Barrow Deeps", "#2 Призрак Barrow Deeps"),
    "p1": ("#1 El puente de la Isla Zephras", "#1 The Zephras Isle bridge", "#1 A ponte da Ilha Zephras", "#1 جسر جزيرة Zephras", "#1 Jembatan Pulau Zephras", "#1 Мост через остров Зефрас"),
    "cierre": ("Los 12, en una pantalla", "All 12 on one screen", "Os 12 em uma tela", "الـ12 كلها على شاشة واحدة", "Semua 12 dalam satu layar", "Все 12 на одном экране"),
}
_c = open("audio/creditos_musica.txt", encoding="utf-8").read().strip() if os.path.exists("audio/creditos_musica.txt") else ""


def mmss(t): return f"{int(t) // 60}:{int(t) % 60:02d}"


def capitulos(k):
    tl = json.load(open("timeline.json", encoding="utf-8"))
    return "\n".join(f"{mmss(0 if i == 0 else e['t0'])} {CAP[e['id']][k]}" for i, e in enumerate(tl["escenas"]) if e["id"] in CAP)


def creadores():
    if not os.path.exists("fuentes.json"):
        return ""
    f = json.load(open("fuentes.json", encoding="utf-8"))
    v = [x for k, x in f.items() if not k.startswith("_") and isinstance(x, dict)]
    c = sorted({x["canal"] for x in v if x.get("canal")}, key=str.lower)
    return " · ".join(c) or " · ".join(sorted({"https://youtu.be/" + x["video"] for x in v if x.get("video")}))


T = {
 "es": ("Doce atajos de World of Warcraft Forever para dejar de cruzar medio mapa a pie: un talento que cobra la mitad por volar, una llave que te da un muerto, un fantasma que mueve espíritus, un barco que solo gira hacia un lado y una isla que une Dalaran con Mulgore. Cada uno con su lugar en pantalla y con la facción que lo puede usar.",
        "Los 10 premios ocultos: ", "La RUTA del 1 al 60, zona por zona: ", "CAPÍTULOS", "¿Cuál no conocías? ¿Y qué atajo faltó? Escríbelo: los mejores entran a la próxima lista.", "Clips de: "),
 "en": ("Twelve World of Warcraft Forever shortcuts so you can stop crossing half the map on foot: a talent that halves your flight costs, a key handed out by a dead dwarf, a ghost that moves spirits, a boat that only turns one way, and an island that links Dalaran with Mulgore. Each one with its location on screen and the faction that can use it. Narrated in Spanish and English (pick your audio track).",
        "10 hidden rewards: ", "The 1-60 ROUTE, zone by zone: ", "CHAPTERS", "Which one was new to you, and which one did we miss? Tell us in the comments.", "Clips by: "),
 "pt": ("Doze atalhos do World of Warcraft Forever para você parar de atravessar meio mapa a pé: um talento que corta pela metade o preço do voo, uma chave entregue por um anão morto, um fantasma que transporta espíritos, um barco que só gira para um lado e uma ilha que liga Dalaran a Mulgore. Cada um com o lugar na tela e a facção que pode usar. Narrado em espanhol.",
        "10 prêmios ocultos: ", "A ROTA do 1 ao 60, zona por zona: ", "CAPÍTULOS", "Qual você não conhecia? E qual faltou? Escreva nos comentários. Obrigado, Brasil!", "Clipes de: "),
 "ar": ("اثنا عشر طريقًا مختصرًا في World of Warcraft Forever كي لا تعبر نصف الخريطة سيرًا: موهبة تخفض سعر الطيران إلى النصف، ومفتاح يعطيك إياه قزم ميت، وشبح ينقل الأرواح، وقارب يدور في اتجاه واحد فقط، وجزيرة تصل Dalaran بـ Mulgore. لكل طريق موقعه على الشاشة والفصيل الذي يستطيع استخدامه. السرد بالإسبانية.",
        "10 مكافآت مخفية: ", "المسار من 1 إلى 60 منطقة بمنطقة: ", "الفصول", "أيها لم تكن تعرفه؟ وأي طريق نسيناه؟ اكتبه في التعليقات.", "لقطات من: "),
 "id": ("Dua belas jalan pintas World of Warcraft Forever supaya kamu tidak perlu menyeberangi setengah peta dengan jalan kaki: talenta yang memotong setengah biaya terbang, kunci dari kurcaci yang sudah mati, hantu yang memindahkan arwah, kapal yang hanya berputar satu arah, dan pulau yang menghubungkan Dalaran dengan Mulgore. Lengkap dengan lokasi di layar dan faksi yang bisa memakainya. Narasi bahasa Spanyol.",
        "10 hadiah tersembunyi: ", "RUTE 1-60, zona demi zona: ", "BAB", "Mana yang belum kamu tahu? Jalan pintas apa yang terlewat? Tulis di komentar.", "Klip dari: "),
 "ru": ("Двенадцать коротких путей в World of Warcraft Forever, чтобы не идти пешком через полкарты: талант, который вдвое снижает цену перелётов, ключ от мёртвого дворфа, призрак, который перемещает духов, корабль, который ходит только в одну сторону, и остров, соединяющий Даларан с Мулгором. У каждого — место на экране и фракция, которой он доступен. Озвучка на испанском.",
        "10 скрытых наград: ", "МАРШРУТ 1-60 по зонам: ", "ЭПИЗОДЫ", "О каком вы не знали? И какой мы пропустили? Напишите в комментариях.", "Клипы: "),
}
TIT = {"es": "12 ATAJOS de WoW Forever que te ahorran HORAS", "en": "12 SHORTCUTS in WoW Forever That Save HOURS", "pt": "12 ATALHOS do WoW Forever que poupam HORAS",
       "ar": "12 طريقًا مختصرًا في WoW Forever يوفر الساعات", "id": "12 JALAN PINTAS WoW Forever yang Hemat BERJAM-JAM", "ru": "12 КОРОТКИХ ПУТЕЙ в WoW Forever: экономия ЧАСОВ"}


def desc(l, k):
    a, x, r, c, z, g = T[l]; cr = creadores()
    p = [a, x + ANT + "\n" + r + RUTA, c + "\n" + capitulos(k), z]
    if l == "es" and _c:
        p.append(_c)
    if cr:
        p.append(g + cr)
    return "\n\n".join(p + ["#WoWForever #WorldofWarcraft #WoWClassic"])


Y = {"titulo": TIT["es"], "titulos_alternativos": ["WoW Forever: 12 ATAJOS que casi nadie usa", "12 ATAJOS de WoW Forever para no caminar"], "descripcion": desc("es", 0),
     "etiquetas": ["wow forever", "world of warcraft forever", "wow forever atajos", "wow forever trucos", "wow forever guia", "isla zephras", "llave de forjatiniebla", "cetro de celebras",
                   "transpondedor goblin", "claros del rio wow", "wow classic", "wow en español", "cronicas de warcraft"],
     "promocion_pagada": False, "categoria": 20, "idioma": "es", "idioma_audio": "es", "miniatura": "salida/miniatura.jpg", "subtitulos": "salida/12_ATAJOS_de_WoW_Forever_que_te_ahorran_HORAS.srt",
     "idiomas": {c: {"titulo": TIT[l], "descripcion": desc(l, k), "miniatura": f"salida/miniatura_{l}.jpg"} for k, (l, c) in enumerate((("en", "en-US"), ("pt", "pt-BR"), ("ar", "ar"), ("id", "id"), ("ru", "ru")), 1)}}
json.dump(Y, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k, v in [("es", Y)] + list(Y["idiomas"].items()):
    print(k, len(v["titulo"]), "car. ·", len(v["descripcion"].encode("utf-8")), "bytes")
