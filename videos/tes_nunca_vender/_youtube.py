# -*- coding: utf-8 -*-
"""Arma youtube.json (6 idiomas) con los capítulos tomados de timeline.json. Correr desde esta carpeta después de `tiempo`, y otra vez con CREDITOS lleno."""
import json, os
CREDITOS = []      # canales de los clips usados: se llena al cerrar los clips
ORDEN = ["intro"] + [f"p{n}" for n in range(20, 3, -1)] + ["campana", "p3", "p2", "p1", "cierre"]
N = {  # (intro, puestos 20..1, pausa, cierre)
 "es": ("20 objetos que nunca debes vender", ["La escoba", "El libro estropeado", "Las pieles de oso", "El pico mellado", "Los dientes de espectro del hielo", "El hacha de cazador furtivo", "El colmillo de mamut", "Las sales de fuego", "Los guanteletes de Mano Férrea", "Raíz de nirn, belladama y campanilla de la muerte", "La garra de dragón de coral", "El corazón de daedra", "El corazón de piedra", "La túnica thalmor con capucha", "El antiguo pico nórdico", "El hueso y la escama de dragón", "Los modelos de perfección", "La raíz de jarrin", "El colgante del Imperio Oriental", "El Pergamino antiguo"], "Una pausa corta", "¿Cuál ya vendiste?"),
 "en-US": ("20 items you should never sell", ["Broom", "Ruined Book", "Bear Pelts", "Notched Pickaxe", "Ice Wraith Teeth", "Poacher's Axe", "Mammoth Tusk", "Fire Salts", "Ironhand Gauntlets", "Nirnroot, Nightshade and Deathbell", "Coral Dragon Claw", "Daedra Heart", "Heart Stone", "Hooded Thalmor Robes", "Ancient Nordic Pickaxe", "Dragon Bone and Dragon Scales", "The Paragons", "Jarrin Root", "East Empire Pendant", "Elder Scroll"], "A short break", "Which one did you already sell?"),
 "pt-BR": ("20 itens que você nunca deve vender", ["A vassoura", "O livro arruinado", "As peles de urso", "A picareta entalhada", "Os dentes de espectro do gelo", "O machado de caçador furtivo", "A presa de mamute", "Os sais de fogo", "As manoplas de Ironhand", "Raiz de nirn, beladona e sino-da-morte", "A garra de dragão de coral", "O coração de daedra", "A pedra do coração", "O manto thalmor com capuz", "A antiga picareta nórdica", "O osso e a escama de dragão", "Os Paragons", "A raiz de jarrin", "O pingente do Império do Oriente", "O Elder Scroll"], "Uma pausa curta", "Qual você já vendeu?"),
 "id": ("20 barang yang jangan pernah dijual", ["Sapu (Broom)", "Buku rusak (Ruined Book)", "Kulit beruang (Bear Pelt)", "Notched Pickaxe", "Ice Wraith Teeth", "Poacher's Axe", "Gading mamut (Mammoth Tusk)", "Fire Salts", "Ironhand Gauntlets", "Nirnroot, Nightshade, dan Deathbell", "Coral Dragon Claw", "Daedra Heart", "Heart Stone", "Jubah Thalmor bertudung", "Ancient Nordic Pickaxe", "Tulang dan sisik naga", "Paragon", "Jarrin Root", "East Empire Pendant", "Elder Scroll"], "Jeda sebentar", "Mana yang sudah kamu jual?"),
 "ru": ("20 предметов, которые нельзя продавать", ["Метла", "Испорченная книга", "Медвежьи шкуры", "Зазубренная кирка", "Зубы ледяного привидения", "Топор браконьера", "Бивень мамонта", "Огненная соль", "Рукавицы Железной Руки", "Корень нирна, паслён и колокольчик смерти", "Коралловый драконий коготь", "Сердце даэдра", "Сердечный камень", "Одеяние талморца с капюшоном", "Древняя нордская кирка", "Кости и чешуя дракона", "Парагоны", "Корень джаррина", "Подвеска Восточной Имперской компании", "Древний свиток"], "Короткая пауза", "Что вы уже продали?"),
 "ar": ("20 غرضًا لا تبعها أبدًا", ["المكنسة", "الكتاب التالف", "فراء الدببة", "Notched Pickaxe", "أسنان Ice Wraith", "فأس الصياد الخفي", "ناب الماموث", "أملاح النار", "قفازات Ironhand", "Nirnroot وNightshade وDeathbell", "مخلب التنين المرجاني", "قلب الديدرا", "Heart Stone", "رداء Thalmor بغطاء الرأس", "المعول النوردي القديم", "عظام التنين وحراشفه", "أحجار Paragon", "جذر Jarrin", "قلادة East Empire", "مخطوطة Elder Scroll"], "استراحة قصيرة", "أيها بعت بالفعل؟"),
}
T = {"es": "20 OBJETOS de Skyrim que NUNCA debes vender", "en-US": "20 Skyrim ITEMS you should NEVER sell", "pt-BR": "20 ITENS de Skyrim que você NUNCA deve vender", "id": "20 BARANG Skyrim yang JANGAN pernah dijual", "ru": "20 ПРЕДМЕТОВ Skyrim, которые НЕЛЬЗЯ продавать", "ar": "20 غرضًا في Skyrim لا تبعها أبدًا"}
ABRE = {
 "es": "Vuelves de una mazmorra cargado, abres la tienda y vendes todo lo que no conoces. Ese día se fueron la llave de un portal, el veneno de un emperador y un disfraz para colarte entre tus enemigos. Estos son 20 objetos de Skyrim que nunca debes vender, y quién los estaba esperando: dónde se consigue cada uno, para qué sirve de verdad y qué pierdes si lo cambias por monedas.",
 "en-US": "You come back from a dungeon overloaded, open the shop, and sell everything you don't recognize. That day you sold the key to a portal, an emperor's poison, and a disguise to walk among your enemies. These are 20 Skyrim items you should never sell, and who was waiting for them: where to find each one, what it really does, and what you lose when you trade it for gold.",
 "pt-BR": "Você volta de uma masmorra carregado, abre a loja e vende tudo o que não conhece. Naquele dia foram embora a chave de um portal, o veneno de um imperador e um disfarce para andar entre os inimigos. Estes são 20 itens de Skyrim que você nunca deve vender, e quem estava esperando por eles: onde achar cada um, para que serve de verdade e o que você perde ao trocá-lo por ouro.",
 "id": "Kamu pulang dari dungeon penuh barang, membuka toko, lalu menjual semua yang tidak kamu kenal. Hari itu kamu menjual kunci sebuah portal, racun untuk seorang kaisar, dan penyamaran untuk berjalan di antara musuh. Inilah 20 barang Skyrim yang jangan pernah dijual, dan siapa yang menunggunya: di mana menemukannya, apa gunanya, dan apa yang hilang jika ditukar dengan emas.",
 "ru": "Вы возвращаетесь из подземелья с полной сумкой, открываете лавку и продаёте всё незнакомое. В тот день вы продали ключ от портала, яд для императора и маскировку, чтобы ходить среди врагов. Вот 20 предметов Skyrim, которые нельзя продавать, и те, кто их ждал: где найти каждый, зачем он нужен и что вы теряете, меняя его на золото.",
 "ar": "تعود من الزنزانة محمّلًا، تفتح المتجر وتبيع كل ما لا تعرفه. في ذلك اليوم بعت مفتاح بوابة، وسمّ إمبراطور، وتنكّرًا يتيح لك السير بين أعدائك. هذه 20 غرضًا في Skyrim لا تبعها أبدًا، ومن كان ينتظرها: أين تجد كل واحد، وما فائدته الحقيقية، وماذا تخسر حين تستبدله بالذهب.",
}
CAP = {"es": "CAPÍTULOS", "en-US": "CHAPTERS", "pt-BR": "CAPÍTULOS", "id": "BAB", "ru": "ГЛАВЫ", "ar": "الفصول"}
CIERRA = {
 "es": "¿Cuál de los veinte ya vendiste? Pon el número en los comentarios: los leemos todos.\n\n¿También juegas Fallout? Nuestro canal hermano RADIO YERMO",
 "en-US": "Which of the twenty have you already sold? Drop the number below. Narrated in Spanish and English: pick your audio track.\n\nAlso into Fallout? Our sister channel RADIO YERMO (in Spanish)",
 "pt-BR": "Qual dos vinte você já vendeu? Deixe o número nos comentários.\n\nTambém joga Fallout? Nosso canal irmão RADIO YERMO (em espanhol)",
 "id": "Dari dua puluh barang ini, mana yang sudah kamu jual? Tulis nomornya di komentar.\n\nSuka Fallout juga? Kanal saudara kami RADIO YERMO (bahasa Spanyol)",
 "ru": "Что из двадцати вы уже продали? Напишите номер в комментариях.\n\nИграете и в Fallout? Наш родственный канал RADIO YERMO (на испанском)",
 "ar": "أيّ من العشرين بعت بالفعل؟ اكتب رقمه في التعليقات.\n\nهل تلعب Fallout أيضًا؟ قناتنا الشقيقة RADIO YERMO (بالإسبانية)",
}
GRACIAS = "Gracias a @PequenoCuento, @yohualfey9085, @hectorgamer2130, @elgatitodelfinal y @maximilianoroldan3654 por comentar; y a @MafiaxXx94, @juliet.guzman y @alesan251 por las críticas, que también leemos."
MUS = {"es": "MÚSICA: banda sonora oficial de The Elder Scrolls V: Skyrim (Jeremy Soule).", "otros": "MUSIC: official soundtrack of The Elder Scrolls V: Skyrim (Jeremy Soule)."}


