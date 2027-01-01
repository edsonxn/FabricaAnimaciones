# -*- coding: utf-8 -*-
"""Ficha de YouTube del capítulo 3 → youtube.json. python ficha_yt.py. Los capítulos salen de lo que dura cada escena YA MONTADA (render/escenaN.mp4, o el borrador si aún no hay final); si falta alguna, no escribe nada."""
import json, os, subprocess, sys
def dura(n):
    for s in ("final", "borrador"):
        p = f"render/escena{n}{'' if s == 'final' else '_borrador'}.mp4"
        if os.path.exists(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout), s
    sys.exit(f"falta la escena {n}: no escribo la ficha")
D = [dura(n) for n in range(1, 13)]; T = [sum(d for d, _ in D[:i]) for i in range(12)]; mm = lambda t: f"{int(t) // 60}:{int(t) % 60:02d}"
CAP = dict(
 es=["El nombre", "Aceptar sin leer", "La fila del jabalí", "Ya vengo", "Peones vagos", "Necesidad", "Yo conozco el camino", "Jala nada más uno", "La última y me voy", "El nivel 60 que ayuda", "Dormido sobre el teclado", "El premio"],
 en=["The name", "Accept without reading", "The boar line", "Be right back", "Lazy peons", "Need", "I know the way", "Pull just one", "Last one and I'm off", "The helpful level 60", "Asleep on the keyboard", "The reward"])
