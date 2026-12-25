# -*- coding: utf-8 -*-
"""Escribe youtube.json con los CAPÍTULOS sacados de timeline.json (t0 de cada escena).  python _youtube_base.py"""
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
V = "er_sellen_atrocidades"
CAP = [("intro", {"es": "La cabeza que llevas puesta", "en": "The head you're wearing", "pt": "A cabeça que você está usando",
                  "ar": "الرأس الذي ترتديه", "id": "Kepala yang kamu pakai", "ru": "Голова, которую ты носишь"}),
       ("p5", {"es": "N.º 5 · Lo que no te contó", "en": "No. 5 · What she didn't tell you", "pt": "Nº 5 · O que ela não contou",
               "ar": "رقم 5 · ما لم تخبرك به", "id": "No. 5 · Yang tidak ia ceritakan", "ru": "№ 5 · О чём она умолчала"}),
       ("p4", {"es": "N.º 4 · El cuerpo de otra persona", "en": "No. 4 · Someone else's body", "pt": "Nº 4 · O corpo de outra pessoa",
               "ar": "رقم 4 · جسد شخص آخر", "id": "No. 4 · Tubuh milik orang lain", "ru": "№ 4 · Чужое тело"}),
       ("p3", {"es": "N.º 3 · Los maestros que se volvieron material", "en": "No. 3 · The masters who became material",
               "pt": "Nº 3 · Os mestres que viraram material", "ar": "رقم 3 · المعلمون الذين صاروا مادة",
               "id": "No. 3 · Para guru yang jadi bahan", "ru": "№ 3 · Учителя, ставшие материалом"}),
       ("p2", {"es": "N.º 2 · El único que venía a pararla", "en": "No. 2 · The only one who came to stop her",
               "pt": "Nº 2 · O único que veio detê-la", "ar": "رقم 2 · الوحيد الذي جاء ليوقفها",
               "id": "No. 2 · Satu-satunya yang datang menghentikannya", "ru": "№ 2 · Единственный, кто пришёл её остановить"}),
       ("p1", {"es": "N.º 1 · La escuela", "en": "No. 1 · The school", "pt": "Nº 1 · A escola", "ar": "رقم 1 · المدرسة",
               "id": "No. 1 · Sekolah itu", "ru": "№ 1 · Школа"}),
       ("cierre", {"es": "La fila", "en": "The queue", "pt": "A fila", "ar": "قائمة الانتظار", "id": "Antrean", "ru": "Очередь"}),
       ("p1c", {"es": "Vuelve a entrar en la biblioteca", "en": "Walk back into the library", "pt": "Volte a entrar na biblioteca",
                "ar": "عُد إلى المكتبة", "id": "Masuklah lagi ke perpustakaan", "ru": "Вернись в библиотеку"})]
