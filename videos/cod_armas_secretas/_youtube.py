# -*- coding: utf-8 -*-
"""Arma youtube.json (ES + en, en-US, pt-BR, ar, id, ru; §R70) con CAPÍTULOS del timeline.json y créditos de fuentes.json.
Correr con los clips puestos y otra vez tras el render final.   python _youtube.py"""
import json
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))
PROH, PERT = "https://youtu.be/Vt3DPRDCxMg", "https://youtu.be/rx8hj-RmKG8"
N = lambda n, es, en, pt, ar, id_, ru: tuple(f"#{n} {x}" for x in (es, en, pt, ar, id_, ru))
CAP = {
    "intro": ("La máquina que se tragó a una mujer", "The machine that swallowed a woman", "A máquina que engoliu uma mulher", "الآلة التي ابتلعت امرأة", "Mesin yang menelan seorang wanita", "Машина, проглотившая женщину"),
    "p20": N(20, "La advertencia de la Thundergun", "The Thundergun warning", "O aviso da Thundergun", "تحذير Thundergun", "Peringatan di Thundergun", "Предупреждение на Thundergun"),
    "p19": N(19, "La pistola que te insulta", "The pistol that insults you", "A pistola que te insulta", "المسدس الذي يشتمك", "Pistol yang menghinamu", "Пистолет, который вас оскорбляет"),
    "p18": N(18, "El mono que grita", "The screaming monkey", "O macaco que grita", "القرد الذي يصرخ", "Monyet yang menjerit", "Кричащая обезьяна"),
    "p17": N(17, "Lo que de verdad es la Wave Gun", "What the Wave Gun really is", "O que a Wave Gun é de verdade", "حقيقة Wave Gun", "Wujud asli Wave Gun", "Чем на самом деле является Wave Gun"),
    "p16": N(16, "La frase borrada de la Jet Gun", "The Jet Gun's deleted line", "A frase apagada da Jet Gun", "عبارة Jet Gun المحذوفة", "Kalimat Jet Gun yang dihapus", "Удалённая фраза Jet Gun"),
    "p15": N(15, "La mordida de Kimat", "Kimat's Bite", "A mordida de Kimat", "عضة Kimat", "Gigitan Kimat", "Укус Кимата"),
    "p14": N(14, "El hombre que siempre vuelve", "The man who always comes back", "O homem que sempre volta", "الرجل الذي يعود دائمًا", "Pria yang selalu kembali", "Человек, который всегда возвращается"),
    "p13": N(13, "Las escopetas de la cocinera", "The cook's shotguns", "As escopetas da cozinheira", "بندقيتا الطاهية", "Senapan sang juru masak", "Дробовики кухарки"),
    "p12": N(12, "La bomba que no era una bomba", "The bomb that wasn't a bomb", "A bomba que não era bomba", "القنبلة التي لم تكن قنبلة", "Bom yang bukan bom", "Бомба, которая не бомба"),
    "p11": N(11, "El rifle con nombre de hiena", "The rifle named after a hyena", "O rifle com nome de hiena", "البندقية التي تحمل اسم الضبع", "Senapan bernama hyena", "Винтовка с именем гиены"),
    "p10": N(10, "La firma en la Wunderwaffe", "The signature on the Wunderwaffe", "A assinatura na Wunderwaffe", "التوقيع على Wunderwaffe", "Tanda tangan di Wunderwaffe", "Подпись на Wunderwaffe"),
    "p09": N(9, "La voz de la radio", "The voice on the radio", "A voz do rádio", "صوت المذياع", "Suara di radio", "Голос из радио"),
    "p08": N(8, "La mejora que nunca te dieron", "The upgrade you never got", "A melhoria que nunca te deram", "الترقية التي لم تحصل عليها", "Upgrade yang tak pernah diberikan", "Улучшение, которого вам не дали"),
    "p07": N(7, "El arma que está viva", "The weapon that is alive", "A arma que está viva", "السلاح الحي", "Senjata yang hidup", "Живое оружие"),
    "p06": N(6, "El cuarto de armas de Five", "The weapons room in Five", "A sala de armas de Five", "غرفة الأسلحة في Five", "Ruang senjata di Five", "Оружейная комната в Five"),
    "p05": N(5, "El nombre de la Baby Gun", "The Baby Gun's name", "O nome da Baby Gun", "اسم Baby Gun", "Nama Baby Gun", "Имя Baby Gun"),
    "p04": N(4, "Lo que está escrito en la KT-4", "What is written on the KT-4", "O que está escrito na KT-4", "ما كُتب على KT-4", "Tulisan di KT-4", "Что написано на KT-4"),
    "p03": N(3, "La Ray Gun que nadie pidió", "The Ray Gun nobody asked for", "A Ray Gun que ninguém pediu", "‏Ray Gun التي لم يطلبها أحد", "Ray Gun yang tak diminta siapa pun", "Ray Gun, которую никто не просил"),
    "p02": N(2, "La canción completa del Pack-a-Punch", "The full Pack-a-Punch song", "A música completa do Pack-a-Punch", "أغنية Pack-a-Punch الكاملة", "Lagu lengkap Pack-a-Punch", "Полная песня Pack-a-Punch"),
    "p01": N(1, "Lo que Jeb metió en la máquina", "What Jeb put in the machine", "O que Jeb colocou na máquina", "ما وضعه Jeb في الآلة", "Yang dimasukkan Jeb ke mesin", "Что Джеб положил в машину"),
    "cierre": ("Expediente cerrado", "Case closed", "Caso encerrado", "أُغلق الملف", "Kasus ditutup", "Дело закрыто"),
}


