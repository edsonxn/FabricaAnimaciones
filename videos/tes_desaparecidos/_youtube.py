# -*- coding: utf-8 -*-
"""Arma youtube.json (ES + en-US, pt-BR, ar, id; §R70) con CAPÍTULOS del timeline.json y créditos de fuentes.json.
Correr tras colocar los últimos clips y otra vez tras el render final.   python _youtube.py"""
import json
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))
YERMO = "https://www.youtube.com/channel/UClZr07HzwBSQbMgOvdSej_w"
UESP = "https://en.uesp.net/wiki/Skyrim:"
FUENTES = ["Haming", "Varona_Nelas", "Sapphire_(person)", "Lynly_Star-Sung", "Gratian_Caerellius", "Bandit_Leader", "Selveni_Nethri", "Torkild", "Isabelle_Rolaine",
           "Derkeethus", "Angeline_Morrard", "Firir", "Valdr", "Wyndelius_Gatharian", "Leifnarr"]

CAP = {  # id de escena → (es, en, pt, ar, id)
    'intro': ('15 desaparecidos que nunca fuiste a buscar', '15 missing people you never looked for', '15 desaparecidos que você nunca procurou', '15 مفقودًا لم تبحث عنهم قط', '15 orang hilang yang tak pernah kamu cari', '15 пропавших, которых вы не искали'),
    'p15': ('#15 Leifnarr', '#15 Leifnarr', '#15 Leifnarr', '#15 Leifnarr', '#15 Leifnarr', '#15 Leifnarr'),
    'p14': ('#14 Wyndelio', '#14 Wyndelius', '#14 Wyndelius', '#14 Wyndelius', '#14 Wyndelius', '#14 Wyndelius'),
    'p13': ('#13 Los cazadores de Valdr', "#13 Valdr's hunters", '#13 Os caçadores de Valdr', '#13 صيادو Valdr', '#13 Para pemburu Valdr', '#13 Охотники Вальдра'),
    'p12': ('#12 Firir', '#12 Firir', '#12 Firir', '#12 Firir', '#12 Firir', '#12 Firir'),
    'p11': ('#11 Fura Morrard', '#11 Fura Morrard', '#11 Fura Morrard', '#11 Fura Morrard', '#11 Fura Morrard', '#11 Fura Morrard'),
    'p10': ('#10 Derkeeto', '#10 Derkeethus', '#10 Derkeethus', '#10 Derkeethus', '#10 Derkeethus', '#10 Derkeethus'),
    'p9': ('#9 Isabelle Rolaine', '#9 Isabelle Rolaine', '#9 Isabelle Rolaine', '#9 Isabelle Rolaine', '#9 Isabelle Rolaine', '#9 Isabelle Rolaine'),
    'p8': ('#8 Torkild', '#8 Torkild', '#8 Torkild', '#8 Torkild', '#8 Torkild', '#8 Torkild'),
    'p7': ('#7 Savela', '#7 Savela', '#7 Savela', '#7 Savela', '#7 Savela', '#7 Savela'),
    'p6': ('#6 Fjola', '#6 Fjola', '#6 Fjola', '#6 Fjola', '#6 Fjola', '#6 Fjola'),
    'p5': ('#5 Graciano Cerelio', '#5 Gratian Caerellius', '#5 Gratian Caerellius', '#5 Gratian Caerellius', '#5 Gratian Caerellius', '#5 Gratian Caerellius'),
    'p4': ('#4 Svidi', '#4 Svidi', '#4 Svidi', '#4 Svidi', '#4 Svidi', '#4 Svidi'),
    'campana': ('Una pausa corta', 'A short break', 'Uma pausa curta', 'استراحة قصيرة', 'Jeda sebentar', 'Короткая пауза'),
    'p3': ('#3 El padre de Zafiro', "#3 Sapphire's father", '#3 O pai de Sapphire', '#3 والد Sapphire', '#3 Ayah Sapphire', '#3 Отец Сапфир'),
    'p2': ('#2 Varona Nelas', '#2 Varona Nelas', '#2 Varona Nelas', '#2 Varona Nelas', '#2 Varona Nelas', '#2 Varona Nelas'),
    'p1': ('#1 El niño de Helgen', '#1 The boy from Helgen', '#1 O menino de Helgen', '#1 صبي Helgen', '#1 Anak dari Helgen', '#1 Мальчик из Хелгена'),
    'cierre': ('El tablero con los 15 (para captura)', 'All 15 on one board (screenshot it)', 'Os 15 em um quadro (tire um print)', 'الخمسة عشر في لوحة واحدة', 'Semua 15 dalam satu papan (screenshot saja)', 'Все 15 на одной доске (сделайте скриншот)'),
}


