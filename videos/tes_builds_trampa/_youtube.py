# -*- coding: utf-8 -*-
"""Arma youtube.json (ES + en-US, pt-BR, ar, §R70) con CAPÍTULOS del timeline.json real y los créditos de GAMEPLAY de
fuentes.json (canal de cada clip). Correr tras `medios`/`bajar` y otra vez tras el render final.   python _youtube.py"""
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(AQUI)
RUNA = "https://www.youtube.com/channel/UCQi_vcDu2EBmWy0U2I6pUDg"
UESP = "https://en.uesp.net/wiki/Skyrim:"
FUENTES = ["Unarmed_Combat", "Gloves_of_the_Pugilist", "The_Ratway", "Powers", "Black_Book", "Kolbjorn_Barrow", "Two-handed",
           "Bound_Weapon", "Fort_Amol", "Crossbow", "Fort_Dawnguard", "Archery", "Mass_Paralysis", "Standing_Stones",
           "Ahzidal%27s_Armor_of_Retribution", "Bend_Will", "Saering%27s_Watch", "Summon_Durnehviir", "Dragon_Aspect",
           "Fortify_Shouts", "Amulet_of_Talos", "Blessings", "Konahrik", "Unrelenting_Force", "Spellbreaker", "Bthardamz",
           "Ward", "Dragonhide", "Block", "One-handed", "Elemental_Fury", "Dragontooth_Crater", "Ill_Met_By_Moonlight",
           "Bloated_Man%27s_Grotto", "Lycanthropy", "Ring_of_Bloodlust"]

