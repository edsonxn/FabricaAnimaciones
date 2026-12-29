# -*- coding: utf-8 -*-
"""Escribe youtube.json con los CAPÍTULOS sacados de timeline.json (t0 de cada escena).  python _youtube_base.py"""
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
V = "er_fia_atrocidades"
CAP = [("intro", {"es": "Lo que te dijo al oído", "en": "What she whispered to you", "pt": "O que ela disse no seu ouvido",
                  "ar": "ما همست به في أذنك", "id": "Bisikannya di telingamu", "ru": "Что она шепнула тебе"}),
       ("p5", {"es": "N.º 5 · El abrazo que te cobró", "en": "No. 5 · The hug that charged you", "pt": "Nº 5 · O abraço que cobrou de você",
               "ar": "رقم 5 · العناق الذي كلّفك", "id": "No. 5 · Pelukan yang menagihmu", "ru": "№ 5 · Объятие, за которое ты заплатил"}),
       ("p4", {"es": "N.º 4 · Los que la abrazaron antes que tú", "en": "No. 4 · The ones she held before you",
               "pt": "Nº 4 · Os que a abraçaram antes de você", "ar": "رقم 4 · من عانقوها قبلك",
               "id": "No. 4 · Mereka yang memeluknya sebelum kamu", "ru": "№ 4 · Те, кого она обняла до тебя"}),
       ("p3", {"es": "N.º 3 · La daga que entregaste tú", "en": "No. 3 · The dagger you delivered", "pt": "Nº 3 · A adaga que você entregou",
               "ar": "رقم 3 · الخنجر الذي سلّمتَه أنت", "id": "No. 3 · Belati yang kamu antarkan", "ru": "№ 3 · Кинжал, который передал ты"}),
       ("p2", {"es": "N.º 2 · El amigo al que mataste en un sueño", "en": "No. 2 · The friend you killed in a dream",
               "pt": "Nº 2 · O amigo que você matou em um sonho", "ar": "رقم 2 · الصديق الذي قتلتَه في حلم",
               "id": "No. 2 · Sahabat yang kamu bunuh dalam mimpi", "ru": "№ 2 · Друг, которого ты убил во сне"}),
       ("p1", {"es": "N.º 1 · La criatura", "en": "No. 1 · The child", "pt": "Nº 1 · A criatura", "ar": "رقم 1 · المولود",
               "id": "No. 1 · Sang anak", "ru": "№ 1 · Дитя"}),
       ("cierre", {"es": "La fila", "en": "The queue", "pt": "A fila", "ar": "قائمة الانتظار", "id": "Antrean", "ru": "Очередь"}),
       ("p1c", {"es": "Para qué quería tu calor", "en": "Why she wanted your warmth", "pt": "Para que ela queria o seu calor",
                "ar": "لماذا أرادت دفئك", "id": "Untuk apa ia menginginkan kehangatanmu", "ru": "Зачем ей было твоё тепло"})]
