# -*- coding: utf-8 -*-
"""Arma youtube.json de navi_secretos con los CAPÍTULOS sacados de timeline.json (t0 de cada escena).
    python _youtube.py      (desde la carpeta del video; tras `tiempo`)"""
import json
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))
T = json.load(open("timeline.json", encoding="utf-8"))
t0 = {e["id"]: e["t0"] for e in T["escenas"]}

CAP = {   # id de escena: (es, en, pt, ar, id, ru)
    "intro": ("El hada que iban a borrar", "The fairy they almost deleted", "A fada que iam apagar", "الجنية التي كادوا يحذفونها",
              "Peri yang hampir dihapus", "Фея, которую хотели удалить"),
    "p10": ("10. Las hadas eran un truco", "10. The fairies were a trick", "10. As fadas eram um truque", "10. الجنيات كانت خدعة",
            "10. Para peri itu trik", "10. Феи были трюком"),
    "p9": ("9. El color de Navi", "9. Navi's color", "9. A cor da Navi", "9. لون نافي", "9. Warna Navi", "9. Цвет Нави"),
    "p8": ("8. El juego de Navi sin Navi", "8. The Navi game without Navi", "8. O jogo da Navi sem a Navi",
           "8. لعبة نافي بدون نافي", "8. Game Navi tanpa Navi", "8. Игра Нави без Нави"),
    "p7": ("7. ¿Taya es Navi?", "7. Is Tatl Navi?", "7. A Tatl é a Navi?", "7. هل تاتل هي نافي؟", "7. Apakah Tatl itu Navi?",
           "7. Татл — это Нави?"),
    "p6": ("6. Navi te deja solo", "6. Navi leaves you alone", "6. A Navi te deixa sozinho", "6. نافي تتركك وحدك",
           "6. Navi meninggalkanmu", "6. Нави бросает тебя"),
    "p5": ("5. Miyamoto quería borrarla", "5. Miyamoto wanted her gone", "5. Miyamoto queria apagá-la", "5. مياموتو أراد حذفها",
           "5. Miyamoto ingin menghapusnya", "5. Миямото хотел её убрать"),
    "p4": ("4. Frases que nunca oíste", "4. Lines you never heard", "4. Falas que você nunca ouviu", "4. جمل لم تسمعها أبدًا",
           "4. Kalimat yang tak pernah kau dengar", "4. Фразы, которых ты не слышал"),
    "p3": ("3. La despedida", "3. The goodbye", "3. A despedida", "3. الوداع", "3. Perpisahan", "3. Прощание"),
    "p2": ("2. Celosa de Zelda", "2. Jealous of Zelda", "2. Com ciúmes da Zelda", "2. غيرة من زيلدا", "2. Cemburu pada Zelda",
           "2. Ревность к Зельде"),
    "p1": ("1. La voz que volvió", "1. The voice that returned", "1. A voz que voltou", "1. الصوت الذي عاد", "1. Suara yang kembali",
           "1. Голос, который вернулся"),
    "cierre": ("Tu turno", "Your turn", "Sua vez", "دورك", "Giliranmu", "Твоя очередь"),
}


def mmss(s):
    s = int(s)
    return f"{s // 60}:{s % 60:02d}"


def capitulos(i):
    return "\n".join(f"{mmss(0 if k == 'intro' else t0[k])} {v[i]}" for k, v in CAP.items())


FUENTES = ("Iwata Asks de Ocarina of Time 3D (Nintendo), Ask the Developer vol. 24 del remake (Nintendo, nov-2026), entrevista de "
           "Miyamoto de 1999 (traducción de shmuplations), IGN «The Z-Files» (1997), decompilación de Ocarina of Time (zeldaret), "
           "The Cutting Room Floor (texto sin usar), Zelda Wiki (Hyrule Historia, Encyclopedia, manga de Akira Himekawa), "
           "Zelda Universe, Nerdist y Kotaku.")
ES = ("Navi te gritó «¡Hey! ¡Escucha!» durante todo Ocarina of Time… y su propio creador la quería borrar del juego. Veintiocho años "
      "después, Nintendo hizo las audiciones del remake a ciegas y, sin saberlo, volvió a elegir a alguien de 1998. Hoy te traigo "
      "10 secretos de Navi con su veredicto: real, falso o a medias.\n\nCAPÍTULOS\n" + capitulos(0) +
      "\n\nFUENTES: " + FUENTES + " Lo que no está confirmado se dice así en el video.\n\nIMÁGENES: longplays sin comentario de "
      "Ocarina of Time, Majora's Mask y el remake de Switch 2, y arte oficial vía Zelda Wiki. Música: banda sonora original de "
      "Ocarina of Time (Koji Kondo, Nintendo).\n\n¿Navi era insoportable o la extrañaste en Majora's Mask? Te leo en los "
      "comentarios.\n\n#Zelda #OcarinaOfTime #Navi")
SRC_EN = ("Iwata Asks: Ocarina of Time 3D (Nintendo), Ask the Developer Vol. 24 (Nintendo), Miyamoto's 1999 interview "
          "(shmuplations), IGN «The Z-Files» (1997), the zeldaret decompilation, The Cutting Room Floor, Zelda Wiki, Zelda Universe, "
          "Nerdist, Kotaku.")