def mmss(t): return f"{int(t) // 60}:{int(t) % 60:02d}"


def capitulos(k):
    tl = json.load(open("timeline.json", encoding="utf-8"))
    return "\n".join(f"{mmss(0 if i == 0 else e['t0'])} {CAP[e['id']][k]}" for i, e in enumerate(tl["escenas"]) if e["id"] in CAP)


def creadores():
    if not os.path.exists("fuentes.json"):
        return ""
    f = json.load(open("fuentes.json", encoding="utf-8")); v = [x for k, x in f.items() if not k.startswith("_") and isinstance(x, dict)]
    c = sorted({x["canal"] for x in v if x.get("canal")}, key=str.lower)
    return " · ".join(c + sorted({"https://youtu.be/" + x["video"] for x in v if x.get("video") and not x.get("canal")}))


T = {
 "es": ("El Pack-a-Punch se tragó a una mujer, y tú ya la conociste. Los 20 secretos que llevan encima las armas de los Zombies de Call of Duty: la advertencia de cuento infantil en la Thundergun, la pistola que te insulta con números, el mono que grita en el horno, la Wave Gun que en realidad es un microondas, la escopeta con nombre de cocinera, el nombre de la Baby Gun leído como coordenadas y la frase escrita en la KT-4 que habla de algo real.",
        "El Expediente 141 va por los 2000. Si te gustó, suscríbete y deja tu número en los comentarios.", "Los 20 lugares PROHIBIDOS de los Zombies: ", "Los 20 secretos más PERTURBADORES de los Zombies: ", "CAPÍTULOS", "¿Qué arma te sorprendió más? Los mejores comentarios salen en el siguiente expediente.",
        "FUENTES:\nWiki de Call of Duty (Thundergun, M1911, Monkey Bomb, Wave Gun, Jet Gun, Staff of Lightning, V-R11, HS-10, Gersh Device, Scavenger, Wunderwaffe DG-2, PM63, Sliquifier, Death of Orion, Five, 31-79 JGb215, KT-4, Ray Gun, Pack-a-Punch) — https://callofduty.fandom.com\nFotos históricas: Mary Mallon y Unidad 731, Wikimedia Commons; Orión, Uranometria de Johann Bayer.\nAudio y gameplay del juego: Treyarch / Activision.",
        "MÚSICA: bandas sonoras oficiales de Call of Duty Zombies (Kevin Sherwood, Brian Tuey, Treyarch).", "GAMEPLAY DE: "),
 "en": ("The Pack-a-Punch swallowed a woman, and you have already met her. 20 secrets hidden in the weapons of Call of Duty Zombies: the fairy-tale warning painted on the Thundergun, the pistol that insults you in numbers, the monkey that screams in the furnace, the Wave Gun that is really a microwave, the Baby Gun's name read as coordinates, and the line on the KT-4 that refers to something real. Narrated in Spanish and English (pick your audio track).",
        "", "The 20 FORBIDDEN places: ", "The 20 most DISTURBING secrets: ", "CHAPTERS", "Which weapon surprised you the most?", "Source: Call of Duty Wiki. Game audio and footage: Treyarch / Activision. Historical photos: Wikimedia Commons.", "", "GAMEPLAY BY: "),
 "pt": ("O Pack-a-Punch engoliu uma mulher, e você já a conheceu. Os 20 segredos escondidos nas armas dos Zombies de Call of Duty: o aviso de conto infantil na Thundergun, a pistola que te insulta com números, o macaco que grita no forno, a Wave Gun que na verdade é um micro-ondas, o nome da Baby Gun lido como coordenadas e a frase na KT-4 que fala de algo real. Narrado em espanhol.",
        "", "Os 20 lugares PROIBIDOS: ", "Os 20 segredos mais PERTURBADORES: ", "CAPÍTULOS", "Qual arma mais te surpreendeu? Obrigado, Brasil!", "Fonte: Call of Duty Wiki. Áudio e imagens do jogo: Treyarch / Activision. Fotos históricas: Wikimedia Commons.", "", "GAMEPLAY DE: "),
 "ar": ("ابتلعت آلة Pack-a-Punch امرأة، وأنت قابلتها من قبل. 20 سرًا مخفيًا في أسلحة زومبي Call of Duty: تحذير من قصة أطفال على Thundergun، ومسدس يشتمك بالأرقام، وقرد يصرخ داخل الفرن، وWave Gun التي هي في الحقيقة ميكروويف، واسم Baby Gun الذي يُقرأ كإحداثيات، وجملة على KT-4 تتحدث عن شيء حقيقي. السرد بالإسبانية.",
        "", "20 مكانًا محظورًا: ", "أكثر 20 سرًا إزعاجًا: ", "الفصول", "أي سلاح فاجأك أكثر؟", "المصدر: Call of Duty Wiki. الصوت واللقطات: Treyarch / Activision. الصور التاريخية: Wikimedia Commons.", "", "لقطات اللعب من: "),
 "id": ("Pack-a-Punch pernah menelan seorang wanita, dan kamu sudah pernah bertemu dengannya. 20 rahasia di senjata Zombies Call of Duty: peringatan dari dongeng anak di Thundergun, pistol yang menghinamu lewat angka, monyet yang menjerit di tungku, Wave Gun yang sebenarnya microwave, nama Baby Gun yang dibaca sebagai koordinat, dan tulisan di KT-4 tentang sesuatu yang nyata. Narasi bahasa Spanyol.",
        "", "20 tempat TERLARANG: ", "20 rahasia paling MENGGANGGU: ", "BAB", "Senjata mana yang paling mengejutkanmu?", "Sumber: Call of Duty Wiki. Audio dan gameplay: Treyarch / Activision. Foto sejarah: Wikimedia Commons.", "", "GAMEPLAY DARI: "),
 "ru": ("Pack-a-Punch проглотил женщину, и вы с ней уже встречались. 20 секретов оружия в Зомби Call of Duty: предупреждение из детской сказки на Thundergun, пистолет, который оскорбляет вас цифрами, обезьяна, кричащая в печи, Wave Gun, которая на самом деле микроволновка, имя Baby Gun, прочитанное как координаты, и надпись на KT-4 о том, что было на самом деле. Озвучка на испанском.",
        "", "20 ЗАПРЕТНЫХ мест: ", "20 самых ЖУТКИХ секретов: ", "ЭПИЗОДЫ", "Какое оружие удивило вас больше всего?", "Источник: Call of Duty Wiki. Звук и кадры игры: Treyarch / Activision. Исторические фото: Wikimedia Commons.", "", "ГЕЙМПЛЕЙ: "),
}
TIT = {"es": "Los 20 secretos de las ARMAS de los Zombies de CoD", "en": "20 Secrets Hidden in Call of Duty Zombies WEAPONS", "pt": "Os 20 segredos das ARMAS dos Zombies de CoD",
       "ar": "20 سرًا في أسلحة زومبي Call of Duty", "id": "20 Rahasia SENJATA di Zombies Call of Duty", "ru": "20 секретов ОРУЖИЯ в Зомби Call of Duty"}