TXT = {
    "es": dict(t="5 atrocidades de FIA que ABRAZASTE sin saberlo", cap="CAPÍTULOS",
               d="Te pidió permiso para abrazarte y tú dijiste que sí. Cinco atrocidades de Fia, la Consorte de los Finados, en Elden "
                 "Ring: la bendición que te baja la vida sin decírtelo, los campeones que la abrazaron antes que tú, la daga que "
                 "llevaste hasta D, el dragón Fortissax dentro del sueño… y lo que hizo con tu calor. En las cinco apareces tú. Y "
                 "también lo que Fia NO hizo.",
               pie="Más atrocidades de Elden Ring en el canal: Sellen, Rennala, el Zampaheces, Bayle, el Sinluz, Melina, Ranni, "
                   "Radahn, Márika, Radagon, Miquella, Malenia, Morgott, Mohg, Godrick, Godfrey, Rykard, Messmer, Maliketh y Midra.\n\n"
                   "Crónicas de Tamriel, nuestro canal hermano, cuenta los secretos de Skyrim.\n\n#EldenRing #Fia #Godwyn"),
    "en": dict(t="5 FIA Atrocities You HUGGED Without Knowing", cap="CHAPTERS",
               d="She asked to hold you, and you said yes. Five atrocities of Fia, the Deathbed Companion, in Elden Ring: the blessing "
                 "that lowers your health without telling you, the champions she held before you, the dagger you carried to D, "
                 "Lichdragon Fortissax inside the dream… and what she did with your warmth. You're in all five. And also what Fia "
                 "did NOT do.",
               pie="#EldenRing #Fia #Godwyn"),
    "pt": dict(t="5 atrocidades de FIA que você ABRAÇOU sem saber", cap="CAPÍTULOS",
               d="Ela pediu para te abraçar e você disse que sim. Cinco atrocidades de Fia em Elden Ring: a bênção que diminui sua vida "
                 "sem avisar, os campeões que ela abraçou antes de você, a adaga que você levou até D, o dragão Fortissax dentro do "
                 "sonho… e o que ela fez com o seu calor. Você aparece nas cinco. E também o que Fia NÃO fez.",
               pie="#EldenRing #Fia #Godwyn"),
    "ar": dict(t="5 فظائع لفيا عانقتَها دون أن تدري", cap="الفصول",
               d="طلبت أن تعانقك فقلتَ نعم. خمس فظائع لفيا في إلدن رينغ: البركة التي تُنقص حياتك دون أن تخبرك، والأبطال الذين عانقتهم "
                 "قبلك، والخنجر الذي حملتَه إلى D، والتنين فورتيساكس داخل الحلم… وما الذي فعلته بدفئك. أنت حاضر في الخمس كلها. "
                 "وأيضًا ما لم تفعله فيا.",
               pie="#EldenRing #Fia"),
    "id": dict(t="5 Kekejaman FIA yang KAMU PELUK Tanpa Sadar", cap="BAB",
               d="Ia meminta izin untuk memelukmu, dan kamu bilang ya. Lima kekejaman Fia di Elden Ring: berkah yang mengurangi HP-mu "
                 "tanpa memberi tahu, para juara yang ia peluk sebelum kamu, belati yang kamu antarkan ke D, naga Fortissax di dalam "
                 "mimpi… dan apa yang ia lakukan dengan kehangatanmu. Kamu ada di kelimanya. Dan juga yang TIDAK dilakukan Fia.",
               pie="#EldenRing #Fia"),
    "ru": dict(t="5 злодеяний ФИИ, которую ты ОБНЯЛ, не зная", cap="ГЛАВЫ",
               d="Она попросила обнять тебя, и ты согласился. Пять злодеяний Фии в Elden Ring: благословение, которое молча снижает твоё "
                 "здоровье, чемпионы, которых она обнимала до тебя, кинжал, который ты отнёс D, дракон Фортиссакс внутри сна… и что она "
                 "сделала с твоим теплом. Ты есть во всех пяти. А ещё — чего Фия НЕ делала.",
               pie="#EldenRing #Fia"),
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
    y = dict(titulo=TXT["es"]["t"], titulos_alternativos=["5 atrocidades de Fia: lo que hizo con tu CALOR"],
             descripcion=desc("es", t0s),
             etiquetas=["elden ring", "fia elden ring", "fia", "mision de fia", "consorte de los finados", "deathbed companion", "fia abrazo",
                        "bendicion del baldaquino", "d cazador de los muertos", "rogier", "fortissax", "godwyn", "daga desgastada",
                        "principe de la muerte", "atrocidades elden ring", "secretos elden ring", "lore elden ring",
                        "elden ring lore español", "elden ring en español", "runa caida"],
             categoria=20, idioma="es", idioma_audio="es", miniatura="salida/miniatura.jpg", subtitulos=f"salida/{V}.srt",
             miniaturas_ab=["salida/miniatura.jpg", "salida/miniatura_B.jpg", "salida/miniatura_C.jpg"],
             idiomas={LOC[l]: dict(titulo=TXT[l]["t"], descripcion=desc(l, t0s), miniatura=f"salida/miniatura_{l}.jpg")
                      for l in LOC})
    json.dump(y, open(os.path.join(AQUI, "youtube.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for l in ["es"] + list(LOC):
        print(l, len(TXT[l]["t"]), TXT[l]["t"])


if __name__ == "__main__":
    main()
