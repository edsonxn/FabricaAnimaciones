# Arma youtube.json: capítulos desde timeline.json (inicio de cada escena) y créditos desde fuentes.json.
# Correr tras `tiempo` y otra vez tras bajar/revisar los clips (los créditos cambian).
import json, os
D = os.path.dirname(os.path.abspath(__file__))
V = os.path.basename(D)
TAMRIEL = "https://www.youtube.com/channel/UCWeCfdm8py6dYKHq7HwUIXw"

CAP = {  # escena -> (es, en, pt, ar, id, ru)
    'intro': ('La caja fuerte de Novac', 'The safe in Novac', 'O cofre de Novac', 'خزنة نوفاك', 'Brankas di Novac', 'Сейф в Новаке'),
    'p15': ('15 · Jeannie May Crawford', '15 · Jeannie May Crawford', '15 · Jeannie May Crawford', '15 · جيني ماي كروفورد', '15 · Jeannie May Crawford', '15 · Джинни Мэй Кроуфорд'),
    'p14': ('14 · Alice McLafferty', '14 · Alice McLafferty', '14 · Alice McLafferty', '14 · أليس ماكلافرتي', '14 · Alice McLafferty', '14 · Элис Маклафферти'),
    'p13': ('13 · El capitán Curtis', '13 · Captain Curtis', '13 · O capitão Curtis', '13 · النقيب كورتيس', '13 · Kapten Curtis', '13 · Капитан Кёртис'),
    'p12': ('12 · Nero, el jefe de Gomorra', '12 · Nero, the boss of Gomorrah', '12 · Nero, o chefe do Gomorrah', '12 · نيرو زعيم غومورا', '12 · Nero, bos Gomorrah', '12 · Неро, босс «Гоморры»'),
    'p11': ('11 · El Legado Lanius', '11 · Legate Lanius', '11 · O Legado Lanius', '11 · ليغيت لانيوس', '11 · Legate Lanius', '11 · Легат Ланий'),
    'p10': ('10 · El presidente John Henry Eden', '10 · President John Henry Eden', '10 · O presidente John Henry Eden', '10 · الرئيس جون هنري إيدن', '10 · Presiden John Henry Eden', '10 · Президент Джон Генри Эдем'),
    'p9': ('9 · Tobar, el barquero', '9 · Tobar the Ferryman', '9 · Tobar, o barqueiro', '9 · توبار صاحب العبّارة', '9 · Tobar si tukang perahu', '9 · Паромщик Тобар'),
    'p8': ('8 · Theodore Collins', '8 · Theodore Collins', '8 · Theodore Collins', '8 · ثيودور كولينز', '8 · Theodore Collins', '8 · Теодор Коллинз'),
    'p7': ('7 · Myron, el inventor del Jet', '7 · Myron, the inventor of Jet', '7 · Myron, o inventor do Jet', '7 · مايرون مخترع الجت', '7 · Myron, penemu Jet', '7 · Майрон, создатель «Винта»'),
    'p6': ('6 · El teniente Clint', '6 · Lieutenant Clint', '6 · O tenente Clint', '6 · الملازم كلينت', '6 · Letnan Clint', '6 · Лейтенант Клинт'),
    'subs': ('Interrumpimos la transmisión', 'We interrupt this broadcast', 'Interrompemos a transmissão', 'نقطع البث', 'Siaran kami hentikan sejenak', 'Мы прерываем трансляцию'),
    'p5': ('5 · El doctor Crocker', '5 · Doc Crocker', '5 · O doutor Crocker', '5 · الطبيب كروكر', '5 · Dokter Crocker', '5 · Доктор Крокер'),
    'p4': ('4 · Eddie Winter', '4 · Eddie Winter', '4 · Eddie Winter', '4 · إيدي وينتر', '4 · Eddie Winter', '4 · Эдди Винтер'),
    'p3': ('3 · El presidente Dick Richardson', '3 · President Dick Richardson', '3 · O presidente Dick Richardson', '3 · الرئيس ديك ريتشاردسون', '3 · Presiden Dick Richardson', '3 · Президент Дик Ричардсон'),
    'p2': ('2 · Kellogg', '2 · Kellogg', '2 · Kellogg', '2 · كيلوغ', '2 · Kellogg', '2 · Келлог'),
    'p1': ('1 · El Maestro', '1 · The Master', '1 · O Mestre', '1 · السيد', '1 · The Master', '1 · Создатель'),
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
    "Buenos días, Yermo. En Novac hay una viejita que te renta un cuarto con una sonrisa. En la caja fuerte guarda el recibo de la vecina que vendió "
    "como esclava. Y es apenas la número 15. Hoy, los 15 personajes más malvados de Fallout: un espía que dirige su propia investigación, un doctor "
    "que regaña a su paciente muerto, un presidente que nunca existió y un monstruo que solo quería salvar a la humanidad. Fallout 1, 2, 3, New Vegas y Fallout 4.\n\n"
    "¿A cuál le perdonarías la vida? Cuéntalo: todos los comentarios se leen, y los mejores salen en la próxima transmisión.",
    "Good morning, Wasteland. In Novac there's an old lady who rents you a room with a smile. In her safe she keeps the receipt for the neighbor she sold "
    "into slavery. And she's only number 15. Today, the 15 most evil characters in Fallout: a spy who runs his own investigation, a doctor who scolds his "
    "dead patient, a president who never existed and a monster who only wanted to save humanity. Fallout 1, 2, 3, New Vegas and Fallout 4.\n\n"
    "Which one would you spare? Narrated in Spanish; every comment gets read.",
    "Bom dia, Wasteland. Em Novac há uma velhinha que te aluga um quarto com um sorriso. No cofre ela guarda o recibo da vizinha que vendeu como escrava. "
    "E é só a número 15. Hoje, os 15 personagens mais malvados de Fallout: um espião que comanda a própria investigação, um médico que dá bronca no paciente "
    "morto, um presidente que nunca existiu e um monstro que só queria salvar a humanidade. Fallout 1, 2, 3, New Vegas e Fallout 4.\n\n"
    "Qual deles você perdoaria? Narrado em espanhol; todos os comentários são lidos.",
    "صباح الخير أيها اليباب. في نوفاك عجوز تؤجّر لك غرفة بابتسامة، وفي خزنتها إيصال الجارة التي باعتها جارية. وهي في المركز 15 فقط. "
    "اليوم أشرّ 15 شخصية في Fallout: جاسوس يدير التحقيق مع نفسه، وطبيب يوبّخ مريضه الميت، ورئيس لم يوجد قط، ووحش أراد فقط إنقاذ البشرية. "
    "Fallout 1 و2 و3 وNew Vegas وFallout 4.\n\nأيّهم كنت ستعفو عنه؟ السرد بالإسبانية؛ نقرأ كل التعليقات.",
    "Selamat pagi, Wasteland. Di Novac ada seorang nenek yang menyewakan kamar dengan senyuman. Di brankasnya tersimpan kuitansi tetangga yang ia jual sebagai budak. "
    "Dan dia baru nomor 15. Hari ini, 15 karakter paling jahat di Fallout: mata-mata yang memimpin penyelidikan atas dirinya sendiri, dokter yang memarahi pasiennya yang sudah mati, "
    "presiden yang tidak pernah ada, dan monster yang hanya ingin menyelamatkan umat manusia. Fallout 1, 2, 3, New Vegas, dan Fallout 4.\n\n"
    "Siapa yang akan kamu ampuni? Narasi berbahasa Spanyol; semua komentar kami baca.",
    "Доброе утро, Пустошь. В Новаке одна старушка с улыбкой сдаст вам комнату. А в её сейфе лежит расписка за соседку, которую она продала в рабство. "
    "И это только номер 15. Сегодня — 15 самых злых персонажей Fallout: шпион, который расследует сам себя, врач, который отчитывает мёртвого пациента, "
    "президент, которого никогда не было, и чудовище, которое просто хотело спасти человечество. Fallout 1, 2, 3, New Vegas и Fallout 4.\n\n"
    "Кого из них вы бы простили? Озвучка на испанском; мы читаем все комментарии.",
)


