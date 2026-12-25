# Arma youtube.json: capítulos desde timeline.json (inicio de cada escena) y créditos desde fuentes.json.
# Correr tras `tiempo` y otra vez tras bajar/revisar los clips (los créditos cambian).
import json, os
D = os.path.dirname(os.path.abspath(__file__))
V = os.path.basename(D)
TAMRIEL = "https://www.youtube.com/channel/UCWeCfdm8py6dYKHq7HwUIXw"

CAP = {  # escena -> (es, en, pt, ar)
    "intro": ("El tren que no existe", "The train that doesn't exist", "O trem que não existe", "القطار غير الموجود"),
    "p15": ("15 · El hermano de Mister House", "15 · Mr. House's brother", "15 · O irmão do Mr. House", "15 · شقيق السيد هاوس"),
    "p14": ("14 · La tumba de Chance", "14 · Chance's grave", "14 · O túmulo de Chance", "14 · قبر تشانس"),
    "p13": ("13 · Lone Wolf Radio", "13 · Lone Wolf Radio", "13 · Lone Wolf Radio", "13 · Lone Wolf Radio"),
    "p12": ("12 · El hijo del Forastero Misterioso", "12 · The Mysterious Stranger's son", "12 · O filho do Estranho Misterioso", "12 · ابن الغريب الغامض"),
    "p11": ("11 · El rancho de Ulises", "11 · Ulysses' ranch", "11 · O rancho de Ulysses", "11 · مزرعة يوليسيس"),
    "p10": ("10 · El final con el Padre Elijah", "10 · Father Elijah's ending", "10 · O final do Padre Elijah", "10 · نهاية الأب إيلايجا"),
    "p9": ("9 · La otra voz de Galaxy News Radio", "9 · Galaxy News Radio's other voice", "9 · A outra voz da Galaxy News Radio", "9 · الصوت الآخر لإذاعة Galaxy News"),
    "p8": ("8 · Rockopolis", "8 · Rockopolis", "8 · Rockopolis", "8 · Rockopolis"),
    "p7": ("7 · Las cartas de amor de Burke", "7 · Mister Burke's love letters", "7 · As cartas de amor de Burke", "7 · رسائل حب السيد بيرك"),
    "p6": ("6 · La iglesia enterrada", "6 · The buried church", "6 · A igreja enterrada", "6 · الكنيسة المدفونة"),
    "subs": ("Interrumpimos la transmisión", "We interrupt this broadcast", "Interrompemos a transmissão", "نقطع البث"),
    "p5": ("5 · La hermana de Red Tourette", "5 · Red Tourette's sister", "5 · A irmã de Red Tourette", "5 · شقيقة ريد توريت"),
    "p4": ("4 · El Fantasma de Fens", "4 · The Fens Phantom", "4 · O Fantasma de Fens", "4 · شبح فنز"),
    "p3": ("3 · El hombre que te sigue", "3 · The man who follows you", "3 · O homem que te segue", "3 · الرجل الذي يتبعك"),
    "p2": ("2 · Los cuervos", "2 · The crows", "2 · Os corvos", "2 · الغربان"),
    "p1": ("1 · El tren que llevas puesto", "1 · The train you're wearing", "1 · O trem que você veste", "1 · القطار الذي ترتديه"),
    "cierre": ("Fin de la transmisión", "End of broadcast", "Fim da transmissão", "نهاية البث"),
}


def mmss(t):
    t = int(round(t))
    return f"{t // 60}:{t % 60:02d}"


tl = json.load(open(os.path.join(D, "timeline.json"), encoding="utf-8"))
caps = [(0.0 if i == 0 else e["t0"], e["id"]) for i, e in enumerate(tl["escenas"])]
fu_p = os.path.join(D, "fuentes.json")
canales = []
if os.path.exists(fu_p):
    fu = json.load(open(fu_p, encoding="utf-8"))
    canales = sorted({r.get("canal") for k, r in fu.items() if not k.startswith("_") and r.get("canal")}, key=str.lower)


def capitulos(j):
    return "\n".join(f"{mmss(t)} {CAP[i][j]}" for t, i in caps)


