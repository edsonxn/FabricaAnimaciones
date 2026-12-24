# -*- coding: utf-8 -*-
"""GUION · mc_pack_seed — «The hunt for the seeds behind Minecraft's most famous pictures» (Mapped in Blocks, EN INGLÉS; 3.er video).
Motor: SECUENCIA YT (gameplay puro de YouTube, §R71) + Kit Atlas VOXEL ≥ 50 % (§C22; tomas cuando entregue el Ajolote → Gavilán).
Datos: investigacion.md (cada cifra/cita con su fuente; lo UNVERIFIED no entra: Notch «de viaje», semilla del directo de Herobrine,
fecha de lanzamiento de BOINC, DGX-2 de PC Gamer). Voz Alex (biblioteca pública). Atemporal: sin «hoy/este año». La voz no cita
fuentes (§R22). pack.png: CÁMARA en 49, 0 y la COLINA en 116, -31 (nunca mezclarlas). El hallazgo es del EQUIPO (niraami y zombie67
solo eran las PC voluntarias). Semillas largas: se ven en pantalla, la voz no las lee.
"""

TITULO = "281 TRILLION Worlds to Find ONE Minecraft Picture"
ARCHIVO = "mc_pack_seed"

MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
# Alex - Upbeat, Energetic and Clear (§C22; biblioteca pública, por id en cualquier cuenta)
VOZ = dict(motor="elevenlabs", voice_id="yl2ZDV1MzN4HbQJbMihG", modelo="eleven_v4_turbo", idioma="en", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "shout", "laugh", "cheer", "giggl"),
           referencia=r"C:\FabricaAnimaciones\videos\_muestras_voz_mc_en\opcion_1_alex.mp3")
# ElevenLabs dice el inglés nativo: aquí solo lo que se oiga mal (oírlo antes de añadir)
FONETICA = {"pack.png": "pack dot P N G", "SalC1": "Sal C One", "BOINC": "Boink", "JAPPA": "Jappa",
            "thewildupdate": "the wild update", "Minecraft@Home": "Minecraft at Home"}
TAIL_MAX_POR_FRASE = {'panorama_5': 1.3, 'imagenes_3': 1.3, 'pack_7': 1.3, 'tradicion_3': 1.3, 'tradicion_5': 1.3}   # 23-dic: Eleven termina hablando hasta el final; transcripción completa comprobada
CER_MAX_POR_FRASE = {'herobrine_6': 0.09, 'imagenes_3': 0.09, 'dificil_6': 0.09, 'dificil_9': 0.09, 'dificil_10': 0.09, 'panorama_0': 0.09, 'pack_1': 0.09, 'pack_12': 0.09, 'pack_14': 0.09, 'cuadro_0': 0.09, 'cuadro_3': 0.09, 'herobrine_1': 0.09, 'herobrine_3': 0.09, 'tradicion_12': 0.09, 'vacia_6': 0.09, 'cierre_0': 0.09, 'tradicion_5': 0.09}   # 23-dic: cifras (0.6, 4.3, 128…) y nombres (Kminster, Zetterstrand, SalC1, pack.png) que Whisper escribe distinto; texto comprobado

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,          # todo el video es gameplay
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    yt=dict(sufijo="Minecraft", min_s=40, max_min=300, alto=1080,
            evitar_canales=['Ossy Flawol', 'kwproductions4all', 'SkitlessQ', 'LowLevelNoob', 'BoxBlair', 'GrammaCrackers',
                            'Replaying Classics', 'ducethecat', 'FurtherSecrets', 'notgracelive', 'ISAAK', 'Dultrax', 'Nexint',
                            # 23-dic (§R71): explican la cacería con capturas, tuits, tarjetas y rótulos
                            'SalC1 and Minecraft@Home', 'Minecraft@Home', 'SalC1', 'AntVenom', 'TheAetherGamer', 'FixLab',
                            'Pawin Vechanon', 'toBlue49', 'BrosClanYt', 'CorruptedTree'],
            evitar_palabras=["reaction", "react", "podcast", "tier list", "news", "shorts", "#shorts", "trailer reaction",
                             "ai cine", "ai movie", "ai generated", "animation", "realistic minecraft", "100 days",
                             "vs now", "explained", "origins", "lore", "found", "discovered", "how the", "how do",
                             "in 2 minutes", "mojang gave", "world tour"],
            recorte_por={"scene-033": 0.05, "scene-035": 0.04, "scene-064": 0.05}),   # 23-dic: marca de Bandicam / enlace de Xisuma arriba
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = dict(   # §C22: NADA de C418/Lena Raine (el reclamo apaga el doblaje); música propia
    estilo="Sparse mysterious ambient piano with soft analog pads, gentle digital arpeggios and distant low drones, in the spirit of "
           "early 2010s sandbox games, investigative and curious, instrumental only, no vocals, unobtrusive under narration.",
    escenas={"intro": ("nostalgic and mysterious; a lone piano motif over a soft pad, a famous picture", 4),
             "imagenes": ("warm 2010 nostalgia turning puzzled", 4),
             "dificil": ("vast, mathematical, ticking digital arpeggios", 4),
             "panorama": ("investigative, building momentum, a first breakthrough", 5),
             "pack": ("tense long search, ticking pulse, despair, then a sudden triumphant release", 5),
             "cuadro": ("artistic, curious, a quiet race", 3),
             "herobrine": ("eerie and cold, one tiny wrong detail", 4),
             "tradicion": ("playful, a running tradition, quicker plucks", 4),
             "vacia": ("mysterious reveal, a hush, then wonder", 4),
             "cierre": ("quiet and warm, the opening motif returns and fades", 3)},
    tramos=[(["intro", "imagenes"], "Begin from silence with a lone nostalgic motif; end on a held tone."),
            (["dificil"], "Vast and mathematical, ticking digital arpeggios; end on a held tone."),
            (["panorama"], "Investigative, building to a first breakthrough; end on a held tone."),
            (["pack"], "A tense long search with a ticking pulse that nearly gives up, then a sudden triumphant release; end on a held tone."),
            (["cuadro", "herobrine"], "Curious and artistic, then eerie and cold; end on a held tone."),
            (["tradicion"], "Playful running tradition, quicker plucks; end on a held tone."),
            (["vacia", "cierre"], "A hushed mysterious reveal, then the opening motif returns warm and fades into silence.")])