TXT = {
    "es": dict(t="5 atrocidades de SELLEN, la maestra que ELEGISTE", cap="CAPÍTULOS",
               d="Te enseñó tu primera hechicería, te habló con cariño y te pidió un favor. Cinco atrocidades de la hechicera Sellen en "
                 "Elden Ring: la acusación que solo te cuenta Thops, el cuerpo en el que la metiste, sus maestros Azur y Lusat, "
                 "Jerren, el único que venía a pararla… y las bolas de cabezas que explican por qué la echaron de la Academia de "
                 "Raya Lucaria. En las cinco apareces tú.",
               pie="Más atrocidades de Elden Ring en el canal: Rennala, el Zampaheces, Bayle, el Sinluz, Melina, Ranni, Radahn, "
                   "Márika, Radagon, Miquella, Malenia, Morgott, Mohg, Godrick, Godfrey, Rykard, Messmer, Maliketh y Midra.\n\n"
                   "Crónicas de Tamriel, nuestro canal hermano, cuenta los secretos de Skyrim.\n\n#EldenRing #Sellen #RayaLucaria"),
    "en": dict(t="5 SELLEN Atrocities: the Teacher YOU Chose", cap="CHAPTERS",
               d="She taught you your first sorcery, spoke to you kindly and asked for a favor. Five atrocities of Sorceress Sellen in "
                 "Elden Ring: the accusation only Thops tells you about, the body you put her in, her masters Azur and Lusat, "
                 "Jerren, the only one who came to stop her… and the balls of heads that explain why the Academy of Raya Lucaria "
                 "cast her out. You're in all five.",
               pie="#EldenRing #Sellen #RayaLucaria"),
    "pt": dict(t="5 atrocidades de SELLEN, a mestra que VOCÊ escolheu", cap="CAPÍTULOS",
               d="Ela ensinou sua primeira feitiçaria, falou com carinho e pediu um favor. Cinco atrocidades da feiticeira Sellen em "
                 "Elden Ring: a acusação que só Thops conta, o corpo em que você a colocou, seus mestres Azur e Lusat, Jerren, o "
                 "único que veio detê-la… e as bolas de cabeças que explicam por que ela foi expulsa da Academia de Raya Lucaria. "
                 "Você aparece nas cinco.",
               pie="#EldenRing #Sellen #RayaLucaria"),
    "ar": dict(t="5 فظائع لسيلين، المعلمة التي اخترتَها أنت", cap="الفصول",
               d="علّمتك أول تعويذة، وحدّثتك بلطف، ثم طلبت منك خدمة. خمس فظائع للساحرة سيلين في إلدن رينغ: التهمة التي لا يخبرك بها "
                 "إلا ثوبس، والجسد الذي وضعتَها فيه، ومعلّماها أزور ولوسات، وجيرين، الوحيد الذي جاء ليوقفها… وكرات الرؤوس التي "
                 "تفسّر لماذا طُردت من أكاديمية رايا لوكاريا. أنت حاضر في الخمس كلها.",
               pie="#EldenRing #Sellen"),
    "id": dict(t="5 Kekejaman SELLEN, Guru yang KAMU Pilih", cap="BAB",
               d="Ia mengajarimu sihir pertamamu, bicara dengan lembut, lalu meminta bantuan. Lima kekejaman Sorceress Sellen di Elden "
                 "Ring: tuduhan yang hanya diceritakan Thops, tubuh tempat kamu menaruhnya, gurunya Azur dan Lusat, Jerren, "
                 "satu-satunya yang datang menghentikannya… dan bola-bola kepala yang menjelaskan mengapa ia diusir dari Academy of "
                 "Raya Lucaria. Kamu ada di kelimanya.",
               pie="#EldenRing #Sellen"),
    "ru": dict(t="5 злодеяний СЕЛЛЕН, которую ты выбрал сам", cap="ГЛАВЫ",
               d="Она научила тебя первому колдовству, говорила с тобой ласково и попросила об услуге. Пять злодеяний чародейки Селлен "
                 "в Elden Ring: обвинение, о котором рассказывает только Топс, тело, в которое ты её поместил, её учителя Азур и "
                 "Лусат, Джеррен — единственный, кто пришёл её остановить… и шары из голов, объясняющие, почему её изгнали из "
                 "академии Райи Лукарии. Ты есть во всех пяти.",
               pie="#EldenRing #Sellen"),
}
LOC = {"en": "en-US", "pt": "pt-BR", "ar": "ar", "id": "id", "ru": "ru"}


def mmss(t):
    t = int(t)
    return f"{t // 60}:{t % 60:02d}"


def desc(l, t0s):
    caps = "\n".join(f"{mmss(0 if i == 0 else t0s[e])} {n[l]}" for i, (e, n) in enumerate(CAP))
    x = TXT[l]
    return f"{x['d']}\n\n{x['cap']}\n{caps}\n\n{x['pie']}"


def main():
    tl = json.load(open(os.path.join(AQUI, "timeline.json"), encoding="utf-8"))
    t0s = {e["id"]: float(e["t0"]) for e in tl["escenas"]}
    y = dict(titulo=TXT["es"]["t"], titulos_alternativos=["5 atrocidades de Sellen que TÚ hiciste posibles"],
             descripcion=desc("es", t0s),
             etiquetas=["elden ring", "sellen", "hechicera sellen", "sorceress sellen", "mision de sellen", "sellen elden ring",
                        "azur y lusat", "maestro lusat", "jerren", "thops", "academia de raya lucaria", "bruja tallada",
                        "talisman de amalgama de magos", "atrocidades elden ring", "secretos elden ring", "lore elden ring",
                        "elden ring lore español", "elden ring en español", "runa caida"],
             categoria=20, idioma="es", idioma_audio="es", miniatura="salida/miniatura.jpg", subtitulos=f"salida/{V}.srt",
             miniaturas_ab=["salida/miniatura.jpg", "salida/miniatura_B.jpg"],
             idiomas={LOC[l]: dict(titulo=TXT[l]["t"], descripcion=desc(l, t0s), miniatura=f"salida/miniatura_{l}.jpg")
                      for l in LOC})
    json.dump(y, open(os.path.join(AQUI, "youtube.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for l in ["es"] + list(LOC):
        print(l, len(TXT[l]["t"]), TXT[l]["t"])


if __name__ == "__main__":
    main()
