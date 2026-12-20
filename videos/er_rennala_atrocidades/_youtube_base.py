# -*- coding: utf-8 -*-
"""Escribe youtube.json con los CAPÍTULOS sacados de timeline.json (t0 de cada escena).  python _youtube_base.py"""
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
V = "er_rennala_atrocidades"
CAP = [("intro", {"es": "Los primeros que aceptaron lo mismo que tú", "en": "The first ones who accepted the same deal as you",
                  "pt": "Os primeiros que aceitaram o mesmo que você", "ar": "أوّل من قبلوا ما قبلتَه أنت",
                  "id": "Yang pertama menerima hal yang sama denganmu", "ru": "Первые, кто согласился на то же, что и ты"}),
       ("p5", {"es": "N.º 5 · La reina que hechizó una escuela", "en": "No. 5 · The queen who enchanted a school",
               "pt": "Nº 5 · A rainha que enfeitiçou uma escola", "ar": "رقم 5 · الملكة التي سحرت مدرسة",
               "id": "No. 5 · Ratu yang menyihir sebuah akademi", "ru": "№ 5 · Королева, околдовавшая школу"}),
       ("p4", {"es": "N.º 4 · El juramento que no acaba con la muerte", "en": "No. 4 · The oath that death doesn't end",
               "pt": "Nº 4 · O juramento que nem a morte encerra", "ar": "رقم 4 · القَسَم الذي لا ينتهي بالموت",
               "id": "No. 4 · Sumpah yang tak berakhir dengan kematian", "ru": "№ 4 · Клятва, которую не прерывает смерть"}),
       ("p3", {"es": "N.º 3 · El precio del renacer", "en": "No. 3 · The price of rebirth", "pt": "Nº 3 · O preço do renascimento",
               "ar": "رقم 3 · ثمن إعادة الولادة", "id": "No. 3 · Harga sebuah kelahiran kembali", "ru": "№ 3 · Цена перерождения"}),
       ("p2", {"es": "N.º 2 · Lápidas, o renacer", "en": "No. 2 · Gravestones, or rebirth", "pt": "Nº 2 · Lápides, ou renascer",
               "ar": "رقم 2 · شواهد قبور، أو الولادة من جديد", "id": "No. 2 · Batu nisan, atau terlahir kembali",
               "ru": "№ 2 · Надгробия или перерождение"}),
       ("p1", {"es": "N.º 1 · Los que olvidan", "en": "No. 1 · The ones who forget", "pt": "Nº 1 · Os que esquecem",
               "ar": "رقم 1 · الذين ينسون", "id": "No. 1 · Mereka yang lupa", "ru": "№ 1 · Те, кто забывает"}),
       ("cierre", {"es": "La fila", "en": "The queue", "pt": "A fila", "ar": "قائمة الانتظار", "id": "Antrean", "ru": "Очередь"}),
       ("p1b", {"es": "Lo que hay dentro del huevo", "en": "What's inside the egg", "pt": "O que há dentro do ovo",
                "ar": "ما بداخل البيضة", "id": "Apa yang ada di dalam telur", "ru": "Что внутри яйца"})]