IDI = {
    "en-US": ("NAVI: 10 Secrets Zelda NEVER Told You",
              "Navi yelled «Hey! Listen!» through all of Ocarina of Time… and her own creator wanted her cut from the game. "
              "Twenty-eight years later, Nintendo held blind auditions for the remake and, without knowing it, picked someone from "
              "1998 again. Today: 10 secrets about Navi, each with its verdict: real, false or half true.\n\nCHAPTERS\n" + capitulos(1) +
              "\n\nSOURCES: " + SRC_EN + "\n\nMusic: original Ocarina of Time soundtrack (Koji Kondo, Nintendo).\n\nWas Navi "
              "unbearable, or did you miss her in Majora's Mask? Tell me in the comments.\n\n#Zelda #OcarinaOfTime #Navi", "en"),
    "pt-BR": ("NAVI: 10 segredos que Zelda NUNCA te contou",
              "A Navi gritou «Hey! Listen!» o jogo inteiro de Ocarina of Time… e o próprio criador queria tirá-la do jogo. Vinte e "
              "oito anos depois, a Nintendo fez as audições do remake às cegas e, sem saber, escolheu de novo alguém de 1998. Hoje: "
              "10 segredos da Navi, cada um com seu veredito: real, falso ou meio verdade.\n\nCAPÍTULOS\n" + capitulos(2) +
              "\n\nFONTES: " + SRC_EN + "\n\nMúsica: trilha original de Ocarina of Time (Koji Kondo, Nintendo).\n\nA Navi era "
              "insuportável ou você sentiu falta dela em Majora's Mask? Conta nos comentários.\n\n#Zelda #OcarinaOfTime #Navi", "pt"),
    "ar": ("نافي: 10 أسرار لم تخبرك بها زيلدا أبدًا",
           "صرخت نافي «Hey! Listen!» طوال Ocarina of Time… وأراد صانعها نفسه حذفها من اللعبة. بعد ثمانية وعشرين عامًا، أجرت نينتندو "
           "اختبارات الأصوات للنسخة الجديدة دون رؤية الأسماء، واختارت من جديد، دون أن تعلم، شخصًا من عام 1998. اليوم: 10 أسرار عن نافي، "
           "ولكلّ منها حكمه: حقيقي أو كاذب أو نصف حقيقي.\n\nالفصول\n" + capitulos(3) + "\n\nالمصادر: " + SRC_EN +
           "\n\nالموسيقى: الموسيقى الأصلية للعبة Ocarina of Time (كوجي كوندو، نينتندو).\n\nهل كانت نافي مزعجة أم افتقدتها في "
           "Majora's Mask؟ أخبرني في التعليقات.\n\n#Zelda #OcarinaOfTime #Navi", "ar"),
    "id": ("NAVI: 10 Rahasia yang TAK PERNAH Diceritakan Zelda",
           "Navi berteriak «Hey! Listen!» sepanjang Ocarina of Time… dan penciptanya sendiri ingin menghapusnya dari game. Dua puluh "
           "delapan tahun kemudian, Nintendo mengadakan audisi buta untuk remake dan, tanpa sadar, memilih lagi seseorang dari 1998. "
           "Hari ini: 10 rahasia Navi, masing-masing dengan putusannya: nyata, palsu, atau setengah benar.\n\nBAB\n" + capitulos(4) +
           "\n\nSUMBER: " + SRC_EN + "\n\nMusik: soundtrack asli Ocarina of Time (Koji Kondo, Nintendo).\n\nApakah Navi "
           "menyebalkan, atau kamu merindukannya di Majora's Mask? Tulis di kolom komentar.\n\n#Zelda #OcarinaOfTime #Navi", "id"),
    "ru": ("НАВИ: 10 секретов, о которых Zelda НЕ РАССКАЗАЛА",
           "Нави кричала «Hey! Listen!» всю Ocarina of Time… а её собственный создатель хотел убрать её из игры. Спустя двадцать "
           "восемь лет Nintendo провела слепые прослушивания для ремейка и, сама того не зная, снова выбрала человека из 1998 года. "
           "Сегодня: 10 секретов Нави, у каждого свой вердикт: правда, ложь или наполовину.\n\nГЛАВЫ\n" + capitulos(5) +
           "\n\nИСТОЧНИКИ: " + SRC_EN + "\n\nМузыка: оригинальный саундтрек Ocarina of Time (Кодзи Кондо, Nintendo).\n\nНави "
           "была невыносимой или ты скучал по ней в Majora's Mask? Пиши в комментариях.\n\n#Zelda #OcarinaOfTime #Navi", "ru"),
}
Y = {
    "titulo": "NAVI: 10 secretos que Zelda NUNCA te contó",
    "titulos_alternativos": ["Ocarina of Time: 10 secretos de NAVI", "NAVI: lo que Nintendo nunca te contó de ella"],
    "descripcion": ES,
    "etiquetas": ["Navi", "Navi Zelda", "Navi Ocarina of Time", "Hey Listen", "Ocarina of Time", "Zelda Ocarina of Time",
                  "secretos de Navi", "Ocarina of Time remake", "Kaori Mizuhashi", "Navi Trackers", "Taya Majora's Mask",
                  "Miyamoto Navi", "Nintendo 64", "The Legend of Zelda", "curiosidades videojuegos", "Crónicas del gaming"],
    "categoria": 20, "idioma": "es", "idioma_audio": "es", "formato": "secretos_personaje_secuencia_yt",
    "miniatura": "salida/miniatura.jpg", "subtitulos": "salida/navi_secretos.srt",
    "idiomas": {k: {"titulo": t, "descripcion": d, "miniatura": f"salida/miniatura_{s}.jpg"} for k, (t, d, s) in IDI.items()},
}
for k, v in [("es", Y["titulo"])] + [(k, v["titulo"]) for k, v in Y["idiomas"].items()]:
    print(k, len(v), v)
json.dump(Y, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(capitulos(0))