def tiempos():
    t = {e["id"]: e["frases"][0]["t0"] for e in json.load(open("timeline.json", encoding="utf8"))["escenas"]}
    t["intro"] = 0
    return [t[e] for e in ORDEN]


def texto(l, ts):
    ini, p, pausa, fin = N[l]
    nom = [ini] + [f"#{20 - i} {x}" for i, x in enumerate(p[:17])] + [pausa] + [f"#{3 - i} {x}" for i, x in enumerate(p[17:])] + [fin]
    assert len(nom) == len(ORDEN), (l, len(nom))
    caps = "\n".join(f"{int(t) // 60}:{int(t) % 60:02d} {n}" for t, n in zip(ts, nom))
    b = [ABRE[l]] + ([GRACIAS] if l == "es" else []) + [f"{CAP[l]}\n{caps}", CIERRA[l] + " → https://www.youtube.com/channel/UClZr07HzwBSQbMgOvdSej_w", MUS["es" if l == "es" else "otros"]]
    if CREDITOS: b.append("GAMEPLAY: " + " · ".join(sorted(CREDITOS, key=str.lower)))
    return "\n\n".join(b + ["#skyrim #elderscrolls #skyrimtips"])


if __name__ == "__main__":
    ts = tiempos() if os.path.exists("timeline.json") else [60 * i for i in range(len(ORDEN))]
    m = json.load(open("../tes_desaparecidos/youtube.json", encoding="utf8"))
    for l, x in T.items(): assert len(x) <= 60, l
    j = {**m, "subtitulos": "salida/tes_nunca_vender.srt", "titulo": T["es"], "titulos_alternativos": ["20 cosas de Skyrim que NUNCA debes vender", "Vendiste esto en Skyrim y te ARREPENTIRÁS"], "descripcion": texto("es", ts),
         "etiquetas": ["skyrim objetos que nunca debes vender", "skyrim nunca vender", "skyrim objetos raros", "skyrim secretos", "skyrim trucos", "skyrim corazon de daedra", "skyrim raiz de jarrin", "skyrim pergamino antiguo", "skyrim solstheim", "skyrim en español", "elder scrolls", "cronicas de tamriel"],
         "idiomas": {l: {"titulo": T[l], "descripcion": texto(l, ts), "miniatura": f"salida/miniatura_{l.split('-')[0]}.jpg"} for l in T if l != "es"}}
    json.dump(j, open("youtube.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
    print("youtube.json", "con tiempos reales" if os.path.exists("timeline.json") else "con tiempos DE MENTIRA (falta timeline)", {l: len(texto(l, ts)) for l in N}, "créditos", len(CREDITOS))