cred = " · ".join(canales)
ES = ("Buenos días, Yermo. En Fallout 3 te subes a un tren que no existe: es una prenda de ropa, y el que la lleva puesta eres tú. "
      "Hoy, 15 secretos de Fallout que se te pasaron: el hermano de Mister House que tapió los baños, un hombre que te sigue por toda "
      "la Commonwealth, cuervos que no son cuervos y un final en el que el malo eres tú. Fallout 3, New Vegas y Fallout 4.\n\n"
      "¿Cuál de estos sí te sabías? Cuéntalo: todos los comentarios se leen, y los mejores salen en la próxima transmisión.\n\n"
      f"CAPÍTULOS\n{capitulos(0)}\n\n"
      + (f"Clips de gameplay de: {cred}. Gracias a todos los creadores.\n\n" if cred else "")
      + f"¿Te gusta Skyrim? Pásate por Crónicas de Tamriel, nuestro canal hermano: {TAMRIEL}\n\n#fallout #fallout4 #falloutnewvegas")
EN = ("Good morning, Wasteland. In Fallout 3 you board a train that doesn't exist: it's a piece of clothing, and you're the one wearing it. "
      "Today, 15 Fallout secrets you missed: Mr. House's brother, who bricked up the bathrooms, a man who follows you across the "
      "Commonwealth, crows that aren't crows, and an ending where you're the villain. Fallout 3, New Vegas and Fallout 4.\n\n"
      "Which ones did you already know? Narrated in Spanish; every comment gets read.\n\n"
      f"CHAPTERS\n{capitulos(1)}\n\n"
      + (f"Gameplay clips by: {cred}. Thanks to every creator.\n\n" if cred else "")
      + "#fallout #fallout4 #falloutnewvegas")
PT = ("Bom dia, Wasteland. Em Fallout 3 você entra num trem que não existe: é uma peça de roupa, e quem está vestindo é você. "
      "Hoje, 15 segredos de Fallout que você deixou passar: o irmão do Mr. House que fechou os banheiros com tijolos, um homem que te "
      "segue por toda a Commonwealth, corvos que não são corvos e um final em que o vilão é você. Fallout 3, New Vegas e Fallout 4.\n\n"
      "Quais você já conhecia? Narrado em espanhol; todos os comentários são lidos.\n\n"
      f"CAPÍTULOS\n{capitulos(2)}\n\n"
      + (f"Clipes de gameplay de: {cred}. Obrigado a todos os criadores.\n\n" if cred else "")
      + "#fallout #fallout4 #falloutnewvegas")
AR = ("صباح الخير أيها اليباب. في Fallout 3 تركب قطارًا غير موجود: إنه قطعة ملابس، وأنت من يرتديها. "
      "اليوم 15 سرًا في Fallout فاتتك: شقيق السيد هاوس الذي سدّ الحمّامات، ورجل يتبعك في أنحاء الكومنولث، "
      "وغربان ليست غربانًا، ونهاية تكون فيها أنت الشرير. Fallout 3 وNew Vegas وFallout 4.\n\n"
      "أيّها كنت تعرف؟ السرد بالإسبانية؛ نقرأ كل التعليقات.\n\n"
      f"الفصول\n{capitulos(3)}\n\n"
      + (f"لقطات اللعب من: {cred}. شكرًا لكل صنّاع المحتوى.\n\n" if cred else "")
      + "#fallout #fallout4 #falloutnewvegas")

yj = {
    "titulo": "Los 15 SECRETOS de Fallout que se te pasaron",
    "titulos_alternativos": ["15 SECRETOS de Fallout que NADIE te contó", "Fallout: 15 SECRETOS que tuviste enfrente"],
    "descripcion": ES,
    "etiquetas": ["fallout", "fallout 4", "fallout new vegas", "fallout 3", "secretos de fallout", "secretos fallout 4", "curiosidades fallout",
                  "deacon fallout 4", "lonesome drifter", "tren fallout 3", "elijah dead money", "ulysses fallout", "rockopolis",
                  "watcher crow", "easter eggs fallout", "radio yermo"],
    "categoria": 20, "idioma": "es", "idioma_audio": "es",
    "miniatura": "salida/miniatura.jpg", "subtitulos": f"salida/{V}.srt",
    "idiomas": {
        "en": {"titulo": "15 Fallout SECRETS you completely MISSED", "descripcion": EN, "miniatura": "salida/miniatura_en.jpg"},
        "pt-BR": {"titulo": "15 SEGREDOS de Fallout que você deixou passar", "descripcion": PT, "miniatura": "salida/miniatura_pt.jpg"},
        "ar": {"titulo": "15 سرًا في Fallout لم تنتبه إليها", "descripcion": AR, "miniatura": "salida/miniatura_ar.jpg"},
    },
}
json.dump(yj, open(os.path.join(D, "youtube.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("youtube.json:", len(yj["titulo"]), "car. ·", len(caps), "capítulos ·", len(canales), "canales en créditos")