ESCENAS = [
    # GANCHO (la mejor animación del video, §R61): el icono pack.png de 128×128 crece hasta llenar la pantalla, se pixela en bloques
    # y la colina con su cascada SE LEVANTA en voxel; la cámara se coloca justo donde estaba la del icono y el encuadre empata.
    {"id": "intro", "pre": 0.3, "frases": [
        "If you've ever played Minecraft, you've seen this picture. A grassy hill, a waterfall, a little pig.",
        "It's the default icon of the game. It sat on every server list and every resource pack for years.",
        "And for almost a decade, nobody on Earth knew where it was.",
        "Not the players. Not even the people who made the game.",
        "To find it, thousands of strangers searched through two hundred eighty-one trillion worlds, one by one.",
        "The answer showed up when they were about to give up. [short pause] And years later, another famous seed turned out to be hiding in a place every player has looked at: an empty text box.",
        "This is the hidden history of Minecraft's most famous pictures, and the people who hunted down the worlds behind them.",
    ]},
    {"id": "imagenes", "frases": [
        "Between 2010 and 2011, four pictures of Minecraft became famous.",
        "The first one wasn't even official. On August 31st, 2010, a screenshot of Herobrine standing in the fog appeared on 4chan.",
        "In October, the Swedish artist Kristoffer Zetterstrand took a screenshot in his own world, and turned it into a painting called Skull on Fire. It's one of the paintings you can hang in the game.",
        "In November, Alpha 1.2.2 shipped with a tiny new file in its game data. Pack dot png. The hill with the waterfall.",
        "And in 2011, Beta 1.8 replaced the plain dirt menu with a slowly spinning view of mountains, water and trees. The title screen panorama.",
        "Millions of people stared at those images. But every Minecraft world comes from one number, the seed. And nobody had written these seeds down.",
        "When the hunters finally asked, Notch and Dinnerbone both tried to help. [deadpan] Neither of them had kept anything.",
    ]},
    {"id": "dificil", "frases": [
        "So why not just try every seed until one matches?",
        "In Alpha and Beta, a seed is a number with sixty-four bits. But the game's random number generator only uses forty-eight of them.",
        "That still leaves two to the forty-eighth power. About two hundred eighty-one trillion possible worlds.",
        "Even stranger: sixty-five thousand five hundred thirty-six different seeds build the exact same old world. Only two of them could ever come up by chance.",
        "Building every one of those worlds to compare them is simply impossible. So the hunters turned the picture itself into evidence.",
        "They rebuilt every visible block on a server, and laid the original image over the game to line them up.",
        "Clouds in Minecraft drift at point six blocks per second, so the clouds in a picture can give away a coordinate.",
        "Even the grass betrays you. Each block's texture is rotated according to its position, so a few blades of grass can pin down exactly where you're standing.",
        "And the trees? Their shapes come straight from the random numbers. If you can read the trees, you can work backwards toward the seed.",
        "There's one shortcut. If the seed was typed as a word, the game squeezes it into a much smaller number. Only about four point three billion worlds can come from text.",
        "[deadpan] Four point three billion sounds like a lot. For a modern graphics card, it's almost nothing.",
    ]},
    {"id": "panorama", "frases": [
        "The hunt began with a video. In January 2020, a YouTuber called SalC1 asked his audience to find the world in pack dot png.",
        "A team formed, and quickly hit a dead end. So in June, a player called Tomlacko turned to the other famous picture: the title screen.",
        "The panorama had more to work with. Six wide views, clouds, and a lot of grass.",
        "From the clouds, the team found how far north or south the camera stood. From the grass colors, they worked out the biomes.",
        "Then they did something new. Instead of one computer, they launched a project called Minecraft@Home on BOINC, where anyone can lend their graphics card to science.",
        "Two hundred thirty-one graphics cards joined in. And on July 18th, 2020, less than a day later, they had the number behind the panorama.",
        "The team described it as about ninety-three days of processing, compressed into twenty-four hours.",
        "The view was standing at sixty-one, seventy-five, minus sixty-nine. A real place you can still walk to, in Beta 1.7.3.",
        "Behind the result were a handful of players. Tomlacko built a viewer that laid the panorama over the game. Earthcomputer, Cortex and Neil wrote the code that checked biomes and terrain.",
        "And the answer came in two versions. Two different numbers build that same title screen world, and no word or phrase produces either one.",
        "Dinnerbone later revealed a secret about that menu. It was first going to be a live world, rendered in the background, on seed one hundred.",
    ]},
    {"id": "pack", "frases": [
        "Now the team went back to the picture that started it all.",
        "Pack dot png is tiny. Just a hundred twenty-eight pixels wide, shrunk down from a much larger screenshot.",
        "They rebuilt the hill block by block, and used math to fit the exact angle of the camera.",
        "By mid-August 2020, they knew where the photographer stood. Not at the hill, but about seventy-five blocks away, at forty-nine, zero.",
        "The hill itself, and the top of the waterfall, were at one hundred sixteen, minus thirty-one.",
        "Their first search, built from the waterfall and the trees, found nothing.",
        "For a while they blamed a hidden dungeon underground, thinking it had scrambled the random numbers. [deadpan] It was a bug in their own code.",
        "So they switched to a slower test: the way sand and dirt mix along the beach and under the water.",
        "On a single computer, that test would have taken about a year and a half.",
        "On Minecraft@Home, about three thousand seven hundred volunteers finished it in three days. It left just under seven hundred thousand candidates.",
        "Each candidate then had to match the height of the hill, a check that only lets through about one world in seventy-eight million.",
        "For three days, nothing matched. People started planning a new search at different coordinates.",
        "Then, on September 5th, 2020, at four oh four, universal time, the alarm went off.",
        "The seed was in the last five percent of the search.",
        "The world of pack dot png was real. [short pause] Only one thing in it could never be recreated: the pig. In that version, animals don't depend on the seed.",
    ]},
    {"id": "cuadro", "frases": [
        "Next came the painting. The team contacted Kristoffer Zetterstrand himself.",
        "[short pause] He still had his original screenshot from 2010, and he sent it to them.",
        "But a player called Kminster quietly wrote his own code on top of the team's research.",
        "On September 10th, 2020, five days after pack dot png, he posted the seed of Skull on Fire before the team could.",
    ]},
    {"id": "herobrine", "frases": [
        "That left the darkest picture of them all. The Herobrine screenshot.",
        "The project started the very same day pack dot png was found.",
        "This time there was no waterfall and no beach. Just a foggy hill, two big trees, eight small ones, and the shape of their leaves.",
        "Kminster ran the trees through his graphics card, about ten hours for every possible chunk position.",
        "Then the leaves were checked one by one, on five computers at once.",
        "For months, nothing. The reason? One single leaf had been read wrong.",
        "On January 16th, 2021, Kminster finally cracked it: the world of the Herobrine screenshot, in Alpha 1.0.16.",
        "Herobrine himself was ignored during the search. [deadpan] Mobs don't depend on the seed.",
        "One viewer, Redman, summed up our first video in five words: A Herobrine that didn't exist. [short pause] Well, his world does.",
    ]},
    {"id": "tradicion", "frases": [
        "After that, cracking every new title screen became a tradition.",
        "By the last day of 2020, the panoramas from 1.13 to 1.16 had all been found.",
        "In October 2021, the new 1.18 panorama came out. Four days later, it was cracked. And it was the same seed as 2011.",
        "Mojang had used the old number on purpose. The same seed, in the new terrain generator, built a completely different world.",
        "A Mojang artist, Jappa, confirmed it. He called it a nice homage, to show how much Minecraft has changed.",
        "The 1.19 panorama hid a different trick. Its seed was a typed phrase: thewildupdate. Once the hunters guessed that, checking every possible phrase took less than one second.",
        "In November 2025, a panorama was cracked just fourteen hours after it appeared. A new record.",
        "Some fought back. The 1.17 seed was actually found in 2021, but the finder threw it away, because it didn't look right. It was only confirmed in December 2026.",
        "And that same month, for the official trailer's fifteenth birthday, the hunters remade it in 8K. All eighteen of its scenes, in their real worlds.",
        "Every new panorama brought a new trick. For 1.21, the camera was underground, inside a Trial Chamber.",
        "The coordinates came from how much the copper bulbs on the walls had oxidized. The seed came from the layout of the chamber itself, one of twenty-six possible arrangements.",
        "The Pale Garden panorama, from 1.21.4, held out for more than a year. It only fell in May 2026, when the hunters found a way to read the seed from the colors of the biomes.",
        "And modern Bedrock has a weakness. Its trees and decorations only use the lower half of the seed.",
        "So the hunters now split every search in two. First the trees on Bedrock give away one half. Then the villages and biomes on Java give away the rest.",
        "For 26.1, the final clue was a single tent at a pillager outpost.",
        "The hunters didn't stop at title screens. In 2023, they found the seed of a Minecraft Story Mode world using nothing but an in-game map.",
        "They even tracked down the worlds from Markiplier's Minecraft let's play.",
    ]},
    {"id": "vacia", "frases": [
        "Which brings us to the strangest seed of all.",

        "In late 2026, the panorama of version 26.4 showed a frozen cave full of ice. A hunter called Pavloh tracked it down from three icebergs and a single emerald ore.",
        "The place is about three hundred twenty kilometers from spawn.",
        "But the seed wasn't a number. It was a phrase. [short pause] Leave blank for a random seed.",
        "That's the gray hint text inside the empty seed box, on the world creation screen. Pavloh's theory: someone at Mojang typed the hint itself into the box, by mistake.",
        "The best part? A player had already shared that exact seed on the Minecraft forums back in 2014, as a nice place for ice.",
        "And there's one more. On Bedrock Edition, the example text inside the empty seed box is a number. The seed of pack dot png.",
    ]},
    {"id": "cierre", "frases": [
        "Type those seeds into a modern version, and you won't find any of these places. The terrain generator changed. On Bedrock, the pack dot png seed drops you in a savanna.",
        "The real hill only exists in the old versions. A few hundred blocks of grass and water, that took eight months and thousands of strangers to find.",
        "If you like the hidden history behind every block, subscribe to Mapped in Blocks. And tell us in the comments: what's the seed of the first world you ever played?",
        "And if you missed it, our last video walks twelve and a half million blocks to the broken edge of the world.",
        "Next time you open Minecraft and see that empty seed box, remember: somebody, somewhere, will try to find the world you're about to create.",
    ]},
]
