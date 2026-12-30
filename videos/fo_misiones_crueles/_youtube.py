# Arma youtube.json: capítulos desde timeline.json (inicio de cada escena) y créditos desde fuentes.json.
# Correr tras `tiempo` y otra vez tras bajar/revisar los clips (los créditos cambian).
import json, os
D = os.path.dirname(os.path.abspath(__file__))
V = os.path.basename(D)
TAMRIEL = "https://www.youtube.com/channel/UCWeCfdm8py6dYKHq7HwUIXw"

CAP = {  # escena -> (es, en, pt, ar, id, ru); misiones con su nombre oficial: español e inglés
    'intro': ('La anciana de Novac', 'The old lady near Novac', 'A velhinha de Novac', 'عجوز نوفاك', 'Nenek di dekat Novac', 'Старушка у Новака'),
    'p15': ('15 · Vuela conmigo', '15 · Come Fly With Me',  '15 · Come Fly With Me',  '15 · Come Fly With Me',  '15 · Come Fly With Me',  '15 · Come Fly With Me',),
    'p14': ('14 · Blues Hard Luck', '14 · Hard Luck Blues',  '14 · Hard Luck Blues',  '14 · Hard Luck Blues',  '14 · Hard Luck Blues',  '14 · Hard Luck Blues',),
    'p13': ("13 · Nothin' But a Hound Dog", "13 · Nothin' But a Hound Dog",  "13 · Nothin' But a Hound Dog",  "13 · Nothin' But a Hound Dog",  "13 · Nothin' But a Hound Dog",  "13 · Nothin' But a Hound Dog",),
    'p12': ('12 · Pheeble Will', '12 · Pheeble Will',  '12 · Pheeble Will',  '12 · Pheeble Will',  '12 · Pheeble Will',  '12 · Pheeble Will',),
    'p11': ('11 · Un asunto de familia', '11 · A Family Affair',  '11 · A Family Affair',  '11 · A Family Affair',  '11 · A Family Affair',  '11 · A Family Affair',),
    'p10': ('10 · Señales mezcladas', '10 · Mixed Signals',  '10 · Mixed Signals',  '10 · Mixed Signals',  '10 · Mixed Signals',  '10 · Mixed Signals',),
    'p9': ('9 · Left My Heart', '9 · Left My Heart',  '9 · Left My Heart',  '9 · Left My Heart',  '9 · Left My Heart',  '9 · Left My Heart',),
    'p8': ('8 · Lazos de sangre', '8 · Blood Ties',  '8 · Blood Ties',  '8 · Blood Ties',  '8 · Blood Ties',  '8 · Blood Ties',),
    'p7': ('7 · El final de Fallout 1', '7 · The ending of Fallout 1', '7 · O final de Fallout 1', '7 · نهاية Fallout 1', '7 · Akhir Fallout 1', '7 · Финал Fallout 1'),
    'p6': ('6 · Chapita en un pajar', '6 · Cappy in a Haystack',  '6 · Cappy in a Haystack',  '6 · Cappy in a Haystack',  '6 · Cappy in a Haystack',  '6 · Cappy in a Haystack',),
    'subs': ('Interrumpimos la transmisión', 'We interrupt this broadcast', 'Interrompemos a transmissão', 'نقطع البث', 'Siaran kami hentikan sejenak', 'Мы прерываем трансляцию'),
    'p5': ('5 · Traición ciega', '5 · Blind Betrayal',  '5 · Blind Betrayal',  '5 · Blind Betrayal',  '5 · Blind Betrayal',  '5 · Blind Betrayal',),
    'p4': ('4 · Mano de obra gratis', '4 · Free Labor',  '4 · Free Labor',  '4 · Free Labor',  '4 · Free Labor',  '4 · Free Labor',),
    'p3': ('3 · Oasis', '3 · Oasis',  '3 · Oasis',  '3 · Oasis',  '3 · Oasis',  '3 · Oasis',),
    'p2': ('2 · Producir una mejor cosecha', '2 · Building a Better Crop',  '2 · Building a Better Crop',  '2 · Building a Better Crop',  '2 · Building a Better Crop',  '2 · Building a Better Crop',),
    'p1': ('1 · Como la vida debería ser', '1 · The Way Life Should Be',  '1 · The Way Life Should Be',  '1 · The Way Life Should Be',  '1 · The Way Life Should Be',  '1 · The Way Life Should Be',),
    'cierre': ('Fin de la transmisión', 'End of broadcast', 'Fim da transmissão', 'نهاية البث', 'Akhir siaran', 'Конец трансляции'),
}


