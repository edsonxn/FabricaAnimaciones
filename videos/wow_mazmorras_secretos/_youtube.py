# -*- coding: utf-8 -*-
"""Arma youtube.json (6 idiomas) con los capítulos tomados de timeline.json. Correr desde esta carpeta después de `tiempo`, y otra vez con CREDITOS lleno.
Nombres de mazmorras: oficiales de cada idioma (tooltips de zona de Wowhead Forever, 1-ene-2027); en id y ar se queda el inglés."""
import ast, json, os, re
CREDITOS = []      # canales de los clips usados: se llena al cerrar los clips
ORDEN = ["gancho"] + [f"p{n}" for n in range(20, 12, -1)] + ["critica"] + [f"p{n}" for n in range(12, 0, -1)] + ["cierre"]
EN = ["The Hall of Thanes · Alliance", "Wailing Caverns", "Blackfathom Deeps", "Excavation Site: Wetlands", "Scarlet Monastery: the Cathedral", "Lower Blackrock Spire", "The Temple of Atal'Hakkar: the statue order", "Zul'Farrak", "Scholomance", "Krol'dok Stronghold", "Upper Blackrock Spire", "The Shaper's Terrace", "Uldaman", "Blackmaw Hold", "Blackrock Depths: the Black Vault", "Stratholme", "The Drowned City", "Ruins of Lordaeron", "Alcaz Prison", "City of Dalaran"]
N = {  # (gancho, puestos 20..1, correo, cierre)
 "es": ("El libro que casi todos borran", ["Salón de Señores Feudales · Alianza", "Cuevas de los Lamentos", "Cavernas de Brazanegra", "Sitio de Excavación de Los Humedales", "Monasterio Escarlata: la Catedral", "Cumbre inferior de Roca Negra", "Templo de Atal'Hakkar: el orden de las estatuas", "Zul'Farrak", "Scholomance", "Bastión de Krol'dok", "Cumbre superior de Roca Negra", "El Bancal del Creador", "Uldaman", "Bastión Faucenegra", "Profundidades de Roca Negra: la Cámara Negra", "Stratholme", "La Ciudad Anegada", "Ruinas de Lordaeron", "Prisión de Alcaz", "Ciudad de Dalaran"], "Llegó correo", "¿Cuál hiciste primero?"),
 "en-US": ("The book almost everyone deletes", EN, "We've got mail", "Which one did you do first?"),
 "pt-BR": ("O livro que quase todo mundo apaga", ["Salão dos Thanes · Aliança", "Caverna Ululante", "Profundezas Negras", "Sítio de Escavação: Pantanal", "Monastério Escarlate: a Catedral", "Pico da Rocha Negra Inferior", "Templo de Atal'Hakkar: a ordem das estátuas", "Zul'Farrak", "Scolomântia", "Fortaleza de Krol'Dok", "Pico da Rocha Negra Superior", "O Terraço do Moldador", "Uldaman", "Gruta Bocanera", "Abismo Rocha Negra: a Black Vault", "Stratholme", "A Cidade Afogada", "Ruínas de Lordaeron", "Prisão de Alcaz", "Dalaran"], "Chegou correio", "Qual você fez primeiro?"),
 "id": ("Buku yang hampir semua orang hapus", ["The Hall of Thanes · Alliance", "Wailing Caverns", "Blackfathom Deeps", "Excavation Site: Wetlands", "Scarlet Monastery: Cathedral", "Lower Blackrock Spire", "The Temple of Atal'Hakkar: urutan patung", "Zul'Farrak", "Scholomance", "Krol'dok Stronghold", "Upper Blackrock Spire", "The Shaper's Terrace", "Uldaman", "Blackmaw Hold", "Blackrock Depths: Black Vault", "Stratholme", "The Drowned City", "Ruins of Lordaeron", "Alcaz Prison", "City of Dalaran"], "Ada surat masuk", "Mana yang kamu selesaikan dulu?"),
 "ru": ("Книга, которую почти все удаляют", ["Чертоги танов · Альянс", "Пещеры Стенаний", "Непроглядная Пучина", "Раскопки: Болотина", "Монастырь Алого ордена: собор", "Вершина Черной горы: нижняя часть", "Храм Атал'Хаккара: порядок статуй", "Зул'Фаррак", "Некроситет", "Крепость Крол'док", "Вершина Черной горы: верхняя часть", "Терраса Создателя", "Ульдаман", "Крепость Черночревов", "Глубины Черной горы: Black Vault", "Стратхольм", "Затонувший город", "Руины Лордерона", "Тюрьма Алькац", "Даларан"], "Пришла почта", "Что вы прошли первым?"),
 "ar": ("الكتاب الذي يحذفه الجميع تقريبًا", ["‏The Hall of Thanes · Alliance", "‏Wailing Caverns", "‏Blackfathom Deeps", "‏Excavation Site: Wetlands", "كاتدرائية Scarlet Monastery", "‏Lower Blackrock Spire", "‏The Temple of Atal'Hakkar: ترتيب التماثيل", "‏Zul'Farrak", "‏Scholomance", "‏Krol'dok Stronghold", "‏Upper Blackrock Spire", "‏The Shaper's Terrace", "‏Uldaman", "‏Blackmaw Hold", "‏Blackrock Depths: Black Vault", "‏Stratholme", "‏The Drowned City", "‏Ruins of Lordaeron", "‏Alcaz Prison", "‏City of Dalaran"], "وصلنا بريد", "أيها أنهيت أولًا؟"),
}
T = {"es": "20 MAZMORRAS de WoW Forever y lo que ESCONDEN", "en-US": "20 WoW Forever DUNGEONS and what they HIDE", "pt-BR": "20 MASMORRAS de WoW Forever e o que ESCONDEM", "id": "20 DUNGEON WoW Forever dan RAHASIA di dalamnya", "ru": "20 ПОДЗЕМЕЛИЙ WoW Forever и что они СКРЫВАЮТ", "ar": "20 زنزانة في WoW Forever وما تخفيه من أسرار"}
ABRE = {
 "es": "En la última sala del Castillo de Colmillo Oscuro hay un libro sobre una mesa. Casi todos lo dejan ahí, y ese libro abre un jefe en otra mazmorra. Estas son 20 mazmorras de World of Warcraft Forever y lo que tu grupo se salta por ir con prisa: jefes que hay que invocar, cuartos detrás de una antorcha, una planta con hambre y dos portales de banda que no abren. Cada secreto con su lugar y lo que te llevas.",
 "en-US": "In the last room of Shadowfang Keep there's a book on a table. Almost everyone leaves it there, and that book unlocks a boss in another dungeon. These are 20 World of Warcraft Forever dungeons and what your group skips because it's in a hurry: bosses you have to summon, rooms behind a torch, a hungry plant and two raid portals that won't open. Every secret with its location and what you get out of it.",
 "pt-BR": "Na última sala da Bastilha da Presa Negra há um livro sobre uma mesa. Quase todo mundo o deixa ali, e esse livro libera um chefe em outra masmorra. Estas são 20 masmorras de World of Warcraft Forever e o que o seu grupo pula por causa da pressa: chefes que precisam ser invocados, salas atrás de uma tocha, uma planta com fome e dois portais de raide que não abrem. Cada segredo com o lugar e o que você ganha.",
 "id": "Di ruang terakhir Shadowfang Keep ada sebuah buku di atas meja. Hampir semua orang membiarkannya, padahal buku itu membuka bos di dungeon lain. Inilah 20 dungeon World of Warcraft Forever dan hal yang dilewatkan grupmu karena terburu-buru: bos yang harus dipanggil, ruangan di balik obor, tanaman yang lapar, dan dua portal raid yang tidak bisa dibuka. Setiap rahasia lengkap dengan lokasi dan hadiahnya.",
 "ru": "В последнем зале Крепости Темного Клыка на столе лежит книга. Почти все оставляют её там, а эта книга открывает босса в другом подземелье. Вот 20 подземелий World of Warcraft Forever и то, что ваша группа пропускает в спешке: боссы, которых нужно призвать, комнаты за факелом, голодное растение и два рейдовых портала, которые не открываются. Каждый секрет — с местом и наградой.",
 "ar": "في القاعة الأخيرة من Shadowfang Keep كتاب على طاولة. يتركه الجميع تقريبًا، مع أنه يفتح زعيمًا في زنزانة أخرى. هذه 20 زنزانة في World of Warcraft Forever وما يفوّته فريقك بسبب العجلة: زعماء يجب استدعاؤهم، وغرف خلف شعلة، ونبتة جائعة، وبوابتا غارات لا تُفتحان. لكل سر موقعه وما تحصل عليه منه.",
}
CAP = {"es": "CAPÍTULOS", "en-US": "CHAPTERS", "pt-BR": "CAPÍTULOS", "id": "BAB", "ru": "ГЛАВЫ", "ar": "الفصول"}
ATAJOS, PREMIOS, RUTA = "https://youtu.be/MiFDg2aHIl4", "https://youtu.be/MNY1NqLXvKs", "https://youtu.be/Rcu_3ztFANk"
LIGAS = {
 "es": f"Los 12 atajos que ahorran horas: {ATAJOS}\nLos 10 premios ocultos: {PREMIOS}\nLa RUTA del 1 al 60, zona por zona: {RUTA}",
 "en-US": f"12 shortcuts that save hours: {ATAJOS}\n10 hidden rewards: {PREMIOS}\nThe 1-60 ROUTE, zone by zone: {RUTA}",
 "pt-BR": f"12 atalhos que poupam horas: {ATAJOS}\n10 prêmios ocultos: {PREMIOS}\nA ROTA do 1 ao 60, zona por zona: {RUTA}",
 "id": f"12 jalan pintas yang menghemat berjam-jam: {ATAJOS}\n10 hadiah tersembunyi: {PREMIOS}\nRUTE 1-60, zona demi zona: {RUTA}",
 "ru": f"12 коротких путей, экономящих часы: {ATAJOS}\n10 скрытых наград: {PREMIOS}\nМАРШРУТ 1-60 по зонам: {RUTA}",
 "ar": f"12 طريقًا مختصرًا يوفر الساعات: {ATAJOS}\n10 مكافآت مخفية: {PREMIOS}\nالمسار من 1 إلى 60 منطقة بمنطقة: {RUTA}",
}
CIERRA = {
 "es": "¿Cuál hiciste primero? ¿Y qué secreto de mazmorra faltó? Escríbelo: los mejores entran a la próxima lista, con tu nombre.",
 "en-US": "Which one did you do first, and which dungeon secret did we miss? Tell us in the comments. Narrated in Spanish and English: pick your audio track.",
 "pt-BR": "Qual você fez primeiro? E qual segredo de masmorra faltou? Escreva nos comentários.",
 "id": "Mana yang kamu selesaikan dulu? Rahasia dungeon apa yang terlewat? Tulis di komentar.",
 "ru": "Что вы прошли первым? И какой секрет подземелий мы пропустили? Напишите в комментариях.",
 "ar": "أيها أنهيت أولًا؟ وأي سر من أسرار الزنزانات نسيناه؟ اكتبه في التعليقات.",
}
GRACIAS = "Gracias a @josufernandez1905, @jonathansancheztoledano5424, @kirebor, @frezzer33 y @AlejandroGarciaMartinez-b2i1f por comentar; y a @flownranger por la crítica, que también leemos."


