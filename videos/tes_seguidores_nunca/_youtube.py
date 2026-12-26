# -*- coding: utf-8 -*-
"""Arma youtube.json (ES + en-US, pt-BR, ar, §R70) con CAPÍTULOS del timeline.json real y los créditos de GAMEPLAY de
fuentes.json. Correr tras `medios`/`bajar` y otra vez tras el render final.   python _youtube.py"""
import json
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))
RUNA = "https://www.youtube.com/channel/UCQi_vcDu2EBmWy0U2I6pUDg"
UESP = "https://en.uesp.net/wiki/Skyrim:"
FUENTES = ["Followers", "Serana", "Cicero", "Dark_Brotherhood_Initiate", "Teldryn_Sero", "Durak", "Eola", "Vigilance", "Illia",
           "Talvas_Fathryon", "Annekke_Crag-Jumper", "Stenvar", "Kharjo", "Sven", "Belrand", "Golldir"]

CAP = {  # id de escena → (es, en, pt, ar)
    "intro": ("15 seguidores que nunca debes llevar", "15 followers you should never take", "15 seguidores que você nunca deve levar", "15 مرافقًا لا تأخذهم أبدًا"),
    "p15": ("#15 Golldir", "#15 Golldir", "#15 Golldir", "#15 Golldir"),
    "p14": ("#14 Belrand", "#14 Belrand", "#14 Belrand", "#14 Belrand"),
    "p13": ("#13 Sven", "#13 Sven", "#13 Sven", "#13 Sven"),
    "p12": ("#12 Kharjo", "#12 Kharjo", "#12 Kharjo", "#12 Kharjo"),
    "p11": ("#11 Stenvar", "#11 Stenvar", "#11 Stenvar", "#11 Stenvar"),
    "p10": ("#10 Annekke Saltadora de Riscos", "#10 Annekke Crag-Jumper", "#10 Annekke Crag-Jumper", "#10 Annekke Crag-Jumper"),
    "p9": ("#9 Talvas Fathryon", "#9 Talvas Fathryon", "#9 Talvas Fathryon", "#9 Talvas Fathryon"),
    "p8": ("#8 Illia", "#8 Illia", "#8 Illia", "#8 Illia"),
    "p7": ("#7 Vigilancia, el perro de guerra", "#7 Vigilance, the war dog", "#7 Vigilance, o cão de guerra", "#7 Vigilance كلب الحرب"),
    "p6": ("#6 Eola", "#6 Eola", "#6 Eola", "#6 Eola"),
    "p5": ("#5 Durak", "#5 Durak", "#5 Durak", "#5 Durak"),
    "p4": ("#4 Teldryn Sero", "#4 Teldryn Sero", "#4 Teldryn Sero", "#4 Teldryn Sero"),
    "campana": ("Una pausa corta", "A short break", "Uma pausa curta", "استراحة قصيرة"),
    "p3": ("#3 Los Iniciados de la Hermandad Oscura", "#3 Dark Brotherhood Initiates", "#3 Iniciados da Irmandade Sombria", "#3 مبتدئو الأخوية المظلمة"),
    "p2": ("#2 Cicerón", "#2 Cicero", "#2 Cicero", "#2 Cicero"),
    "p1": ("#1 Serana", "#1 Serana", "#1 Serana", "#1 Serana"),
    "cierre": ("¿A quién llevas tú?", "Who follows you?", "Quem segue você?", "من يرافقك أنت؟"),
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


GRACIAS = ("Tema pedido por @rodro5986. Gracias también a @julisimoKnoledge, @kereika, @MeryMary-ro2qt, @ianhermosilla8617, "
           "@alejandrovel4535 y @HamsterCenturionDwemer por comentar; y a @RobertoGutierres-s8d, @elterrestresinmanos5078 y @AventoAretino por "
           "las críticas, que también leemos.")

ES = dict(
    intro="Hay un mercenario en Skyrim que cobra 500 monedas por pelear con espada y con magia, y no se sabe ni un solo hechizo de ataque. "
          "Hay otro que se queda agachado para siempre, y una que borra todo lo que le das a cargar. Estos son 15 seguidores que nunca "
          "debes llevar contigo en Skyrim: qué les falla, dónde están y el nivel exacto en el que dejan de crecer. Sin mods: así vienen "
          "de fábrica. Y el número uno es la favorita de casi todos.",
    cierre="¿A quién llevas tú detrás? Déjalo en los comentarios: leemos todos, uno por uno.",
    promo=f"¿Prefieres viajar solo y morir más seguido? Nuestro canal hermano RUNA CAÍDA es todo Elden Ring → {RUNA}",
    cap="CAPÍTULOS", fue="FUENTES:", mus="MÚSICA: banda sonora oficial de The Elder Scrolls V: Skyrim (Jeremy Soule).",
    gp="GAMEPLAY DE: ", gp2=". Gracias a todos los creadores.")
EN = dict(
    intro="There is a mercenary in Skyrim who charges 500 gold to fight with sword and magic, and he does not know a single attack spell. "
          "Another one gets stuck crouching forever, and another wipes everything you ask them to carry. These are 15 followers you should "
          "never take with you in Skyrim: what is wrong with them, where they are and the exact level where they stop growing. No mods: "
          "this is how they come out of the box. And number one is almost everybody's favorite.",
    cierre="Who is following you right now? Narrated in Spanish; every comment gets read.",
    promo=f"Prefer to travel alone and die more often? Our sister channel RUNA CAÍDA is all Elden Ring (in Spanish) → {RUNA}",
    cap="CHAPTERS", fue="SOURCES:", mus="MUSIC: official soundtrack of The Elder Scrolls V: Skyrim (Jeremy Soule).",
    gp="GAMEPLAY BY: ", gp2=". Thanks to every creator.")
PT = dict(
    intro="Há um mercenário em Skyrim que cobra 500 moedas para lutar com espada e magia, e não sabe um único feitiço de ataque. Outro fica "
          "agachado para sempre, e outra apaga tudo o que você dá para ela carregar. Estes são 15 seguidores que você nunca deve levar em "
          "Skyrim: o que há de errado com eles, onde estão e o nível exato em que param de crescer. Sem mods: vêm assim de fábrica. E o "
          "número um é a favorita de quase todo mundo.",
    cierre="Quem está seguindo você agora? Narrado em espanhol; lemos todos os comentários. Obrigado, Brasil!",
    promo=f"Prefere viajar sozinho e morrer mais vezes? Nosso canal irmão RUNA CAÍDA é todo Elden Ring (em espanhol) → {RUNA}",
    cap="CAPÍTULOS", fue="FONTES:", mus="MÚSICA: trilha sonora oficial de The Elder Scrolls V: Skyrim (Jeremy Soule).",
    gp="GAMEPLAY DE: ", gp2=". Obrigado a todos os criadores.")
AR = dict(
    intro="هناك مرتزق في Skyrim يطلب 500 قطعة ذهب ليقاتل بالسيف والسحر، وهو لا يعرف تعويذة هجوم واحدة. وآخر يبقى جاثمًا إلى الأبد، وأخرى تمحو "
          "كل ما تعطيها لتحمله. هؤلاء 15 مرافقًا لا يجب أن تأخذهم معك أبدًا في Skyrim: ما عيب كل واحد، وأين تجده، والمستوى الدقيق الذي يتوقف "
          "عنده عن التطوّر. بلا مودات: هكذا يأتون من المصنع. ورقم واحد هي المفضّلة لدى الجميع تقريبًا.",
    cierre="من يرافقك الآن؟ السرد باللغة الإسبانية؛ نقرأ كل التعليقات.",
    promo=f"تفضّل السفر وحدك والموت أكثر؟ قناتنا الشقيقة RUNA CAÍDA كلها عن Elden Ring (بالإسبانية) ← {RUNA}",
    cap="الفصول", fue="المصادر:", mus="الموسيقى: الموسيقى الرسمية للعبة The Elder Scrolls V: Skyrim (جيريمي سول).",
    gp="لقطات اللعب من: ", gp2=". شكرًا لكل صنّاع المحتوى.")


def desc(T, k, fuentes, gracias=None):
    partes = [T["intro"]]
    if gracias:
        partes.append(gracias)
    partes += [T["cap"] + "\n" + capitulos(k), T["cierre"], T["promo"],
               T["fue"] + "\n" + "\n".join(UESP + f for f in fuentes), T["mus"]]
    cr = creadores()
    if cr:
        partes.append(T["gp"] + " · ".join(cr) + T["gp2"])
    partes.append("#skyrim #elderscrolls #skyrimfollowers")
    return "\n\n".join(partes)


def recorta(T, k, gracias=None):
    """< 5 000 bytes: si no cabe, quita fuentes del final hasta que quepa."""
    f = list(FUENTES)
    while len(desc(T, k, f, gracias).encode("utf-8")) > 4500 and len(f) > 6:
        f = f[:-1]
    return desc(T, k, f, gracias)


Y = {
    "titulo": "15 SEGUIDORES de Skyrim que NUNCA debes llevar contigo",
    "titulos_alternativos": ["Skyrim: 15 seguidores que NUNCA debes llevar", "Los 15 PEORES seguidores de Skyrim"],
    "descripcion": recorta(ES, 0, GRACIAS),
    "etiquetas": ["skyrim seguidores", "peores seguidores skyrim", "skyrim serana", "skyrim ciceron", "skyrim mercenarios", "skyrim teldryn sero",
                  "skyrim nivel maximo seguidores", "skyrim hermandad oscura", "skyrim dawnguard", "skyrim errores", "skyrim en español",
                  "elder scrolls", "cronicas de tamriel"],
    "categoria": 20, "idioma": "es", "idioma_audio": "es",
    "miniatura": "salida/miniatura.jpg", "subtitulos": "salida/tes_seguidores_nunca.srt", "monetizado": True,
    "idiomas": {
        "en-US": {"titulo": "15 Skyrim FOLLOWERS you should NEVER take with you", "descripcion": recorta(EN, 1),
                  "miniatura": "salida/miniatura_en.jpg"},
        "pt-BR": {"titulo": "15 SEGUIDORES de Skyrim que você NUNCA deve levar", "descripcion": recorta(PT, 2),
                  "miniatura": "salida/miniatura_pt.jpg"},
        "ar": {"titulo": "15 مرافقًا في Skyrim لا تأخذهم معك أبدًا", "descripcion": recorta(AR, 3), "miniatura": "salida/miniatura_ar.jpg"},
    },
}
json.dump(Y, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k, v in [("es", Y)] + list(Y["idiomas"].items()):
    print(k, len(v["titulo"]), "car. título ·", len(v["descripcion"].encode("utf-8")), "bytes desc.")