TXT = {
    "es": dict(t="5 atrocidades de RENNALA que ignoraste al renacer", cap="CAPÍTULOS",
               d="Le llevas una Lágrima larvaria, ella abraza su huevo de ámbar y te promete renacer más hermoso, una y otra vez. "
                 "Cinco atrocidades de Rennala, Reina de la Luna Llena, en Elden Ring: la luna con la que hechizó la Academia de "
                 "Raya Lucaria, los trols que siguen de guardia después de muertos, las entrañas que le das de comer a su huevo, "
                 "las «criaturas» a las que amenaza con la tumba… y los infantes que olvidan cada vez que renacen.",
               pie="Más atrocidades de Elden Ring en el canal: Márika, Radagon, Miquella, Malenia, Ranni, Melina, Radahn, Morgott, "
                   "Mohg, Godrick, Godfrey, Rykard, Messmer, Maliketh, Midra, Bayle, el Zampaheces, el Sinluz y los lugares que "
                   "pisaste.\n\nRadio Yermo, nuestro canal hermano, cuenta los secretos de Fallout.\n\n#EldenRing #Rennala #Liurnia"),
    "en": dict(t="5 RENNALA Atrocities You Ignored When You Rebirthed", cap="CHAPTERS",
               d="You bring her a Larval Tear, she cradles her amber egg and promises you'll be born anew, fairer still, time and "
                 "time again. Five atrocities of Rennala, Queen of the Full Moon, in Elden Ring: the moon she used to bewitch the "
                 "Academy of Raya Lucaria, the trolls still on guard after death, the core you feed to her egg, the \"sweetings\" "
                 "she threatens with the grave… and the juveniles who forget every time they're reborn.",
               pie="#EldenRing #Rennala #Liurnia"),
    "pt": dict(t="5 atrocidades de RENNALA que você ignorou ao renascer", cap="CAPÍTULOS",
               d="Você leva uma Lágrima Larval, ela abraça o ovo âmbar e promete que você vai renascer mais belo, de novo e de "
                 "novo. Cinco atrocidades de Rennala, Rainha da Lua Cheia, em Elden Ring: a lua com que ela enfeitiçou a Academia "
                 "de Raya Lucaria, os trolls que seguem de guarda depois de mortos, as entranhas que você dá ao ovo, as "
                 "\"criaturas\" que ela ameaça com o túmulo… e os jovens que esquecem a cada renascimento.",
               pie="#EldenRing #Rennala #Liurnia"),
    "ar": dict(t="5 فظائع لرينالا تجاهلتَها حين وُلدتَ من جديد", cap="الفصول",
               d="تحمل إليها دمعة يرقية، فتحتضن بيضتها الكهرمانية وتعدك بأن تولد من جديد أجمل، مرة بعد مرة. خمس فظائع لرينالا، "
                 "ملكة البدر، في إلدن رينغ: القمر الذي سحرت به أكاديمية رايا لوكاريا، والترولات التي ما زالت تحرس بعد موتها، "
                 "والأحشاء التي تُطعمها لبيضتها، و«صغارها» الذين تهددهم بالقبر… والصغار الذين ينسون كلما وُلدوا من جديد.",
               pie="#EldenRing #Rennala"),
    "id": dict(t="5 Kekejaman RENNALA yang Kamu Abaikan Saat Lahir Ulang", cap="BAB",
               d="Kamu membawakan Larval Tear, ia memeluk telur ambernya dan menjanjikan kamu akan terlahir kembali lebih indah, "
                 "lagi dan lagi. Lima kekejaman Rennala, Queen of the Full Moon, di Elden Ring: bulan yang ia pakai untuk "
                 "menyihir Academy of Raya Lucaria, troll yang masih berjaga setelah mati, isi tubuh yang kamu berikan pada "
                 "telurnya, \"anak-anak\" yang ia ancam dengan kuburan… dan para cendekia muda yang lupa setiap kali terlahir kembali.",
               pie="#EldenRing #Rennala"),
    "ru": dict(t="5 злодеяний РЕННАЛЫ, которые ты не заметил", cap="ГЛАВЫ",
               d="Ты приносишь ей личиночную слезу, она обнимает своё янтарное яйцо и обещает, что ты переродишься ещё прекраснее, "
                 "снова и снова. Пять злодеяний Ренналы, королевы полной луны, в Elden Ring: луна, которой она околдовала "
                 "академию Райи Лукарии, тролли, что стоят на страже и после смерти, нутро, которым ты кормишь её яйцо, «малыши», "
                 "которым она грозит могилой… и юные учёные, что забывают всё при каждом перерождении.",
               pie="#EldenRing #Rennala"),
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
    y = dict(titulo=TXT["es"]["t"], titulos_alternativos=["5 atrocidades de RENNALA escondidas en su huevo"],
             descripcion=desc("es", t0s),
             etiquetas=["elden ring", "rennala", "reina de la luna llena", "rennala queen of the full moon", "academia de raya lucaria",
                        "liurnia", "lagrima larvaria", "renacer elden ring", "eruditos juveniles", "huevo de ambar", "blaidd",
                        "caballero trol", "atrocidades elden ring", "secretos elden ring", "lore elden ring",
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