CAP = {  # id de escena → (es, en, pt, ar)
    "intro": ("10 builds tan rotas que parecen trampa", "10 builds so broken they look like cheats",
              "10 builds tão quebradas que parecem trapaça", "10 بلدات مكسورة كأنها غش"),
    "p10": ("#10 El gato boxeador", "#10 The boxing cat", "#10 O gato boxeador", "#10 القط الملاكم"),
    "p9": ("#9 El berserker", "#9 The berserker", "#9 O berserker", "#9 البيرسيركر"),
    "p8": ("#8 El arsenal de Oblivion", "#8 The Oblivion arsenal", "#8 O arsenal de Oblivion", "#8 ترسانة أوبليفيون"),
    "p7": ("#7 El cazador del Alba", "#7 The Dawnguard hunter", "#7 O caçador da Guarda da Aurora", "#7 صياد حرس الفجر"),
    "p6": ("#6 El petrificador", "#6 The petrifier", "#6 O petrificador", "#6 المُشِلّ"),
    "p5": ("#5 El ejército del Sangre de Dragón", "#5 The Dragonborn army", "#5 O exército do Nascido do Dragão",
           "#5 جيش دم التنين"),
    "p4": ("#4 La voz", "#4 The Voice", "#4 A Voz", "#4 الصوت"),
    "campana": ("Una pausa corta", "A short break", "Uma pausa curta", "استراحة قصيرة"),
    "p3": ("#3 El muro", "#3 The wall", "#3 A muralha", "#3 الجدار"),
    "p2": ("#2 El torbellino", "#2 The whirlwind", "#2 O redemoinho", "#2 الإعصار"),
    "p1": ("#1 El lobo de Hircine", "#1 Hircine's wolf", "#1 O lobo de Hircine", "#1 ذئب هيرسين"),
    "cierre": ("¿Cuál es tu build?", "What's your build?", "Qual é a sua build?", "ما هو بلدك؟"),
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


GRACIAS = ("Gracias a @Pokethor1, @rey_martillo, @xavierzuritajuan281, @litleDavimelo8335, @virginiaolivera5660 y "
           "@arpegiusmcconel2986 por comentar; y a @marianogio9401 y @franciscomanuelgutierrezji5682 por las críticas, "
           "que también leemos.")

ES = dict(
    intro="En Skyrim hay un error de suma: juntas Ráfaga doble y Furia elemental, y el juego te da el triple de velocidad en vez "
          "del doble. Hay un escudo que para entero el aliento de un dragón, un khajiita que pega cincuenta por puñetazo, una "
          "ballesta que ignora la mitad de la armadura y un hombre lobo que se transforma en llamas todas las veces que quiere. "
          "Estas son 10 builds de Skyrim tan rotas que parecen trampa: dónde empieza cada una y por qué funciona. Sin mods y sin "
          "consola: todo está dentro del juego.",
    cierre="¿Cuál es tu build, y cuál de estas te parece trampa de verdad? Déjalo en los comentarios: leemos todos, uno por uno.",
    promo=f"¿Te gusta Elden Ring? Nuestro canal hermano RUNA CAÍDA es todo Elden Ring → {RUNA}",
    cap="CAPÍTULOS", fue="FUENTES:", mus="MÚSICA: banda sonora oficial de The Elder Scrolls V: Skyrim (Jeremy Soule).",
    gp="GAMEPLAY DE: ", gp2=". Gracias a todos los creadores.")
EN = dict(
    intro="Skyrim has an addition bug: stack Dual Flurry and Elemental Fury, and the game gives you triple attack speed instead "
          "of double. There's a shield that blocks a dragon's breath entirely, a Khajiit that hits for 50 per punch, a crossbow "
          "that ignores half your armor and a werewolf that transforms wreathed in flames as often as it wants. These are 10 "
          "Skyrim builds so broken they look like cheats: where each one starts and why it works. No mods, no console: it's all "
          "in the game.",
    cierre="What's your build, and which of these feels like a real cheat? Narrated in Spanish; every comment gets read.",
    promo=f"Like Elden Ring? Our sister channel RUNA CAÍDA is all Elden Ring (in Spanish) → {RUNA}",
    cap="CHAPTERS", fue="SOURCES:", mus="MUSIC: official soundtrack of The Elder Scrolls V: Skyrim (Jeremy Soule).",
    gp="GAMEPLAY BY: ", gp2=". Thanks to every creator.")
PT = dict(
    intro="Skyrim tem um erro de soma: junte Rajada Dupla e Fúria Elemental, e o jogo te dá o triplo de velocidade em vez do "
          "dobro. Tem um escudo que bloqueia inteiro o sopro de um dragão, um khajiit que bate 50 por soco, uma besta que ignora "
          "metade da armadura e um lobisomem que se transforma em chamas quantas vezes quiser. Estas são 10 builds de Skyrim tão "
          "quebradas que parecem trapaça: onde cada uma começa e por que funciona. Sem mods e sem console: está tudo no jogo.",
    cierre="Qual é a sua build, e qual destas parece trapaça de verdade? Narrado em espanhol; lemos todos os comentários. "
           "Obrigado, Brasil!",
    promo=f"Curte Elden Ring? Nosso canal irmão RUNA CAÍDA é todo Elden Ring (em espanhol) → {RUNA}",
    cap="CAPÍTULOS", fue="FONTES:", mus="MÚSICA: trilha sonora oficial de The Elder Scrolls V: Skyrim (Jeremy Soule).",
    gp="GAMEPLAY DE: ", gp2=". Obrigado a todos os criadores.")
AR = dict(
    intro="في سكايrim خطأ في الجمع: اجمع «الهجوم المزدوج» مع «الغضب العنصري» فيعطيك اللعبة ثلاثة أضعاف سرعة الهجوم بدل الضعف. "
          "هناك درع يصدّ نفَس التنين بالكامل، وخاجيت يضرب 50 في كل لكمة، وقوس نشّاب يتجاهل نصف الدرع، ومستذئب يتحوّل وسط اللهب "
          "كلما أراد. هذه 10 بلدات في Skyrim مكسورة لدرجة أنها تبدو غشًّا: أين تبدأ كل واحدة ولماذا تنجح. بلا مودات وبلا "
          "كونسول: كل شيء داخل اللعبة.",
    cierre="ما هو بلدك، وأيّ هذه يبدو غشًّا حقيقيًا؟ السرد باللغة الإسبانية؛ نقرأ كل التعليقات.",
    promo=f"تحب Elden Ring؟ قناتنا الشقيقة RUNA CAÍDA كلها عن Elden Ring (بالإسبانية) ← {RUNA}",
    cap="الفصول", fue="المصادر:", mus="الموسيقى: الموسيقى الرسمية للعبة The Elder Scrolls V: Skyrim (جيريمي سول).",
    gp="لقطات اللعب من: ", gp2=". شكرًا لكل صنّاع المحتوى.")
AR["intro"] = AR["intro"].replace("سكايrim", "Skyrim")


def desc(T, k, gracias=None):
    partes = [T["intro"]]
    if gracias:
        partes.append(gracias)
    partes += [T["cap"] + "\n" + capitulos(k), T["cierre"], T["promo"],
               T["fue"] + "\n" + "\n".join(UESP + f for f in FUENTES), T["mus"]]
    cr = creadores()
    if cr:
        partes.append(T["gp"] + " · ".join(cr) + T["gp2"])
    partes.append("#skyrim #elderscrolls #skyrimbuilds")
    return "\n\n".join(partes)


def recorta(T, k, gracias=None):
    """< 5 000 bytes: si no cabe, quita fuentes del final (las de lugares) hasta que quepa."""
    global FUENTES
    guarda = list(FUENTES)
    d = desc(T, k, gracias)
    while len(d.encode("utf-8")) > 4950 and len(FUENTES) > 12:
        FUENTES = FUENTES[:-1]
        d = desc(T, k, gracias)
    FUENTES = guarda
    return d


Y = {
    "titulo": "10 BUILDS de Skyrim tan rotas que parecen TRAMPA",
    "titulos_alternativos": ["10 BUILDS de Skyrim que el juego NO debería permitir",
                             "Skyrim: 10 BUILDS ROTAS sin mods ni consola"],
    "descripcion": recorta(ES, 0, GRACIAS),
    "etiquetas": ["skyrim builds", "skyrim build rota", "skyrim mejores builds", "skyrim build op", "skyrim hombre lobo",
                  "skyrim khajiit sin armas", "skyrim furia elemental", "skyrim anulador de hechizos", "skyrim secretos",
                  "skyrim en español", "elder scrolls", "cronicas de tamriel"],
    "categoria": 20, "idioma": "es", "idioma_audio": "es",
    "miniatura": "salida/miniatura.jpg", "subtitulos": "salida/tes_builds_trampa.srt", "monetizado": True,
    "idiomas": {
        "en-US": {"titulo": "10 Skyrim BUILDS so broken they're basically CHEATS", "descripcion": recorta(EN, 1),
                  "miniatura": "salida/miniatura_en.jpg"},
        "pt-BR": {"titulo": "10 BUILDS de Skyrim tão quebradas que parecem TRAPAÇA", "descripcion": recorta(PT, 2),
                  "miniatura": "salida/miniatura_pt.jpg"},
        "ar": {"titulo": "10 بلدات في Skyrim مكسورة كأنها غش", "descripcion": recorta(AR, 3), "miniatura": "salida/miniatura_ar.jpg"},
    },
}
json.dump(Y, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k, v in [("es", Y)] + list(Y["idiomas"].items()):
    print(k, len(v["titulo"]), "car. título ·", len(v["descripcion"].encode("utf-8")), "bytes desc.")
