# -*- coding: utf-8 -*-
"""GUION · mc_herobrine — «The hidden history of Herobrine» (Mapped in Blocks, EN INGLÉS; primer video del canal).
Motor: SECUENCIA YT (gameplay puro de YouTube, §R71) + Kit Atlas VOXEL ≥ 50 % (§C22 enmienda 15-dic; atlas/).
Datos: investigacion.md (cada cifra/cita con su fuente). Voz Alex (biblioteca pública, por id en cualquier cuenta).
Atemporal: sin «hoy/este año». La voz no cita fuentes (§R22). Cita de Jeb VERIFICADA (subtítulos de ZY34OTV30Ck, 5:29-5:32) (ZY34OTV30Ck ~5:15-5:30) antes
de la voz final de `cierre_0`; si no coincide, se reescribe.
"""

TITULO = "Herobrine Was Removed 33 Times. He Never EXISTED"
ARCHIVO = "mc_herobrine"

MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
# Alex - Upbeat, Energetic and Clear (§C22; biblioteca pública, por id en cualquier cuenta)
VOZ = dict(motor="elevenlabs", voice_id="yl2ZDV1MzN4HbQJbMihG", modelo="eleven_v4_turbo", idioma="en", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "shout", "laugh", "cheer", "giggl"),
           referencia=r"C:\FabricaAnimaciones\videos\_muestras_voz_mc_en\opcion_1_alex.mp3")
# ElevenLabs dice el inglés nativo: aquí solo lo que se oiga mal (oírlo antes de añadir)
FONETICA = {}
# 15-dic (v1; claves de la v1, revisar tras la v2): ElevenLabs corta en la última palabra (la «cola» es voz, no murmullo: Whisper lee la frase entera con CER 0)
TAIL_MAX_POR_FRASE = {k: 1.3 for k in ("ojos_5", "stream_2", "stream_8", "notch_2", "removido_1", "hallado_1", "cierre_0",
                                        "cierre_3", "removido_7", "hallado_2")}   # v2: claves de v1 remapeadas + las nuevas   # v2: se llena tras `seleccionar` con las claves nuevas (v1 en voz/_v1/guion_v1.py)
# nombres que Whisper escribe distinto: Patimuss → «Padimus», Trails and Tales → «Tails», «And that» → «In that»
CER_MAX_POR_FRASE = {"stream_8": .02, "removido_7": .03, "hallado_2": .02, "removido_3": .02}   # Padimus, Tails, In that, Griddlebraff

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,          # todo el video es gameplay
    clip_s=8.6,             # ~8,6 s por clip (ritmo del canal en el sistema viejo)
    transicion="slideleft", # el clip nuevo empuja al anterior
    fundido=0.35,           # duración de la transición
    ambiente=0.0,           # por defecto solo imagen; el audio del juego va donde conviene oírlo (regla del 26-oct-2026):
    ambiente_por={},        # {"scene-012": .7}: ese beat baja CON su audio (música del juego, gritos, SFX); la OST se aparta ahí
    yt=dict(sufijo="Minecraft", min_s=40, max_min=240, alto=1080,
            evitar_canales=['Ossy Flawol', 'kwproductions4all', 'SkitlessQ', 'LowLevelNoob', 'BoxBlair', 'GrammaCrackers', 'Replaying Classics', 'ducethecat', 'FurtherSecrets', 'notgracelive'],   # 15-dic v2: webcam, texto quemado, animación o parodia (revisión §R71)
            evitar_palabras=["reaction", "react", "podcast", "tier list", "news", "shorts", "#shorts", "trailer reaction",
                             "ai cine", "ai movie", "ai generated", "animation", "realistic minecraft", "100 days",
                             "vs now", "explained", "origins", "lore"]),   # canales que salen con cara/overlay y ensucian el plano
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = dict(   # §C22: NADA de C418/Lena Raine (el reclamo apaga el doblaje); música propia
    estilo="Sparse eerie ambient piano with soft analog pads and distant low drones, in the spirit of early 2010s sandbox "
           "games, slow, mysterious, instrumental only, no vocals, unobtrusive under narration.",
    escenas={"intro": ("cold, foggy, uneasy; a single piano motif over a low drone", 4),
             "ojos": ("dark cave, sparse and eerie, distant tones", 3),
             "relato": ("creeping tension, slow build, uneasy pads", 5),
             "stream": ("tense, then a reveal; the mood lifts slightly to curious", 5),
             "him": ("eerie, quiet, a little unsettling", 3),
             "notch": ("warm, curious, a little playful", 4),
             "mods": ("ritual, low and ominous, slow build", 4),
             "removido": ("light, ironic, rhythmic, a running gag with soft plucks", 5),
             "oficial": ("celebratory but mysterious, warm pads", 4),
             "hallado": ("hopeful discovery, gentle piano rising", 5),
             "cierre": ("quiet, haunting, the opening motif returns and fades", 3)},
    tramos=[(["intro", "ojos", "relato"], "Begin from foggy silence; end on a held uneasy tone."),
            (["stream", "him"], "Start tense, then eerie; end on a held tone."),          # v2: 6 tramos (11:21; tope 175 s)
            (["notch", "mods"], "Curious, then an ominous ritual; end on a held tone."),
            (["removido"], "Light, ironic, rhythmic, a running gag with soft plucks; end on a held tone."),
            (["oficial", "hallado"], "Warm and mysterious, then hopeful discovery; end on a held tone."),
            (["cierre"], "Quiet and haunting, the opening motif returns and fades into silence.")])

