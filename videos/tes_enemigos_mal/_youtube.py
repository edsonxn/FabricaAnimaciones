# -*- coding: utf-8 -*-
"""Arma youtube.json (ES + en-US, pt-BR, ar, §R70) con CAPÍTULOS del timeline.json real y los créditos de GAMEPLAY de
fuentes.json. Correr tras `medios`/`bajar` y otra vez tras el render final.   python _youtube.py"""
import json
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))
YERMO = "https://www.youtube.com/channel/UClZr07HzwBSQbMgOvdSej_w"
UESP = "https://en.uesp.net/wiki/Skyrim:"
FUENTES = ["Dragon", "Ebony_Warrior", "Gargoyle", "Troll", "Dwarven_Automatons", "Dragon_Priest", "Falmer", "Spriggan", "Sabre_Cat",
           "Vampire", "Chaurus", "Wispmother", "Daedra", "Draugr", "Mehrunes%27_Razor"]

CAP = {  # id de escena → (es, en, pt, ar)
    "intro": ("15 enemigos que llevas años matando mal", "15 enemies you've been killing wrong", "15 inimigos que você mata errado", "15 عدوًا تقتلهم بطريقة خاطئة"),
    "p15": ("#15 Draugr", "#15 Draugr", "#15 Draugr", "#15 Draugr"),
    "p14": ("#14 Atronach de las llamas", "#14 Flame Atronach", "#14 Atronach de Fogo", "#14 Flame Atronach"),
    "p13": ("#13 Madre fatua", "#13 Wispmother", "#13 Wispmother", "#13 Wispmother"),
    "p12": ("#12 Cascarudo", "#12 Chaurus", "#12 Chaurus", "#12 Chaurus"),
    "p11": ("#11 Esfera enana", "#11 Dwarven Sphere", "#11 Esfera anã", "#11 Dwarven Sphere"),
    "p10": ("#10 Vampiro", "#10 Vampire", "#10 Vampiro", "#10 مصاص الدماء"),
    "p9": ("#9 Gato sable", "#9 Sabre Cat", "#9 Tigre-dentes-de-sabre", "#9 Sabre Cat"),
    "p8": ("#8 Spriggan", "#8 Spriggan", "#8 Spriggan", "#8 Spriggan"),
    "p7": ("#7 Falmer", "#7 Falmer", "#7 Falmer", "#7 Falmer"),
    "p6": ("#6 Sacerdote dragón", "#6 Dragon Priest", "#6 Sacerdote do Dragão", "#6 كاهن التنين"),
    "p5": ("#5 Centurión enano", "#5 Dwarven Centurion", "#5 Centurião anão", "#5 Dwarven Centurion"),
    "p4": ("#4 Trol", "#4 Troll", "#4 Troll", "#4 الترول"),
    "campana": ("Una pausa corta", "A short break", "Uma pausa curta", "استراحة قصيرة"),
    "p3": ("#3 Gárgola", "#3 Gargoyle", "#3 Gárgula", "#3 الغرغول"),
    "p2": ("#2 Guerrero de ébano", "#2 Ebony Warrior", "#2 Guerreiro de Ébano", "#2 Ebony Warrior"),
    "p1": ("#1 Dragón", "#1 Dragon", "#1 Dragão", "#1 التنين"),
    "cierre": ("La hoja con los 15 (para captura)", "All 15 on one page (screenshot it)", "Os 15 em uma página (tire um print)", "الخمسة عشر في صفحة واحدة"),
}

IDN = {'intro': '15 musuh yang selama ini salah kamu lawan',
       'p15': '#15 Draugr',
       'p14': '#14 Flame Atronach',
       'p13': '#13 Wispmother',
       'p12': '#12 Chaurus',
       'p11': '#11 Dwarven Sphere',
       'p10': '#10 Vampir',
       'p9': '#9 Sabre Cat',
       'p8': '#8 Spriggan',
       'p7': '#7 Falmer',
       'p6': '#6 Dragon Priest',
       'p5': '#5 Dwarven Centurion',
       'p4': '#4 Troll',
       'campana': 'Jeda sebentar',
       'p3': '#3 Gargoyle',
       'p2': '#2 Ebony Warrior',
       'p1': '#1 Naga',
       'cierre': 'Semua 15 dalam satu halaman (screenshot saja)'}