caps = lambda k: "\n".join(f"{mm(t)} {c}" for t, c in zip(T, CAP[k]))
URL = "https://www.wowhead.com/classic/"
ES = f"""Thralldos solo va a hacer una misión y se duerme. Una. Cuarenta orcos ya están formados para el mismo jabalí.

«Una más y me duermo» es un episodio de COMEDIA animada en 3D sobre lo que le pasa a cualquiera que empieza un orco en World of Warcraft Clásico. No es un video oficial ni una guía. Si nunca has jugado, se entiende igual.

QUÉ ES REAL Y QUÉ INVENTAMOS
• Del juego: el Valle de los Retos, Kaltunk, los jabalíes, los peones que se duermen, Yarrog Sombrarruina, su cueva y los pantalones rasgados que te dan por matarlo.
• Nuestro: Thralldos, Tomasgarcia, Viejosabio, Miomio, Curita, Zog, Sinsueño y todo lo que dicen.

CAPÍTULOS
{caps('es')}

LA MISIÓN EN EL JUEGO
Medallón del Filo Ardiente: {URL}es/quest=794

Voces generadas con inteligencia artificial.
Personajes, escenarios y música: World of Warcraft (Blizzard Entertainment). Obra de aficionados, independiente y sin afiliación ni respaldo de Blizzard Entertainment.

¿A qué hora dijiste «una más y me duermo», y a qué hora te dormiste? Confiésalo en los comentarios.
#WoWClassic #WorldofWarcraft #NadieLeeLaMisión"""
EN = f"""Thralldos is doing one quest and going to bed. Just one. Forty orcs are already in line for the same boar.

"One More and I'm Going to Bed" is an animated 3D COMEDY episode about what happens to anyone who starts an orc in World of Warcraft Classic. It is not an official video or a guide. You don't need to have played the game. Audio in English and Spanish: pick yours in the video settings.

WHAT IS REAL AND WHAT WE MADE UP
• From the game: the Valley of Trials, Kaltunk, the boars, the sleeping peons, Yarrog Baneshadow, his cave and the Ripped Pants you get for killing him.
• Ours: Thralldos, Tomasgarcia, Viejosabio, Miomio, Curita, Zog, Sinsueño and everything they say.

CHAPTERS
{caps('en')}

THE QUEST IN THE GAME
Burning Blade Medallion: {URL}quest=794

Voices generated with artificial intelligence.
Characters, locations and music: World of Warcraft (Blizzard Entertainment). Independent fan work, not affiliated with or endorsed by Blizzard Entertainment.

What time did you say "one more and I'm going to bed", and what time was it when you did? Confess in the comments.
#WoWClassic #WorldofWarcraft"""
M = "salida/miniatura_en.jpg"
J = dict(titulo="40 orcos hacen fila para matar UN jabalí", titulos_alternativos=["Una más y me duermo: la noche de un orco nivel 1", "Solo iba a hacer UNA misión y me dormía"], descripcion=ES,
 etiquetas=["world of warcraft", "wow classic", "wow clásico", "orcos", "horda", "valle de los retos", "valley of trials", "durotar", "peones vagos", "jabalí", "humor wow", "comedia warcraft", "parodia wow", "wow en español", "serie animada", "animación 3d", "misiones de wow", "nadie lee la misión", "una más y me duermo"],
 categoria=24, idioma="es", idioma_audio="es", miniatura="salida/miniatura.jpg", subtitulos="salida/una_mas_y_me_duermo_MASTER.srt",
 idiomas={"en": dict(titulo="40 Orcs Line Up to Kill ONE Boar", descripcion=EN, miniatura=M), "en-US": dict(titulo="40 Orcs Line Up to Kill ONE Boar", descripcion=EN, miniatura=M),
  "pt-BR": dict(titulo="40 orcs fazem fila para matar UM javali", miniatura=M, descripcion=f"Thralldos só vai fazer uma missão e dormir. Uma. Quarenta orcs já estão na fila para o mesmo javali.\n\nEpisódio de COMÉDIA animada em 3D sobre o que acontece com todo mundo que começa um orc em World of Warcraft Classic. Não é um vídeo oficial nem um guia. Você não precisa ter jogado. Falado em espanhol.\n\nO vale, os javalis, os peões dorminhocos e a recompensa são do jogo. O grupo e os diálogos são invenção nossa.\n\nA missão no jogo: {URL}quest=794\n\nVozes geradas com inteligência artificial.\nPersonagens, cenários e música: World of Warcraft (Blizzard Entertainment). Obra de fãs, independente, sem vínculo com a Blizzard Entertainment.\n#WoWClassic #WorldofWarcraft"),
  "ru": dict(titulo="40 орков стоят в очереди за ОДНИМ кабаном", miniatura=M, descripcion=f"Траллдос сделает всего одно задание и пойдёт спать. Одно. Сорок орков уже стоят в очереди за тем же кабаном.\n\nКОМЕДИЙНАЯ 3D-история о том, что бывает с каждым, кто начинает играть орком в World of Warcraft Classic. Это не официальное видео и не руководство. Знать игру не обязательно. Озвучка на испанском.\n\nДолина, кабаны, спящие батраки и награда взяты из игры. Группа и диалоги придуманы нами.\n\nЗадание в игре: {URL}quest=794\n\nГолоса созданы искусственным интеллектом.\nПерсонажи, локации и музыка: World of Warcraft (Blizzard Entertainment). Независимая фанатская работа, не связанная с Blizzard Entertainment.\n#WoWClassic #WorldofWarcraft"),
  "id": dict(titulo="40 Orc Antre Demi Membunuh SATU Babi Hutan", miniatura=M, descripcion=f"Thralldos cuma mau mengerjakan satu quest, lalu tidur. Satu saja. Empat puluh orc sudah antre untuk babi hutan yang sama.\n\nEpisode KOMEDI animasi 3D tentang apa yang dialami semua orang saat memulai orc di World of Warcraft Classic. Ini bukan video resmi dan bukan panduan. Kamu tidak perlu pernah memainkannya. Berbahasa Spanyol.\n\nLembah, babi hutan, peon yang tertidur, dan hadiahnya berasal dari game. Kelompok dan dialognya rekaan kami.\n\nQuest di dalam game: {URL}quest=794\n\nSuara dibuat dengan kecerdasan buatan.\nKarakter, lokasi, dan musik: World of Warcraft (Blizzard Entertainment). Karya penggemar independen, tidak berafiliasi dengan Blizzard Entertainment.\n#WoWClassic #WorldofWarcraft"),
  "ar": dict(titulo="40 أورك في طابور لقتل خنزير بري واحد", miniatura=M, descripcion=f"سينجز Thralldos مهمة واحدة فقط ثم ينام. واحدة. أربعون أورك يقفون في الطابور من أجل الخنزير البري نفسه.\n\nحلقة كوميدية ثلاثية الأبعاد عما يحدث لكل من يبدأ بشخصية أورك في World of Warcraft Classic. هذا ليس فيديو رسميًا ولا دليلًا للعبة، ولا تحتاج إلى أن تكون قد لعبتها. الحوار بالإسبانية.\n\nالوادي والخنازير البرية والعمال النائمون والمكافأة من اللعبة. أما المجموعة والحوارات فمن تأليفنا.\n\nالمهمة في اللعبة: {URL}quest=794\n\nالأصوات مولّدة بالذكاء الاصطناعي.\nالشخصيات والمواقع والموسيقى: World of Warcraft (Blizzard Entertainment). عمل مستقل من المعجبين، غير تابع لشركة Blizzard Entertainment.\n#WoWClassic #WorldofWarcraft")})
assert all(len(x["titulo"]) <= 60 for x in [J, *J["idiomas"].values()]); json.dump(J, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); print("ficha lista ·", "todo final" if all(s == "final" for _, s in D) else "OJO: con borradores, volver a correrla al final"); print(caps("es"))
