# Arma youtube.json: capítulos desde timeline.json (inicio de cada escena) y créditos desde fuentes.json.
# Correr tras `tiempo` y otra vez tras bajar/revisar los clips (los créditos cambian).
import json, os
D = os.path.dirname(os.path.abspath(__file__))
V = os.path.basename(D)
TAMRIEL = "https://www.youtube.com/channel/UCWeCfdm8py6dYKHq7HwUIXw"

CAP = {  # escena -> (es, en, pt, ar)
    "intro": ("El rifle que un programador olvidó", "The rifle a developer forgot", "O rifle que um programador esqueceu", "البندقية التي نسيها مطوّر"),
    "p15": ("15 · Granada fragmentación sagrada", "15 · Holy Frag Grenade", "15 · Granada de Fragmentação Sagrada", "15 · القنبلة المقدسة"),
    "p14": ("14 · Lanza de fuego", "14 · Firelance", "14 · Firelance", "14 · Firelance"),
    "p13": ("13 · La espada de vertibird de Lily", "13 · Lily's Vertibird Blade", "13 · A lâmina de vertibird da Lily", "13 · شفرة الفيرتيبيرد لليلي"),
    "p12": ("12 · Granada cebo para mirelurks", "12 · Mirelurk Bait Grenade", "12 · Granada isca de mirelurk", "12 · قنبلة طُعم الميرلورك"),
    "p11": ("11 · Artillería de Nellis", "11 · Nellis Artillery", "11 · Artilharia de Nellis", "11 · مدفعية نيليس"),
    "p10": ("10 · La pistola de Sonora Cruz", "10 · Sonora Cruz's 10mm Pistol", "10 · A pistola de Sonora Cruz", "10 · مسدس سونورا كروز"),
    "p9": ("9 · El láser de Liberty Prime", "9 · Liberty Laser", "9 · O laser do Liberty Prime", "9 · ليزر ليبرتي برايم"),
    "p8": ("8 · Prototipo del rifle del Ferrocarril", "8 · Prototype Railway Rifle", "8 · Protótipo do Railway Rifle", "8 · النموذج الأولي لبندقية السكك"),
    "p7": ("7 · Wazer Wifle", "7 · Wazer Wifle", "7 · Wazer Wifle", "7 · Wazer Wifle"),
    "p6": ("6 · AX90 Fury", "6 · AX90 Fury", "6 · AX90 Fury", "6 · AX90 Fury"),
    "p5": ("5 · El revólver del Forastero Misterioso", "5 · Mysterious Stranger's .44 Magnum", "5 · O revólver do Estranho Misterioso", "5 · مسدس الغريب الغامض"),
    "p4": ("4 · Las armas de prueba de New Vegas", "4 · New Vegas debug weapons", "4 · As armas de teste de New Vegas", "4 · أسلحة الاختبار في نيو فيغاس"),
    "subs": ("Interrumpimos la transmisión", "We interrupt this broadcast", "Interrompemos a transmissão", "نقطع البث"),
    "p3": ("3 · La baliza de seguimiento", "3 · Homing Beacon", "3 · Sinalizador de rastreamento", "3 · منارة التوجيه"),
    "p2": ("2 · El cañón nuclear", "2 · Nuke (the nuclear Broadsider)", "2 · O canhão nuclear", "2 · المدفع النووي"),
    "p1": ("1 · The Faderator", "1 · The Faderator", "1 · The Faderator", "1 · The Faderator"),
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
ES = ("Buenos días, Yermo. Hoy abrimos el arsenal que Fallout nunca quiso darte: armas recortadas que siguen en los archivos, "
      "objetos que solo existen durante unos segundos, regalos escondidos detrás de misiones sin marcar y la sala secreta "
      "que un programador de New Vegas olvidó quitar, con un rifle que dispara 168 veces por segundo. Fallout 3, New Vegas y Fallout 4.\n\n"
      "¿Tuviste alguna de estas sin consola? Cuéntalo: todos los comentarios se leen, y los mejores salen en la próxima transmisión.\n\n"
      f"CAPÍTULOS\n{capitulos(0)}\n\n"
      + (f"Clips de gameplay de: {cred}. Gracias a todos los creadores.\n\n" if cred else "")
      + f"¿Te gusta Skyrim? Pásate por Crónicas de Tamriel, nuestro canal hermano: {TAMRIEL}\n\n#fallout #fallout4 #falloutnewvegas")
EN = ("Good morning, Wasteland. Today we open the arsenal Fallout never wanted you to have: cut weapons still sitting in the game files, "
      "items that exist for only a few seconds, gifts hidden behind unmarked quests, and the secret room a New Vegas developer "
      "forgot to remove, with a rifle that fires 168 times per second. Fallout 3, New Vegas and Fallout 4.\n\n"
      "Ever got one of these without the console? Narrated in Spanish; every comment gets read.\n\n"
      f"CHAPTERS\n{capitulos(1)}\n\n"
      + (f"Gameplay clips by: {cred}. Thanks to every creator.\n\n" if cred else "")
      + "#fallout #fallout4 #falloutnewvegas")
PT = ("Bom dia, Wasteland. Hoje abrimos o arsenal que Fallout nunca quis te dar: armas cortadas que continuam nos arquivos do jogo, "
      "itens que existem por poucos segundos, presentes escondidos atrás de missões sem marcador e a sala secreta que um "
      "programador de New Vegas esqueceu de remover, com um rifle que dispara 168 vezes por segundo. Fallout 3, New Vegas e Fallout 4.\n\n"
      "Você já conseguiu alguma dessas sem console? Narrado em espanhol; todos os comentários são lidos.\n\n"
      f"CAPÍTULOS\n{capitulos(2)}\n\n"
      + (f"Clipes de gameplay de: {cred}. Obrigado a todos os criadores.\n\n" if cred else "")
      + "#fallout #fallout4 #falloutnewvegas")
AR = ("صباح الخير أيها اليباب. اليوم نفتح الترسانة التي لم يُرِد Fallout أن تمتلكها: أسلحة محذوفة ما زالت في ملفات اللعبة، "
      "وأغراض لا توجد إلا لثوانٍ، وهدايا مخبأة خلف مهام بلا علامة، والغرفة السرية التي نسي مطوّر في New Vegas إزالتها "
      "ومعها بندقية تطلق 168 طلقة في الثانية. Fallout 3 وNew Vegas وFallout 4.\n\n"
      "هل حصلت على واحدة منها دون أوامر الكونسول؟ السرد بالإسبانية؛ نقرأ كل التعليقات.\n\n"
      f"الفصول\n{capitulos(3)}\n\n"
      + (f"لقطات اللعب من: {cred}. شكرًا لكل صنّاع المحتوى.\n\n" if cred else "")
      + "#fallout #fallout4 #falloutnewvegas")

yj = {
    "titulo": "Las 15 ARMAS de Fallout que NUNCA debiste tener",
    "titulos_alternativos": ["15 ARMAS de Fallout que el juego te ESCONDIÓ", "Fallout: 15 ARMAS que NUNCA debiste tener"],
    "descripcion": ES,
    "etiquetas": ["fallout", "fallout 4", "fallout new vegas", "fallout 3", "armas secretas fallout", "armas únicas fallout",
                  "the faderator", "mentats test level", "contenido recortado fallout", "holy frag grenade", "firelance",
                  "liberty prime", "homing beacon", "wazer wifle", "secretos de fallout", "radio yermo"],
    "categoria": 20, "idioma": "es", "idioma_audio": "es",
    "miniatura": "salida/miniatura.jpg", "subtitulos": f"salida/{V}.srt",
    "idiomas": {
        "en": {"titulo": "15 Fallout WEAPONS you were NEVER meant to have", "descripcion": EN, "miniatura": "salida/miniatura_en.jpg"},
        "pt-BR": {"titulo": "15 ARMAS de Fallout que você NUNCA devia ter", "descripcion": PT, "miniatura": "salida/miniatura_pt.jpg"},
        "ar": {"titulo": "15 سلاحًا في Fallout لم يكن من المفترض أن تملكها", "descripcion": AR, "miniatura": "salida/miniatura_ar.jpg"},
    },
}
json.dump(yj, open(os.path.join(D, "youtube.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("youtube.json:", len(yj["titulo"]), "car. ·", len(caps), "capítulos ·", len(canales), "canales en créditos")