CAP = {k: v + (IDN[k],) for k, v in CAP.items()}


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


GRACIAS = ("Tema pedido por @pablo1245. Gracias también a @thunderking2888, @Milo1192, @pirulotropical6680, @andresriascos7013 y "
           "@zuko5239 por comentar; y a @gotikkk, @gavy75 y @Ozzymandiazz23 por las críticas, que también leemos.")

ES = dict(
    intro="En Skyrim hay un enemigo completamente ciego, y tú apagas la antorcha para que no te vea. Hay otro que se cura cada vez que te "
          "alejas a tomarte una poción. Estos son 15 enemigos de Skyrim que llevas años matando mal: lo que haces, lo que funciona, a qué "
          "elemento es inmune cada uno y dónde ponerte. Sin mods y sin subir ni un nivel. Y el número uno lo has matado cien veces, "
          "siempre desde el peor sitio.",
    cierre="¿Con cuál llevabas años haciéndolo mal? Déjalo en los comentarios: leemos todos, uno por uno.",
    promo=f"¿Prefieres monstruos con más radiación? Nuestro canal hermano RADIO YERMO es todo Fallout → {YERMO}",
    cap="CAPÍTULOS", fue="FUENTES:", mus="MÚSICA: banda sonora oficial de The Elder Scrolls V: Skyrim (Jeremy Soule).",
    gp="GAMEPLAY DE: ", gp2=". Gracias a todos los creadores.")
EN = dict(
    intro="There is an enemy in Skyrim that is completely blind, and you put out your torch so it can't see you. Another one heals every "
          "time you back off to drink a potion. These are 15 Skyrim enemies you have been killing wrong for years: what you do, what "
          "actually works, what each one is immune to and where to stand. No mods, no extra levels. And number one you have killed a "
          "hundred times, always from the worst possible spot.",
    cierre="Which one were you doing wrong? Narrated in Spanish; every comment gets read.",
    promo=f"Prefer your monsters with more radiation? Our sister channel RADIO YERMO is all Fallout (in Spanish) → {YERMO}",
    cap="CHAPTERS", fue="SOURCES:", mus="MUSIC: official soundtrack of The Elder Scrolls V: Skyrim (Jeremy Soule).",
    gp="GAMEPLAY BY: ", gp2=". Thanks to every creator.")
PT = dict(
    intro="Em Skyrim há um inimigo completamente cego, e você apaga a tocha para ele não te ver. Outro se cura toda vez que você se afasta "
          "para tomar uma poção. Estes são 15 inimigos de Skyrim que você mata errado há anos: o que você faz, o que funciona, a que "
          "elemento cada um é imune e onde se posicionar. Sem mods e sem subir nenhum nível. E o número um você já matou cem vezes, "
          "sempre do pior lugar possível.",
    cierre="Qual deles você fazia errado? Narrado em espanhol; lemos todos os comentários. Obrigado, Brasil!",
    promo=f"Prefere monstros com mais radiação? Nosso canal irmão RADIO YERMO é todo Fallout (em espanhol) → {YERMO}",
    cap="CAPÍTULOS", fue="FONTES:", mus="MÚSICA: trilha sonora oficial de The Elder Scrolls V: Skyrim (Jeremy Soule).",
    gp="GAMEPLAY DE: ", gp2=". Obrigado a todos os criadores.")