def mmss(t):
    t = int(t)
    return f"{t // 60}:{t % 60:02d}"


def capitulos(k):
    tl = json.load(open("timeline.json", encoding="utf-8"))
    return "\n".join(f"{mmss(0 if i == 0 else e['t0'])} {CAP[e['id']][k]}" for i, e in enumerate(tl["escenas"]) if e["id"] in CAP)


def creadores():
    if not os.path.exists("fuentes.json"):
        return []
    f = json.load(open("fuentes.json", encoding="utf-8"))
    return sorted({v["canal"] for k, v in f.items() if not k.startswith("_") and isinstance(v, dict) and v.get("canal")},
                  key=str.lower)


GRACIAS = ("Gracias a @OrlandoGonzalez-xr6hb, @jaguar7mx964, @GabrielVelez-un6of, @CosmicAngel26 y @Lobb0Alpha por comentar; y a "
           "@kiki1174, @tecnowaifu5840 y @gabiale6693 por las críticas, que también leemos.")

ES = dict(
    intro="En la primera escena de Skyrim, un niño ve pasar tu carreta de presos. Minutos después llega el dragón. Ese niño sigue vivo, y en "
          "todos estos años nunca fuiste a buscarlo. Estos son 15 desaparecidos de Skyrim: gente con nombre, con familia y con alguien que "
          "todavía pregunta por ellos. Dónde está cada uno, qué le pasó y qué cambia si lo encuentras. Uno era el fantasma, otra era la "
          "jefa de sus secuestradores, y hay una mujer que se muere porque la saludaste.",
    cierre="¿A cuál de los quince vas a ir a buscar hoy? Déjalo en los comentarios: leemos todos, uno por uno.",
    promo=f"¿Creías que solo Fallout era así? Nuestro canal hermano RADIO YERMO es todo Fallout → {YERMO}",
    cap="CAPÍTULOS", fue="FUENTES:", mus="MÚSICA: banda sonora oficial de The Elder Scrolls V: Skyrim (Jeremy Soule).",
    gp="GAMEPLAY DE: ", gp2=". Gracias a todos los creadores.")
EN = dict(
    intro="In the very first scene of Skyrim, a boy watches your prisoner cart roll by. Minutes later, the dragon arrives. That boy is still "
          "alive, and in all these years you never went looking for him. These are 15 missing people in Skyrim: names, families, and someone "
          "who still asks about them. Where each one is, what happened, and what changes if you find them. One of them was the ghost, another "
          "was the boss of her own kidnappers, and one woman dies because you said hello.",
    cierre="Which of the fifteen are you going to look for today? Narrated in Spanish and English (pick your audio track); every comment gets read.",
    promo=f"Thought only Fallout did this? Our sister channel RADIO YERMO is all Fallout (in Spanish) → {YERMO}",
    cap="CHAPTERS", fue="SOURCES:", mus="MUSIC: official soundtrack of The Elder Scrolls V: Skyrim (Jeremy Soule).",
    gp="GAMEPLAY BY: ", gp2=". Thanks to every creator.")