def musica():
    """Los temas que nombra LYRIA.tramos (guion.py), con su enlace y canal (TEMAS y _NOTA de musica_wow.py)."""
    s = open("musica_wow.py", encoding="utf8").read(); g = open("guion.py", encoding="utf8").read()
    lee = lambda n: ast.literal_eval(re.search(rf"^{n} = (\{{.*?\}})", s, re.S | re.M).group(1))
    TEMAS, NOTA = lee("TEMAS"), lee("_NOTA")
    notas = re.findall(r"\(\[[^\]]*\], [\"']([^\"']+)[\"']\)", g[g.index("LYRIA = dict("):])
    return "\n".join(f"- {TEMAS[i][0]} — https://youtu.be/{i} ({TEMAS[i][1]})" for i in dict.fromkeys(NOTA[n] for n in notas))


def tiempos():
    t = {e["id"]: e["frases"][0]["t0"] for e in json.load(open("timeline.json", encoding="utf8"))["escenas"]}
    assert list(t) == ORDEN, "el orden de timeline.json cambió"
    t["gancho"] = 0
    return [t[e] for e in ORDEN]


def texto(l, ts):
    ini, p, pausa, fin = N[l]
    nom = [ini] + [f"#{20 - i} {x}" for i, x in enumerate(p[:8])] + [pausa] + [f"#{12 - i} {x}" for i, x in enumerate(p[8:])] + [fin]
    assert len(nom) == len(ORDEN), (l, len(nom))
    caps = "\n".join(f"{int(t) // 60}:{int(t) % 60:02d} {n}" for t, n in zip(ts, nom))
    b = [ABRE[l], LIGAS[l]] + ([GRACIAS] if l == "es" else []) + [f"{CAP[l]}\n{caps}", CIERRA[l]]
    b.append("Música (banda sonora original de World of Warcraft, © Blizzard Entertainment):\n" + musica() if l == "es" else "MUSIC: original soundtrack of World of Warcraft, © Blizzard Entertainment.")
    if CREDITOS: b.append("GAMEPLAY: " + " · ".join(sorted(CREDITOS, key=str.lower)))
    return "\n\n".join(b + ["#WoWForever #WorldofWarcraft #WoWClassic"])


