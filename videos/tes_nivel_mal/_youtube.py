# -*- coding: utf-8 -*-
"""Arma youtube.json (ES + en-US, pt-BR, ar, §R70) con CAPÍTULOS del timeline.json real y los créditos de GAMEPLAY de
fuentes.json. Correr tras `medios`/`bajar` y otra vez tras el render final.   python _youtube.py"""
import json
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))
YERMO = "https://www.youtube.com/@RadioYermo"
UESP = "https://en.uesp.net/wiki/Skyrim:"
FUENTES = ["Leveling", "Destruction", "Trainers", "Speech", "Restoration", "Conjuration", "Lockpicking", "Heavy_Armor", "Sneak",
           "Smithing", "Followers", "J%27zargo", "Giant%27s_Toe", "Salmon_Roe", "Giant_Camps", "One-handed", "Attributes",
           "At_the_Summit_of_Apocrypha", "Light_Armor", "Block", "Skills", "Archery"]

CAP = {  # id de escena → (es, en, pt, ar)
    "intro": ("15 cosas que haces mal al subir de nivel", "15 things you do wrong when leveling up",
              "15 coisas que você faz errado ao subir de nível", "15 خطأ عند رفع المستوى"),
    "p15": ("#15 Vender todo de golpe", "#15 Selling the whole stack", "#15 Vender tudo de uma vez", "#15 بيع كل شيء دفعة واحدة"),
    "p14": ("#14 Curarte con la vida llena", "#14 Healing at full health", "#14 Curar-se com a vida cheia", "#14 العلاج والصحة ممتلئة"),
    "p13": ("#13 Invocar al aire", "#13 Summoning at nothing", "#13 Invocar para o nada", "#13 الاستدعاء بلا عدو"),
    "p12": ("#12 Abrir cerraduras legendaria", "#12 Making Lockpicking legendary", "#12 Tornar Arrombamento lendário",
            "#12 جعل فتح الأقفال أسطوريًا"),
    "p11": ("#11 Mezclar armadura ligera y pesada", "#11 Mixing light and heavy armor", "#11 Misturar armadura leve e pesada",
            "#11 خلط الدرع الخفيف والثقيل"),
    "p10": ("#10 Subir Sigilo con el arco", "#10 Leveling Sneak with a bow", "#10 Subir Furtividade com o arco",
            "#10 رفع التسلل بالقوس"),
    "p9": ("#9 Forjar cosas grandes", "#9 Forging big things", "#9 Forjar coisas grandes", "#9 صنع الأشياء الكبيرة"),
    "p8": ("#8 Llevar siempre al mismo seguidor", "#8 Always the same follower", "#8 Sempre o mesmo seguidor", "#8 نفس المرافق دائمًا"),
    "p7": ("#7 Hacer pociones baratas", "#7 Brewing cheap potions", "#7 Fazer poções baratas", "#7 صنع جرعات رخيصة"),
    "p6": ("#6 Olvidarte de los entrenadores", "#6 Forgetting the trainers", "#6 Esquecer os treinadores", "#6 نسيان المدرّبين"),
    "p5": ("#5 Entrenar con tu mejor espada", "#5 Training with your best sword", "#5 Treinar com sua melhor espada",
           "#5 التدرّب بأفضل سيف"),
    "p4": ("#4 Exprimir la misma habilidad", "#4 Grinding the same skill", "#4 Insistir na mesma habilidade", "#4 تكرار المهارة نفسها"),
    "campana": ("Una pausa corta", "A short break", "Uma pausa curta", "استراحة قصيرة"),
    "p3": ("#3 Subir en cuanto te avisa", "#3 Leveling up right away", "#3 Subir assim que o jogo avisa", "#3 رفع المستوى فورًا"),
    "p2": ("#2 Empezar de cero", "#2 Starting over", "#2 Começar do zero", "#2 البدء من الصفر"),
    "p1": ("#1 Subir Destrucción por el daño", "#1 Leveling Destruction for damage", "#1 Subir Destruição pelo dano",
           "#1 رفع التدمير من أجل الضرر"),
    "cierre": ("¿Cuál hacías tú?", "Which one was yours?", "Qual você fazia?", "أيّها كنت تفعل؟"),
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


GRACIAS = ("Tema pedido por @UnUsuarioMas-97. Gracias también a @RobeFirius69, @haroldjimmy5817, @johanfujiwara1152, @EONJESUS y "
           "@RomediReloj por comentar; y a @ronaldcastelo6212, @MagicLleida y @ApocrifoLeyendas por las críticas, que también "
           "leemos.")

ES = dict(
    intro="Puedes subir Destrucción de 15 a 100 en Skyrim y tu proyectil ígneo seguirá haciendo 25 de daño. Hay clases pagadas que "
          "no te suben nada, seguidores que dejan de crecer sin avisarte y una curación completa que tiras cada vez que subes de "
          "nivel. Estas son 15 cosas que haces mal al subir de nivel en Skyrim, y cómo se hacen bien: Herrería, Alquimia, Sigilo, "
          "Conjuración, armadura, entrenadores y puntos de ventaja. Sin mods y sin consola: así funciona el juego por dentro.",
    cierre="¿Cuál de estas estabas haciendo? Déjalo en los comentarios: leemos todos, uno por uno.",
    promo=f"¿Prefieres subir de nivel con radiación? Nuestro canal hermano RADIO YERMO es todo Fallout → {YERMO}",
    cap="CAPÍTULOS", fue="FUENTES:", mus="MÚSICA: banda sonora oficial de The Elder Scrolls V: Skyrim (Jeremy Soule).",
    gp="GAMEPLAY DE: ", gp2=". Gracias a todos los creadores.")
EN = dict(
    intro="You can take Destruction from 15 to 100 in Skyrim and your Firebolt will still deal 25 damage. There are paid lessons "
          "that teach you nothing, followers that quietly stop growing and a full heal you throw away every time you level up. "
          "These are 15 things you do wrong when leveling up in Skyrim, and how to do them right: Smithing, Alchemy, Sneak, "
          "Conjuration, armor, trainers and perk points. No mods, no console: this is how the game works inside.",
    cierre="Which of these were you doing? Narrated in Spanish; every comment gets read.",
    promo=f"Prefer leveling up with radiation? Our sister channel RADIO YERMO is all Fallout (in Spanish) → {YERMO}",
    cap="CHAPTERS", fue="SOURCES:", mus="MUSIC: official soundtrack of The Elder Scrolls V: Skyrim (Jeremy Soule).",
    gp="GAMEPLAY BY: ", gp2=". Thanks to every creator.")
PT = dict(
    intro="Você pode levar Destruição de 15 a 100 em Skyrim e sua seta de fogo vai continuar causando 25 de dano. Há aulas pagas "
          "que não ensinam nada, seguidores que param de crescer sem avisar e uma cura completa que você joga fora toda vez que "
          "sobe de nível. Estas são 15 coisas que você faz errado ao subir de nível em Skyrim, e como fazer certo: forja, "
          "alquimia, furtividade, conjuração, armadura, treinadores e pontos de vantagem. Sem mods e sem console: é assim que o "
          "jogo funciona por dentro.",
    cierre="Qual destas você estava fazendo? Narrado em espanhol; lemos todos os comentários. Obrigado, Brasil!",
    promo=f"Prefere subir de nível com radiação? Nosso canal irmão RADIO YERMO é todo Fallout (em espanhol) → {YERMO}",
    cap="CAPÍTULOS", fue="FONTES:", mus="MÚSICA: trilha sonora oficial de The Elder Scrolls V: Skyrim (Jeremy Soule).",
    gp="GAMEPLAY DE: ", gp2=". Obrigado a todos os criadores.")
AR = dict(
    intro="يمكنك رفع مهارة التدمير من 15 إلى 100 في Skyrim وستبقى قذيفة النار تُحدث 25 نقطة ضرر فقط. هناك دروس مدفوعة لا تعلّمك "
          "شيئًا، ومرافقون يتوقفون عن التطوّر دون أن يخبرك أحد، وشفاء كامل ترميه في كل مرة ترفع فيها مستواك. هذه 15 خطأ ترتكبه "
          "عند رفع المستوى في Skyrim، وكيف تفعلها بالشكل الصحيح: الحدادة والخيمياء والتسلل والاستدعاء والدروع والمدرّبون. بلا "
          "مودات وبلا كونسول: هكذا تعمل اللعبة من الداخل.",
    cierre="أيّ هذه الأخطاء كنت ترتكب؟ السرد باللغة الإسبانية؛ نقرأ كل التعليقات.",
    promo=f"تفضّل رفع المستوى مع الإشعاع؟ قناتنا الشقيقة RADIO YERMO كلها عن Fallout (بالإسبانية) ← {YERMO}",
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
    partes.append("#skyrim #elderscrolls #skyrimtips")
    return "\n\n".join(partes)


def recorta(T, k, gracias=None):
    """< 5 000 bytes: si no cabe, quita fuentes del final hasta que quepa."""
    f = list(FUENTES)
    while len(desc(T, k, f, gracias).encode("utf-8")) > 4950 and len(f) > 6:
        f = f[:-1]
    return desc(T, k, f, gracias)


Y = {
    "titulo": "15 cosas que haces MAL al subir de NIVEL en Skyrim",
    "titulos_alternativos": ["Skyrim: 15 ERRORES al subir de NIVEL", "Tu mago de Skyrim NO hace más daño: 15 ERRORES"],
    "descripcion": recorta(ES, 0, GRACIAS),
    "etiquetas": ["skyrim subir de nivel", "skyrim subir nivel rapido", "skyrim errores", "skyrim destruccion", "skyrim herreria",
                  "skyrim alquimia", "skyrim sigilo", "skyrim entrenadores", "skyrim seguidores", "skyrim trucos",
                  "skyrim en español", "elder scrolls", "cronicas de tamriel"],
    "categoria": 20, "idioma": "es", "idioma_audio": "es",
    "miniatura": "salida/miniatura.jpg", "subtitulos": "salida/tes_nivel_mal.srt", "monetizado": True,
    "idiomas": {
        "en-US": {"titulo": "15 things you do WRONG when LEVELING UP in Skyrim", "descripcion": recorta(EN, 1),
                  "miniatura": "salida/miniatura_en.jpg"},
        "pt-BR": {"titulo": "15 coisas que você faz ERRADO ao subir de NÍVEL: Skyrim", "descripcion": recorta(PT, 2),
                  "miniatura": "salida/miniatura_pt.jpg"},
        "ar": {"titulo": "15 خطأ ترتكبه عند رفع المستوى في Skyrim", "descripcion": recorta(AR, 3), "miniatura": "salida/miniatura_ar.jpg"},
    },
}
json.dump(Y, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k, v in [("es", Y)] + list(Y["idiomas"].items()):
    print(k, len(v["titulo"]), "car. título ·", len(v["descripcion"].encode("utf-8")), "bytes desc.")