PT = dict(
    intro="Na primeira cena de Skyrim, um menino vê passar a sua carroça de presos. Minutos depois, chega o dragão. Esse menino continua vivo, "
          "e em todos esses anos você nunca foi procurá-lo. Estes são 15 desaparecidos de Skyrim: gente com nome, com família e com alguém "
          "que ainda pergunta por eles. Onde está cada um, o que aconteceu e o que muda se você o encontrar. Um deles era o fantasma, outra "
          "era a chefe dos próprios sequestradores, e há uma mulher que morre porque você disse oi.",
    cierre="Qual dos quinze você vai procurar hoje? Narrado em espanhol; lemos todos os comentários. Obrigado, Brasil!",
    promo=f"Achava que só Fallout era assim? Nosso canal irmão RADIO YERMO é todo Fallout (em espanhol) → {YERMO}",
    cap="CAPÍTULOS", fue="FONTES:", mus="MÚSICA: trilha sonora oficial de The Elder Scrolls V: Skyrim (Jeremy Soule).",
    gp="GAMEPLAY DE: ", gp2=". Obrigado a todos os criadores.")
AR = dict(
    intro="في أول مشهد من Skyrim يشاهد صبي عربة السجناء التي تحملك. بعد دقائق يصل التنين. ذلك الصبي ما زال حيًا، وطوال هذه السنوات لم تذهب "
          "للبحث عنه. هؤلاء 15 مفقودًا في Skyrim: أشخاص لهم أسماء وعائلات وهناك من لا يزال يسأل عنهم. أين كل واحد منهم، وماذا حدث له، وما "
          "الذي يتغير إن وجدته. أحدهم كان هو الشبح، وأخرى كانت زعيمة خاطفيها، وامرأة تموت لأنك ألقيت عليها التحية.",
    cierre="عمّن من الخمسة عشر ستبحث اليوم؟ السرد باللغة الإسبانية؛ نقرأ كل التعليقات.",
    promo=f"ظننت أن Fallout وحدها هكذا؟ قناتنا الشقيقة RADIO YERMO كلها عن Fallout (بالإسبانية) ← {YERMO}",
    cap="الفصول", fue="المصادر:", mus="الموسيقى: الموسيقى الرسمية للعبة The Elder Scrolls V: Skyrim (جيريمي سول).",
    gp="لقطات اللعب من: ", gp2=". شكرًا لكل صنّاع المحتوى.")
IN = dict(
    intro="Di adegan pertama Skyrim, seorang anak melihat gerobak tahananmu lewat. Beberapa menit kemudian, naga datang. Anak itu masih hidup, "
          "dan selama bertahun-tahun kamu tak pernah mencarinya. Inilah 15 orang hilang di Skyrim: punya nama, punya keluarga, dan masih ada "
          "yang menanyakan mereka. Di mana masing-masing berada, apa yang terjadi, dan apa yang berubah kalau kamu menemukannya. Satu ternyata "
          "hantunya sendiri, satu lagi bos para penculiknya, dan ada wanita yang mati karena kamu menyapanya.",
    cierre="Siapa dari lima belas ini yang akan kamu cari hari ini? Narasi dalam bahasa Spanyol; semua komentar kami baca.",
    promo=f"Kira cuma Fallout yang begini? Kanal saudara kami RADIO YERMO khusus Fallout (bahasa Spanyol) → {YERMO}",
    cap="BAB", fue="SUMBER:", mus="MUSIK: soundtrack resmi The Elder Scrolls V: Skyrim (Jeremy Soule).",
    gp="GAMEPLAY DARI: ", gp2=". Terima kasih kepada semua kreator.")