if __name__ == "__main__":
    ts = tiempos() if os.path.exists("timeline.json") else [60 * i for i in range(len(ORDEN))]
    m = json.load(open("../wow_atajos/youtube.json", encoding="utf8"))
    for l, x in T.items(): assert len(x) <= 60, l
    j = {**m, "subtitulos": "salida/20_MAZMORRAS_de_WoW_Forever_y_lo_que_ESCONDEN.srt", "titulo": T["es"], "titulos_alternativos": ["20 SECRETOS en las MAZMORRAS de WoW Forever", "20 MAZMORRAS de WoW Forever que NO terminaste"], "descripcion": texto("es", ts),
         "etiquetas": ["wow forever", "world of warcraft forever", "wow forever mazmorras", "wow forever secretos", "wow forever guia", "mazmorras wow classic", "ciudad de dalaran wow", "prision de alcaz", "templo de atal'hakkar", "ruinas de lordaeron", "jefes secretos wow", "wow classic", "wow en español", "cronicas de warcraft"],
         "monetizado": True,
         "idiomas": {l: {"titulo": T[l], "descripcion": texto(l, ts), "miniatura": f"salida/miniatura_{l.split('-')[0]}.jpg"} for l in T if l != "es"}}
    json.dump(j, open("youtube.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
    print("youtube.json", "con tiempos reales" if os.path.exists("timeline.json") else "con tiempos DE MENTIRA (falta timeline)", {l: (len(T[l]), len(texto(l, ts)), len(texto(l, ts).encode())) for l in N}, "créditos", len(CREDITOS))