def DESC(j):
    c = f"{CRED[j]}: {cred}. {GRA[j]}.\n\n" if cred else ""
    t = f"¿Te gusta Skyrim? Pásate por Crónicas de Tamriel, nuestro canal hermano: {TAMRIEL}\n\n" if j == 0 else ""
    return f"{TXT[j]}\n\n{CABC[j]}\n{capitulos(j)}\n\n{c}{t}#fallout #fallout4 #falloutnewvegas"


yj = {
    "titulo": "Los 15 personajes más MALVADOS de Fallout",
    "titulos_alternativos": ["15 VILLANOS de Fallout peores de lo que crees", "Fallout: 15 personajes que NO merecen perdón"],
    "descripcion": DESC(0),
    "etiquetas": ["fallout", "fallout 4", "fallout new vegas", "fallout 3", "fallout 2", "fallout 1", "villanos de fallout", "personajes malvados fallout",
                  "legado lanius", "jeannie may crawford", "john henry eden", "kellogg fallout 4", "eddie winter", "el maestro fallout",
                  "the master fallout", "curiosidades fallout", "radio yermo"],
    "categoria": 20, "idioma": "es", "idioma_audio": "es",
    "miniatura": "salida/miniatura.jpg", "subtitulos": f"salida/{V}.srt",
    "idiomas": {
        "en": {"titulo": "The 15 most EVIL characters in Fallout", "descripcion": DESC(1), "miniatura": "salida/miniatura_en.jpg"},
        "pt-BR": {"titulo": "Os 15 personagens mais MALVADOS de Fallout", "descripcion": DESC(2), "miniatura": "salida/miniatura_pt.jpg"},
        "ar": {"titulo": "أشرّ 15 شخصية في Fallout", "descripcion": DESC(3), "miniatura": "salida/miniatura_ar.jpg"},
        "id": {"titulo": "15 karakter paling JAHAT di Fallout", "descripcion": DESC(4), "miniatura": "salida/miniatura_id.jpg"},
        "ru": {"titulo": "15 самых ЗЛЫХ персонажей Fallout", "descripcion": DESC(5), "miniatura": "salida/miniatura_ru.jpg"},
    },
}
yj["idiomas"]["en-US"] = dict(yj["idiomas"]["en"])   # el doblaje automático abre su propia fila en Studio
json.dump(yj, open(os.path.join(D, "youtube.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("youtube.json:", len(yj["titulo"]), "car. ·", len(caps), "capítulos ·", len(canales), "canales en créditos")