def mmss(t):
    t = int(round(t))
    return f"{t // 60}:{t % 60:02d}"


tl = json.load(open(os.path.join(D, "timeline.json"), encoding="utf-8"))
caps = [(0.0 if i == 0 else e["t0"], e["id"]) for i, e in enumerate(tl["escenas"]) if e["id"] in CAP]   # p1b sigue siendo el n.º 1
fu_p = os.path.join(D, "fuentes.json")
canales = []
if os.path.exists(fu_p):
    fu = json.load(open(fu_p, encoding="utf-8"))
    canales = sorted({r.get("canal") for k, r in fu.items() if not k.startswith("_") and r.get("canal")}, key=str.lower)


def capitulos(j):
    return "\n".join(f"{mmss(t)} {CAP[i][j]}" for t, i in caps)


cred = " · ".join(canales)
CRED = ("Clips de gameplay de", "Gameplay clips by", "Clipes de gameplay de", "لقطات اللعب من", "Klip gameplay dari", "Игровые клипы")
GRA = ("Gracias a todos los creadores", "Thanks to every creator", "Obrigado a todos os criadores", "شكرًا لكل صنّاع المحتوى", "Terima kasih untuk semua kreator", "Спасибо всем авторам")
CABC = ("CAPÍTULOS", "CHAPTERS", "CAPÍTULOS", "الفصول", "BAB", "ГЛАВЫ")
TXT = (
    'Buenos días, Yermo. Una anciana llama a su perro. Tú le acabas de pagar por él. Y es apenas el principio. Hoy, las 15 misiones más crueles de Fallout: un mecánico al que le dicen santo para no llevárselo, una familia atrapada detrás de una puerta que solo tú puedes abrir, un héroe al que no dejan volver a casa y una capitana que no sabe quién es. Fallout 1, 3, New Vegas, Fallout 4 y sus expansiones.\n\n¿Cuál hiciste sin remordimiento? Cuéntalo: todos los comentarios se leen, y los mejores salen en la próxima transmisión.',
    "Good morning, Wasteland. An old lady calls her dog. You just paid her for him. And that's only the beginning. Today, the 15 cruelest quests in Fallout: a mechanic they call a saint so they can leave him behind, a family trapped behind a door only you can open, a hero who isn't allowed back home and a captain who doesn't know who she is. Fallout 1, 3, New Vegas, Fallout 4 and their expansions.\n\nWhich one did you finish without regret? Narrated in Spanish; every comment gets read.",
    'Bom dia, Wasteland. Uma velhinha chama o cachorro. Você acabou de pagar por ele. E é só o começo. Hoje, as 15 missões mais cruéis de Fallout: um mecânico que chamam de santo para deixá-lo para trás, uma família presa atrás de uma porta que só você pode abrir, um herói que não pode voltar para casa e uma capitã que não sabe quem é. Fallout 1, 3, New Vegas, Fallout 4 e suas expansões.\n\nQual você fez sem remorso? Narrado em espanhol; todos os comentários são lidos.',
    'صباح الخير أيها اليباب. عجوز تنادي كلبها، وأنت دفعت ثمنه للتو. وهذه مجرد البداية. اليوم أقسى 15 مهمة في Fallout: ميكانيكي يلقّبونه بالقديس كي يتركوه خلفهم، وعائلة محاصرة خلف باب لا يفتحه سواك، وبطل ممنوع من العودة إلى بيته، وقبطانة لا تعرف من تكون. Fallout 1 و3 وNew Vegas وFallout 4 مع التوسعات.\n\nأي مهمة أنهيتها بلا ندم؟ السرد بالإسبانية؛ نقرأ كل التعليقات.',
    'Selamat pagi, Wasteland. Seorang nenek memanggil anjingnya. Kamu baru saja membayarnya. Dan itu baru permulaan. Hari ini, 15 misi paling kejam di Fallout: mekanik yang disebut orang suci supaya bisa ditinggalkan, keluarga yang terjebak di balik pintu yang hanya bisa kamu buka, pahlawan yang dilarang pulang, dan kapten yang tidak tahu siapa dirinya. Fallout 1, 3, New Vegas, Fallout 4, dan ekspansinya.\n\nMisi mana yang kamu selesaikan tanpa menyesal? Narasi berbahasa Spanyol; semua komentar kami baca.',
    'Доброе утро, Пустошь. Старушка зовёт своего пса. А вы только что за него заплатили. И это лишь начало. Сегодня — 15 самых жестоких заданий Fallout: механик, которого назвали святым, чтобы не брать с собой, семья за дверью, которую можете открыть только вы, герой, которого не пускают домой, и капитан, которая не знает, кто она. Fallout 1, 3, New Vegas, Fallout 4 и дополнения.\n\nКакое из них вы прошли без сожалений? Озвучка на испанском; мы читаем все комментарии.',
)


