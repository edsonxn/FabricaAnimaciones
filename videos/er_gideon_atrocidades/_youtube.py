# -*- coding: utf-8 -*-
"""Arma youtube.json (ES + en-US, pt-BR, ar, id, ru) con CAPÍTULOS de timeline.json; correrlo otra vez tras el render (créditos de fuentes.json).
python _youtube.py"""
import json
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))
CAP = {  # escena → (es, en, pt, ar, id, ru)
    "intro": ("Lo que dijo cuando ya te ibas", "What he said as you were leaving", "O que ele disse quando você já ia embora", "ما قاله وأنت تغادر", "Ucapannya saat kamu sudah pergi", "Что он сказал, когда ты уже уходил"),
    "p5": ("N.º 5 · El refugio que dejó arder", "No. 5 · The refuge he let burn", "Nº 5 · O refúgio que ele deixou queimar", "رقم 5 · الملاذ الذي تركه يحترق", "No. 5 · Tempat aman yang ia biarkan terbakar", "№ 5 · Убежище, которому он дал сгореть"),
    "p4": ("N.º 4 · La hija que escogió por ingenua", "No. 4 · The daughter he picked for her innocence", "Nº 4 · A filha escolhida por ser ingênua", "رقم 4 · الابنة التي اختارها لسذاجتها", "No. 4 · Putri yang dipilih karena polos", "№ 4 · Дочь, выбранная за наивность"),
    "p3": ("N.º 3 · El veneno para esa misma hija", "No. 3 · The poison meant for that same daughter", "Nº 3 · O veneno para essa mesma filha", "رقم 3 · السم المعدّ للابنة نفسها", "No. 3 · Racun untuk putri yang sama", "№ 3 · Яд для той же дочери"),
    "p2": ("N.º 2 · Estaba todo roto, y te mandó a arreglarlo", "No. 2 · It was all broken, and he sent you anyway", "Nº 2 · Estava tudo quebrado, e ele te mandou consertar", "رقم 2 · كان كل شيء محطمًا وأرسلك لإصلاحه", "No. 2 · Semuanya sudah rusak, tapi kamu tetap disuruh", "№ 2 · Всё было сломано, а он послал тебя чинить"),
    "cierre": ("La fila", "The queue", "A fila", "قائمة الانتظار", "Antrean", "Очередь"),
    "p1": ("N.º 1 · Miquella, el que nadie encontraba", "No. 1 · Miquella, the one nobody could find", "Nº 1 · Miquella, que ninguém encontrava", "رقم 1 · ميكيلا الذي لم يجده أحد", "No. 1 · Miquella yang tak pernah ditemukan", "№ 1 · Микелла, которого никто не мог найти"),
}
INTRO = (
    "Le contaste dónde estaba Miquella, te pagó y te fuiste tan tranquilo. Cinco atrocidades de Sir Gideon Ofnir, el Omnisciente, en Elden Ring: el refugio que dejó arder, la hija que escogió por ingenua, la poción que Seluvis quería darle, los Dos Dedos que ya estaban rotos… y lo que dijo de Miquella cuando ya tenías tu premio. En las cinco le hiciste de espía. Y también lo que Gideon NO hizo.",
    "You told him where Miquella was, he paid you, and you walked away. Five atrocities of Sir Gideon Ofnir, the All-Knowing, in Elden Ring: the refuge he let burn, the daughter he picked for her innocence, the potion Seluvis had for her, the Two Fingers that were already broken… and what he said about Miquella once you had your reward. In all five, you were his spy. And also what Gideon did NOT do. Narrated in Spanish and English (pick your audio track).",
    "Você contou a ele onde estava Miquella, recebeu o pagamento e foi embora tranquilo. Cinco atrocidades de Sir Gideon Ofnir, o Onisciente, em Elden Ring: o refúgio que ele deixou queimar, a filha escolhida por ser ingênua, a poção que Seluvis queria dar a ela, os Dois Dedos que já estavam quebrados… e o que ele disse de Miquella depois de te pagar. Nas cinco você foi o espião dele. E também o que Gideon NÃO fez. Narrado em espanhol.",
    "أخبرتَه بمكان ميكيلا فدفع لك ومضيتَ مطمئنًا. خمس فظائع للسير غيديون أوفنير العليم في إلدن رينغ: الملاذ الذي تركه يحترق، والابنة التي اختارها لسذاجتها، والجرعة التي أراد سيلوفيس أن تشربها، والإصبعان اللذان كانا محطمَين أصلًا… وما قاله عن ميكيلا بعد أن أخذتَ مكافأتك. في الخمس كلها كنتَ جاسوسه. وأيضًا ما لم يفعله غيديون. السرد بالإسبانية.",
    "Kamu memberi tahu di mana Miquella berada, ia membayarmu, dan kamu pergi dengan tenang. Lima kekejaman Sir Gideon Ofnir, Sang Mahatahu, di Elden Ring: tempat aman yang ia biarkan terbakar, putri yang dipilih karena polos, ramuan Seluvis untuk sang putri, Dua Jari yang ternyata sudah rusak… dan ucapannya tentang Miquella setelah kamu mendapat hadiah. Di kelimanya kamu jadi mata-matanya. Dan juga yang TIDAK dilakukan Gideon. Narasi bahasa Spanyol.",
    "Ты рассказал ему, где Микелла, получил плату и спокойно ушёл. Пять злодеяний сэра Гидеона Офнира, Всеведущего, в Elden Ring: убежище, которому он дал сгореть, дочь, выбранная за наивность, зелье, которое Селувис приготовил для неё, Два Пальца, давно уже сломанные… и что он сказал о Микелле, когда ты уже получил награду. Во всех пяти ты был его шпионом. А ещё — чего Гидеон НЕ делал. Озвучка на испанском.")