def desc(l, k):
    a, s, x, y, c, z, f, m, g = T[l]; cr = creadores()
    p = [a, s, x + PROH + "\n" + y + PERT, c + "\n" + capitulos(k), z, f, m]
    if cr:
        while len((g + cr).encode()) > 1500:
            cr = cr.rsplit(" · ", 1)[0]
        p.append(g + cr)
    return "\n\n".join([q for q in p if q] + ["#callofduty #zombies #eastereggs"])


ID = [("en", "en", 1), ("en-US", "en", 1), ("pt-BR", "pt", 2), ("ar", "ar", 3), ("id", "id", 4), ("ru", "ru", 5)]
Y = {"titulo": TIT["es"], "titulos_alternativos": ["20 secretos de las ARMAS de los Zombies de CoD", "Zombies de CoD: 20 secretos que tus ARMAS escondían"], "descripcion": desc("es", 0),
     "etiquetas": ["call of duty zombies", "zombies cod", "armas zombies", "pack a punch", "ray gun", "thundergun", "wunderwaffe", "secretos zombies", "der riese", "tag der toten", "kt-4", "call of duty en español", "expediente 141"],
     "categoria": 20, "idioma": "es", "idioma_audio": "es", "miniatura": "salida/miniatura.jpg", "subtitulos": "salida/Los_20_secretos_de_las_ARMAS_de_los_Zombies_de_CoD.srt",
     "idiomas": {c: {"titulo": TIT[l], "descripcion": desc(l, k), "miniatura": f"salida/miniatura_{l}.jpg"} for c, l, k in ID}}
json.dump(Y, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k, v in [("es", Y)] + list(Y["idiomas"].items()):
    print(k, len(v["titulo"]), "car. ·", len(v["descripcion"].encode("utf-8")), "bytes")