def DESC(j):
    c = f"{CRED[j]}: {cred}. {GRA[j]}.\n\n" if cred else ""
    t = f"¿Te gusta Skyrim? Pásate por Crónicas de Tamriel, nuestro canal hermano: {TAMRIEL}\n\n" if j == 0 else ""
    return f"{TXT[j]}\n\n{CABC[j]}\n{capitulos(j)}\n\n{c}{t}#fallout #fallout4 #falloutnewvegas"


yj = {
    "titulo": "Las 15 MISIONES más CRUELES de Fallout",
    "titulos_alternativos": ["15 misiones de Fallout que te hacen sentir MAL", "Fallout: 15 misiones SIN final feliz"],
    "descripcion": DESC(0),
    "etiquetas": ["fallout", "fallout 4", "fallout new vegas", "fallout 3", "fallout 1", "misiones de fallout", "misiones crueles fallout",
                  "honest hearts", "dead money", "far harbor", "nuka world", "the pitt", "paladin danse", "harold fallout", "refugio 34",
                  "curiosidades fallout", "radio yermo"],
    "categoria": 20, "idioma": "es", "idioma_audio": "es",
    "miniatura": "salida/miniatura.jpg", "subtitulos": f"salida/{V}.srt",
    "idiomas": {
        "en": {"titulo": "The 15 CRUELEST quests in Fallout", "descripcion": DESC(1), "miniatura": "salida/miniatura_en.jpg"},
        "pt-BR": {"titulo": "As 15 missões mais CRUÉIS de Fallout", "descripcion": DESC(2), "miniatura": "salida/miniatura_pt.jpg"},
        "ar": {"titulo": "أقسى 15 مهمة في Fallout", "descripcion": DESC(3), "miniatura": "salida/miniatura_ar.jpg"},
        "id": {"titulo": "15 misi paling KEJAM di Fallout", "descripcion": DESC(4), "miniatura": "salida/miniatura_id.jpg"},
        "ru": {"titulo": "15 самых ЖЕСТОКИХ заданий Fallout", "descripcion": DESC(5), "miniatura": "salida/miniatura_ru.jpg"},
    },
}
yj["idiomas"]["en-US"] = dict(yj["idiomas"]["en"])   # el doblaje automático abre su propia fila en Studio
json.dump(yj, open(os.path.join(D, "youtube.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("youtube.json:", len(yj["titulo"]), "car. ·", len(caps), "capítulos ·", len(canales), "canales en créditos")