TIT = ("5 atrocidades de GIDEON en las que fuiste su ESPÍA", "5 GIDEON Atrocities Where You Were His SPY", "5 atrocidades de GIDEON em que você foi o ESPIÃO", "5 فظائع لغيديون كنتَ فيها جاسوسه", "5 Kekejaman GIDEON: Kamu MATA-MATANYA", "5 злодеяний ГИДЕОНА, где ты был его ШПИОНОМ")
LISTA = ("CAPÍTULOS", "CHAPTERS", "CAPÍTULOS", "الفصول", "BAB", "ГЛАВЫ")


def capitulos(k):
    tl = json.load(open("timeline.json", encoding="utf-8"))
    return "\n".join(f"{int(t) // 60}:{int(t) % 60:02d} {CAP[e['id']][k]}" for i, e in enumerate(tl["escenas"]) if e["id"] in CAP for t in [0 if i == 0 else e["t0"]])


def creadores():
    if not os.path.exists("fuentes.json"):
        return ""
    v = [x for q, x in json.load(open("fuentes.json", encoding="utf-8")).items() if not q.startswith("_") and isinstance(x, dict)]
    return " · ".join(sorted({x["canal"] for x in v if x.get("canal")}, key=str.lower))[:1200]


def desc(k):
    p = [INTRO[k], LISTA[k] + "\n" + capitulos(k)]
    if k == 0:
        p += ["Más atrocidades de Elden Ring en el canal: Fia, Sellen, Rennala, el Zampaheces, Bayle, el Sinluz, Melina, Ranni, Radahn, Márika, Radagon, Miquella, Malenia, Morgott, Mohg, Godrick, Godfrey, Rykard, Messmer, Maliketh y Midra.",
              "Crónicas de Tamriel, nuestro canal hermano, cuenta los secretos de Skyrim."]
        if creadores():
            p.append("Gameplay de: " + creadores() + ". Gracias a todos los creadores.")
    return "\n\n".join(p + ["#EldenRing #Gideon #Miquella"])


Y = {"titulo": TIT[0], "titulos_alternativos": ["5 atrocidades de Gideon: tú fuiste su ESPÍA"], "descripcion": desc(0),
     "etiquetas": ["elden ring", "gideon elden ring", "gideon ofnir", "sir gideon el omnisciente", "nepheli loux", "seluvis", "pocion de seluvis", "miquella", "ensha", "mesa redonda", "dos dedos",
                   "atrocidades elden ring", "secretos elden ring", "lore elden ring", "elden ring lore español", "elden ring en español", "runa caida"],
     "categoria": 20, "idioma": "es", "idioma_audio": "es", "miniatura": "salida/miniatura.jpg", "subtitulos": "salida/er_gideon_atrocidades.srt",
     "miniaturas_ab": ["salida/miniatura.jpg", "salida/miniatura_B.jpg", "salida/miniatura_C.jpg"],
     "idiomas": {c: {"titulo": TIT[k], "descripcion": desc(k), "miniatura": f"salida/miniatura_{c[:2]}.jpg"} for k, c in enumerate(("en-US", "pt-BR", "ar", "id", "ru"), 1)}}
json.dump(Y, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k, v in [("es", Y)] + list(Y["idiomas"].items()):
    print(k, len(v["titulo"]), "car. ·", len(v["descripcion"].encode("utf-8")), "bytes")
print(capitulos(0))