ESCENAS = [
    # GANCHO (la mejor animación del video, §R61): el mapa del juego brota en bloques con niebla y, al fondo, la figura de
    # ojos blancos que desaparece; «more than thirty times» = contador de changelogs.
    {"id": "intro", "pre": 0.3, "frases": [
        "Somewhere in the fog of a 2010 Minecraft world, a player stands at the edge of a forest. He looks exactly like you.",
        "[short pause] Except for the eyes. No pupils. Just two white squares, staring back.",
        "Mojang has officially removed him from the game more than thirty times, in update after update, from 2011 all the way to 2026.",
        "[deadpan] There's only one problem. He was never in the game.",
        "This is the hidden history of Herobrine. A legend built from two white pixels, one forum post, and a painting.",
    ]},
    {"id": "ojos", "frases": [
        "Before he had a name, he had eyes.",
        "On July 30th, 2010, the music disc thirteen was added to Minecraft. That same day, someone uploaded it to YouTube over a screenshot of a dark cave, with two white eyes edited into the corner.",
        "The next day, a story copied from 4chan showed up on the official forum. A player listens to disc thirteen, and something with glowing white eyes is watching him.",
        "A day later, players were talking about something new: a pair of white pixels in the dark, that showed up when the cave sounds played.",
        "They called it White Eyes. And here's the part almost nobody remembers. White Eyes was a she.",
        "The most likely culprit is a rendering bug. Tiny white dots could flicker through the seams between blocks. Put two of them side by side in a dark cave, and you get a pair of eyes.",
    ]},
    {"id": "relato", "frases": [
        "By August 19th, the creature had a name. A fan wrote to Notch that someone had made a story about his brother. Herobrine.",
        "Every retelling changed him a little. In one forum version, he was the default player model with whited out eyes, and he shot arrows at you.",
        "The version that spread everywhere was posted on 4chan on August 31st. A player alone in his world sees someone in the fog. Default skin. Empty eyes. No name above his head.",
        "Then he starts finding things he never built.",
        "Two by two tunnels cut through the rocks.",
        "Small, perfect pyramids of sand out in the ocean.",
        "Groves of trees with all their leaves cut off.",
        "He asks about it on the forums, and his threads vanish within minutes. Then a private message arrives, from a user called Herobrine. One word. [short pause] Stop.",
        "His profile leads to a dead page. And an email from Notch, about his brother, says: I did, but he is no longer with us.",
        "[deadpan] One detail doesn't add up. The story says all of this happened over about a month. But the screenshot comes from a version released on August 13th, and the story was already going around by the 19th.",
    ]},
    {"id": "stream", "frases": [
        "Then, on August 30th, 2010, a streamer called Copeland went live on his channel, Brocraft.",
        "He walks into a house he's still building, turns around, and there he is. Standing in front of the door. White eyes. Copeland panics, and the stream cuts out.",
        "On the forum he posted the link with one line: Skip to the last 2 minutes. He's real.",
        "The moderators deleted the thread and marked it as a hoax. It didn't matter. The legend was already out.",
        "[short pause] Here's the secret. That Herobrine was a painting.",
        "Copeland retextured one of the game's paintings to look like a player with white eyes, hung it in the half-built house, and kept it off camera until the big moment.",
        "Why a painting? There were no paintings anywhere in his world, so nobody would notice one was missing. A door wouldn't work. He already had doors of wood and iron.",
        "He didn't tell anyone. Not even his closest friends, for almost a year. He expected a couple hundred people to see it, and everyone to forget about it within a week.",
        "That same night, a second streamer, Patimuss, ran into Herobrine next to a pool of lava. His Herobrine was a retextured door. You can even hear him tell his wife it was a troll.",
    ]},
    {"id": "him", "frases": [
        "Copeland didn't stop at the stream. He also put up a website, called simply: Him.",
        "On it, a Steve face, with real human eyes that moved.",
        "Under it, a block of scrambled text. Unscrambled, it was another creepypasta, called Wake Up.",
        "[deadpan] Years later, a sticker of that face showed up on the official Minecraft Discord.",
    ]},
    {"id": "notch", "frases": [
        "So what did the man who made Minecraft think of all this? At first, he loved it.",
        "The day of the stream, Notch wrote: there's no white eyed creepy mob like that, but I totally should add one now.",
        "Two days later: It's not real. But it might be soon!",
        "It never was. By October he was saying he had no plans of adding Herobrine. Then he set up an automatic reply for any email with that name in it, saying Herobrine had never been part of Minecraft, and that he did not have a dead brother.",
        "[deadpan] He did have a half brother, though. One he never met.",
        "Mojang's own developers kept the door shut. Dinnerbone said they had no plans at all to add him, and that he doubted it would ever change.",
        "In 2012 he admitted the legend was awesome and kind of scary at the same time, because it showed how little control a creator has over his own game.",
        "And in 2014 he gave up: Fine, Herobrine is real, and he gains spooky vengeance haunting power whenever you remind me of him. Only way to stop him is to ignore him.",
        "Oh, and the Herobrine account? It's real. It belongs to a friend of a former Mojang employee, and it gets plenty of password reset emails every day.",
    ]},
    {"id": "mods", "frases": [
        "If Mojang wouldn't add him, the players would.",
        "On December 10th, 2010, the first known Herobrine mod came out. It was called, of all things, I Love You.",
        "To summon him, you built an altar: gold blocks, netherrack on top, redstone torches around it, mossy stone. Light the netherrack, and he answers.",
        "That Herobrine built dungeons under your world, placed redstone torches, and teleported right behind you.",
        "His favorite trick was a tunnel with stairs leading down to diamonds. Follow it, and he'd suffocate you.",
        "The original mod is lost today. But the altar became the ritual every player knows, and later mods gave him possessed animals with the same white eyes.",
    ]},
    {"id": "removido", "frases": [
        "And then Mojang found the perfect answer. On May 31st, 2011, the changelog for Beta 1.6.6 carried one line that would become a tradition: Removed Herobrine.",
        "Beta 1.7. Beta 1.8. The full release, version 1.0. Update after update, he kept getting removed.",
        "Even the composer joined in. C418 announced he'd finished the Herobrine sound effects, and deleted them as quickly as possible.",
        "[deadpan] A couple of years later, he suggested a new name for him. Griddlebraf.",
        "One pre-release in 2012 went further, and removed all ghost entities under the command of Lord Herobrine.",
        "The Xbox 360 edition removed him too. Even Scrolls, a completely different Mojang game, removed him.",
        "One April Fools update digitalized Herobrine, and then removed him in the same changelog.",
        "After 1.16.2, the joke went quiet for almost three years. Then it came back with Trails and Tales.",
        "Count every official Java changelog that says it, and you get thirty-three. The most recent one, in 2026, was very specific: Removed baby Herobrine.",
        "As one Mojang developer put it: We didn't really remove Herobrine, because Herobrine doesn't exist.",
    ]},
    {"id": "oficial", "frases": [
        "Doesn't exist. And yet he keeps showing up.",
        "In 2011 he appeared in official art for the first time, hiding behind Notch in a picture from his wedding weekend.",
        "At MINECON 2011 in Las Vegas, there was a Herobrine statue. One fan won it by answering a single question: how many Fable games are there?",
        "On the old console editions, a loading tip said Mojang thought 4J Studios had removed Herobrine, but they were not too sure.",
        "Those same console editions included his skin in their very first skin pack, and took it out years later.",
        "The official FAQ of Minecraft Earth asked: Is Herobrine in this game too? The answer was one word. Redacted.",
        "A Mojang developer even made a player head for him. In 2017, it got a beard.",
        "In 2024, a YouTube poll found that almost two out of three people still believed. A Mojang developer replied: Herobrine has been removed.",
        "Then came the movie. Its producer said that in one vision scene, a character kept coming out with white eyes, and they left it in because the effects studio ran out of time.",
        "Jack Black was asked if Herobrine would be in the sequel. His answer: We don't know. I hope so.",
        "And in 2026, an official Minecraft article asked: Or has someone else somehow gotten into my world? Those two words, someone else, linked straight to Herobrine.",
        "And remember the painting trick? The artist who painted the game's paintings says the rabbit in one of them, Wasteland, is named Herobrine.",
    ]},
    {"id": "hallado", "frases": [
        "For years, the original streams were lost. One of the most famous moments in Minecraft history, and almost nobody could actually watch it.",
        "Then, on July 15th, 2024, almost fourteen years later, both streams resurfaced. Someone had them uploaded privately the whole time, with no idea they were lost media.",
        "And that screenshot from 4chan? A team of players rebuilt the terrain in the picture, block by block, until they found the exact world seed.",
        "The hill is real. Load that seed in the right Alpha version, and you can stand exactly where he stood.",
        "Mojang noticed. In a 2021 launcher update, one fix read: removed Herobrine. From that exact Alpha version.",
        "Copeland's world survived too. He published it, and its seed is known, so you can walk into the same half-built house.",
    ]},
    {"id": "cierre", "frases": [
        "So, is Herobrine real? In 2026, in an official Mojang video about the horrors of Minecraft, Jeb answered the question himself: Well, who knows?",
        "Copeland thinks he should never be added at all. As soon as you make him canon, you can't make legends or rumors about him any more.",
        "Maybe that's the whole trick. Two white pixels, a forum post and a painting, and Mojang has been removing him for fifteen years.",
        "If you want more of the hidden history behind every block, subscribe to Mapped in Blocks. And tell us in the comments: what's the strangest thing you ever found in your world?",
        "And next time you see a grove of trees with no leaves... [short pause] just keep walking.",
    ]},
]