RU = dict(
    intro="В самой первой сцене Skyrim мальчик смотрит, как мимо проезжает ваша телега с пленниками. Через несколько минут прилетает дракон. "
          "Этот мальчик жив, и за все эти годы вы ни разу не пошли его искать. Перед вами 15 пропавших жителей Skyrim: у каждого есть имя, "
          "семья и тот, кто до сих пор о нём спрашивает. Где они, что случилось и что изменится, если вы их найдёте.",
    cierre="Кого из пятнадцати вы пойдёте искать сегодня? Озвучка на испанском и английском; мы читаем все комментарии.",
    promo=f"Думали, так бывает только в Fallout? Наш второй канал RADIO YERMO весь о Fallout (на испанском) → {YERMO}",
    cap="ГЛАВЫ", fue="ИСТОЧНИКИ:", mus="МУЗЫКА: официальный саундтрек The Elder Scrolls V: Skyrim (Jeremy Soule).",
    gp="Игровые клипы: ", gp2=". Спасибо всем авторам.")


def desc(T, k, fuentes, gracias=None):
    partes = [T["intro"]]
    if gracias:
        partes.append(gracias)
    partes += [T["cap"] + "\n" + capitulos(k), T["cierre"], T["promo"],
               T["fue"] + "\n" + "\n".join(UESP + f for f in fuentes), T["mus"]]
    cr = creadores()
    if cr:
        partes.append(T["gp"] + " · ".join(cr) + T["gp2"])
    partes.append("#skyrim #elderscrolls #skyrimtips")
    return "\n\n".join(partes)


def recorta(T, k, gracias=None):
    """< 5 000 bytes: si no cabe, quita fuentes del final hasta que quepa."""
    f = list(FUENTES)
    while len(desc(T, k, f, gracias).encode("utf-8")) > 4500 and len(f) > 6:
        f = f[:-1]
    return desc(T, k, f, gracias)


Y = {
    "titulo": "15 DESAPARECIDOS de Skyrim que NUNCA fuiste a buscar",
    "titulos_alternativos": ["Skyrim: 15 DESAPARECIDOS que NUNCA buscaste", "15 PERDIDOS de Skyrim que todavía te esperan"],
    "descripcion": recorta(ES, 0, GRACIAS),
    "etiquetas": ["skyrim desaparecidos", "skyrim secretos", "skyrim niño de helgen", "skyrim haming", "skyrim misiones ocultas", "skyrim derkeeto",
                  "skyrim personajes", "skyrim historias", "skyrim solstheim", "skyrim varona nelas", "skyrim en español", "elder scrolls",
                  "cronicas de tamriel"],
    "categoria": 20, "idioma": "es", "idioma_audio": "es",
    "miniatura": "salida/miniatura.jpg", "subtitulos": "salida/tes_desaparecidos.srt", "monetizado": True,
    "idiomas": {
        "en-US": {"titulo": "15 MISSING People in Skyrim you NEVER looked for", "descripcion": recorta(EN, 1), "miniatura": "salida/miniatura_en.jpg"},
        "pt-BR": {"titulo": "15 DESAPARECIDOS de Skyrim que você NUNCA procurou", "descripcion": recorta(PT, 2), "miniatura": "salida/miniatura_pt.jpg"},
        "ar": {"titulo": "15 مفقودًا في Skyrim لم تبحث عنهم قط", "descripcion": recorta(AR, 3), "miniatura": "salida/miniatura_ar.jpg"},
        "id": {"titulo": "15 ORANG HILANG di Skyrim yang tak pernah kamu cari", "descripcion": recorta(IN, 4), "miniatura": "salida/miniatura_id.jpg"},
        "ru": {"titulo": "15 ПРОПАВШИХ в Skyrim, которых вы НЕ ИСКАЛИ", "descripcion": recorta(RU, 5), "miniatura": "salida/miniatura_ru.jpg"},
    },
}
json.dump(Y, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k, v in [("es", Y)] + list(Y["idiomas"].items()):
    print(k, len(v["titulo"]), "car. título ·", len(v["descripcion"].encode("utf-8")), "bytes desc.")