AR = dict(
    intro="في Skyrim عدو أعمى تمامًا، وأنت تطفئ المشعل كي لا يراك. وعدو آخر يشفى كلما ابتعدت لتشرب جرعة. هؤلاء 15 عدوًا في Skyrim تقتلهم "
          "بطريقة خاطئة منذ سنوات: ماذا تفعل أنت، وما الذي ينجح فعلًا، وما العنصر الذي لا يؤثر في كل واحد، وأين تقف. بلا مودات وبلا رفع "
          "أي مستوى. ورقم واحد قتلته مئة مرة، ودائمًا من أسوأ مكان.",
    cierre="أيّهم كنت تقاتله بطريقة خاطئة؟ السرد باللغة الإسبانية؛ نقرأ كل التعليقات.",
    promo=f"تفضّل وحوشًا بإشعاع أكثر؟ قناتنا الشقيقة RADIO YERMO كلها عن Fallout (بالإسبانية) ← {YERMO}",
    cap="الفصول", fue="المصادر:", mus="الموسيقى: الموسيقى الرسمية للعبة The Elder Scrolls V: Skyrim (جيريمي سول).",
    gp="لقطات اللعب من: ", gp2=". شكرًا لكل صنّاع المحتوى.")

IN = dict(
    intro="Di Skyrim ada musuh yang benar-benar buta, tapi kamu malah mematikan obor supaya tidak terlihat. Ada juga yang sembuh setiap kali "
          "kamu mundur untuk minum potion. Inilah 15 musuh Skyrim yang bertahun-tahun salah kamu lawan: apa yang kamu lakukan, apa yang "
          "benar-benar ampuh, elemen apa yang tidak mempan, dan di mana harus berdiri. Tanpa mod dan tanpa naik level. Dan nomor satu "
          "sudah kamu bunuh seratus kali, selalu dari posisi terburuk.",
    cierre="Musuh mana yang selama ini salah kamu lawan? Narasi dalam bahasa Spanyol; semua komentar kami baca.",
    promo=f"Lebih suka monster dengan radiasi? Kanal saudara kami RADIO YERMO khusus Fallout (bahasa Spanyol) → {YERMO}",
    cap="BAB", fue="SUMBER:", mus="MUSIK: soundtrack resmi The Elder Scrolls V: Skyrim (Jeremy Soule).",
    gp="GAMEPLAY DARI: ", gp2=". Terima kasih kepada semua kreator.")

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
    while len(desc(T, k, f, gracias).encode("utf-8")) > 4500 and len(f) > 6:
        f = f[:-1]
    return desc(T, k, f, gracias)


Y = {
    "titulo": "15 enemigos de Skyrim que llevas AÑOS matando MAL",
    "titulos_alternativos": ["Skyrim: 15 enemigos que llevas AÑOS matando MAL", "15 enemigos de Skyrim y su punto DÉBIL"],
    "descripcion": recorta(ES, 0, GRACIAS),
    "etiquetas": ["skyrim enemigos", "skyrim puntos debiles", "skyrim como matar dragon", "skyrim guerrero de ebano", "skyrim falmer", "skyrim trol",
                  "skyrim centurion enano", "skyrim gargola", "skyrim trucos", "skyrim consejos", "skyrim en español", "elder scrolls",
                  "cronicas de tamriel"],
    "categoria": 20, "idioma": "es", "idioma_audio": "es",
    "miniatura": "salida/miniatura.jpg", "subtitulos": "salida/tes_enemigos_mal.srt", "monetizado": True,
    "idiomas": {
        "en-US": {"titulo": "15 Skyrim ENEMIES you've been killing WRONG", "descripcion": recorta(EN, 1),
                  "miniatura": "salida/miniatura_en.jpg"},
        "pt-BR": {"titulo": "15 INIMIGOS de Skyrim que você mata ERRADO", "descripcion": recorta(PT, 2),
                  "miniatura": "salida/miniatura_pt.jpg"},
        "ar": {"titulo": "15 عدوًا في Skyrim تقتلهم بطريقة خاطئة", "descripcion": recorta(AR, 3), "miniatura": "salida/miniatura_ar.jpg"},
        "id": {"titulo": "15 MUSUH Skyrim yang bertahun-tahun SALAH kamu lawan", "descripcion": recorta(IN, 4),
               "miniatura": "salida/miniatura_id.jpg"},
    },
}
json.dump(Y, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k, v in [("es", Y)] + list(Y["idiomas"].items()):
    print(k, len(v["titulo"]), "car. título ·", len(v["descripcion"].encode("utf-8")), "bytes desc.")
