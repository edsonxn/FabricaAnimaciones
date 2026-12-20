# -*- coding: utf-8 -*-
"""GUION · mc_farlands — «The hidden history of the Far Lands» (Mapped in Blocks, EN INGLÉS; 2.º video del canal).
Motor: SECUENCIA YT (gameplay puro de YouTube, §R71) + Kit Atlas VOXEL ≥ 50 % (§C22 enmienda 15-dic; atlas/, sesión Gavilán mc-atlas).
Datos: investigacion.md (cada cifra/cita con su fuente; lo UNVERIFIED no entra). Voz Alex (biblioteca pública, por id en cualquier cuenta).
Atemporal: sin «hoy/este año». La voz no cita fuentes (§R22). Cifras: 12,550,821 = lado positivo / el F3 de Kurt; dinero = «more than
half a million» (Guinness 478k abr-2024 → sitio oficial > 530k); eliminación = Beta 1.8 (sept-2011, MCW); 26.3 = «solo Nether y End» (MCW).
"""

TITULO = "Far Lands: Minecraft's BROKEN Edge Took 14 Years"
ARCHIVO = "mc_farlands"

MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
# Alex - Upbeat, Energetic and Clear (§C22; biblioteca pública, por id en cualquier cuenta)
VOZ = dict(motor="elevenlabs", voice_id="yl2ZDV1MzN4HbQJbMihG", modelo="eleven_v4_turbo", idioma="en", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "shout", "laugh", "cheer", "giggl"),
           referencia=r"C:\FabricaAnimaciones\videos\_muestras_voz_mc_en\opcion_1_alex.mp3")
# ElevenLabs dice el inglés nativo: aquí solo lo que se oiga mal (oírlo antes de añadir)
FONETICA = {"KurtJMac": "Kurt J Mac", "KilloCrazyMan": "Killo Crazy Man", "ENABLE_FARLANDS": "Enable Far Lands"}
# 19-dic: ElevenLabs habla hasta el final de la toma (cola = voz, no murmullo; Whisper lee la frase entera)
TAIL_MAX_POR_FRASE = {k: 1.3 for k in ("ruido_2", "ruido_3", "raro_4", "raro_7", "llegada_2", "llegada_4", "llegada_7", "llegada_10",
                                        "cierre_2", "cierre_3", "cierre_5")}
# Whisper escribe cifras («12.5 million», «2.1 billion», «470») y nombres distintos (KiloCrazyMan, Foxity3, Farlands): texto comprobado
CER_MAX_POR_FRASE = {"intro_0": .09, "ruido_3": .04, "raro_4": .06, "raro_7": .04, "llegada_2": .06, "llegada_4": .012,
                     "llegada_7": .03, "cierre_2": .015}

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,          # todo el video es gameplay
    clip_s=8.6,
    recorte_por={"scene-039": (.09, .09, .09, .09)},   # franjas de cine (8 %) del clip de Beta 1.8 (detectores, 19-dic)
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    yt=dict(sufijo="Minecraft", min_s=40, max_min=300, alto=1080,
            evitar_canales=['Ossy Flawol', 'kwproductions4all', 'SkitlessQ', 'LowLevelNoob', 'BoxBlair', 'GrammaCrackers',
                            'Replaying Classics', 'ducethecat', 'FurtherSecrets', 'notgracelive'],   # vetados en mc_herobrine (§R71)
            evitar_palabras=["reaction", "react", "podcast", "tier list", "news", "shorts", "#shorts", "trailer reaction",
                             "ai cine", "ai movie", "ai generated", "animation", "realistic minecraft", "100 days",
                             "vs now", "explained", "origins", "lore"]),
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = dict(   # §C22: NADA de C418/Lena Raine (el reclamo apaga el doblaje); música propia
    estilo="Sparse wondering ambient piano with soft analog pads and distant low drones, in the spirit of early 2010s sandbox "
           "games, slow, vast, a sense of distance and travel, instrumental only, no vocals, unobtrusive under narration.",
    escenas={"intro": ("vast and uneasy; a lone piano motif over a low drone, the edge of the world", 4),
             "ruido": ("curious, mathematical, plucked patterns that slowly distort", 4),
             "raro": ("eerie, dark, broken; detuned pads", 4),
             "notch": ("warm, nostalgic, a little ironic", 3),
             "kurt": ("hopeful journey, gentle walking pulse", 5),
             "quitadas": ("ironic, light, a running gag with soft plucks", 4),
             "llegada": ("emotional arrival, warm piano rising to a quiet triumph", 5),
             "regreso": ("mysterious, a door creaking open, low pulse", 4),
             "cierre": ("quiet and vast, the opening motif returns and fades", 3)},
    tramos=[(["intro", "ruido"], "Begin from silence with a lone motif; end on a held tone."),
            (["raro", "notch"], "Eerie and broken, then warm and nostalgic; end on a held tone."),
            (["kurt", "quitadas"], "A hopeful walking pulse, then light irony; end on a held tone."),
            (["llegada"], "Emotional arrival rising to a quiet triumph; end on a held tone."),
            (["regreso", "cierre"], "Mysterious, then the opening motif returns and fades into silence.")])

ESCENAS = [
    # GANCHO (la mejor animación del video, §R61): el mapa del juego brota en bloques, la cámara corre al oeste por el camino y al
    # fondo se levanta la pared de las Far Lands (Edge) con cascadas; Steve y su lobo caminan hacia ella.
    {"id": "intro", "pre": 0.3, "frases": [
        "Walk in a straight line in an old Minecraft world, and after twelve and a half million blocks, the world stops making sense.",
        "[short pause] A wall of stone rises to the top of the sky, full of holes, with waterfalls pouring out of nowhere.",
        "In 2011, the man who created the game wrote that nobody would ever walk there. [deadpan] He was wrong.",
        "That same year, one player started walking. He arrived fourteen and a half years later, and raised more than half a million dollars for charity on the way.",
        "And then, Mojang quietly put the bug back into the game.",
        "This is the hidden history of the Far Lands, the broken edge of Minecraft.",
    ]},
    {"id": "ruido", "frases": [
        "To understand the Far Lands, you need to know how Minecraft builds a world.",
        "Since a rewrite in March 2010, during Infdev, the terrain comes from noise. Sixteen layers of it, called octaves, stacked on top of each other.",
        "Notch described it as density. For every point in the world, the game asks one simple question: stone, or air?",
        "The further you walk, the bigger the numbers inside that noise get. And the game squeezes them into whole numbers, with a hard ceiling of about two point one billion.",
        "At around twelve million, five hundred fifty thousand blocks from the center, the math hits that ceiling. The numbers stop growing, and the same noise repeats, stretched in one direction forever.",
        "The result is the Edge. A spongy wall from the top of the map all the way down to bedrock. Players call it the Swiss Cheese Wall.",
        "Inside, it's long, dark tunnels. On top, an almost flat surface, with trees growing right on the rim.",
        "Go diagonal, and both directions break at once. That's the Corner Far Lands, also called the Stack: five to seven layers of land piled on top of each other, all the way to the height limit. Some are dry. Some are completely flooded.",
        "And there's a third kind, where all three directions break. It's called the Abyss, and without mods, it's effectively impossible to reach.",
        "The true Far Lands first appeared right after that March 2010 rewrite. Before it, an earlier Infdev build simply turned the whole world into solid stone, past thirty-three million blocks.",
    ]},
    {"id": "raro", "frases": [
        "The Far Lands don't just look wrong. They behave wrong.",
        "Up on the wall, rain falls black instead of blue. Lightning strikes the top, and you can't see it. It doesn't even start fires.",
        "Snow never piles up. The caves below sea level are flooded, and squid are everywhere.",
        "And the lag? It's not the terrain. It's thousands of blocks of sand and gravel, all falling at the same time.",
        "Keep going, and it gets weirder. At about sixteen point eight million blocks, the spawn chunk starts repeating.",
        "At thirty-two million, blocks stop existing, no mobs spawn, and the light stops working.",
        "And at about one billion blocks out, there's a second, even more stretched version. Players call it the Farther Lands.",
        "There's even a shortcut. The Nether is eight times smaller, so about one point five seven million blocks there takes you straight to the Far Lands. But step through a portal past four million in the Nether, and the game crashes.",
    ]},
    {"id": "notch", "frases": [
        "So what did Notch think about all this? In March 2011, he wrote a blog post about terrain generation.",
        "He said the world isn't infinite, but there's no hard limit either. It just gets buggier and buggier the further out you are.",
        "He even predicted the physics would break, and that a player could randomly fall into ground blocks.",
        "And then he wrote this: My gut feeling is that nobody ever has so far, and nobody will. Walking that far will take a very long time.",
        "[short pause] Besides, the bugs add mystery and charisma to the Far Lands.",
    ]},
    {"id": "kurt", "frases": [
        "That same month, a YouTuber named Kurt, known online as KurtJMac, uploaded the first episode of a series called Far Lands or Bust.",
        "At first, it was just a normal let's play. Then, in episode eleven, he made a decision. He would walk west until he reached the Far Lands. No mods. No cheats.",
        "He didn't walk alone. His wolf, Wolfie, came along for the whole trip.",
        "Walking nonstop, the journey takes around eight hundred hours. Notch himself did the math.",
        "So Kurt did it a little at a time, episode after episode, and turned every step into money for charity. First for Child's Play, then for many other causes.",
        "Notch's gut feeling said nobody would ever do it. Kurt had a wolf, and a lot of free evenings.",
        "There was just one problem. The Far Lands were about to disappear.",
    ]},
    {"id": "quitadas", "frases": [
        "In September 2011, Beta 1.8, the Adventure Update, arrived with a brand new terrain generator.",
        "It didn't exactly delete the Far Lands. It pushed them about fifty-three quadrillion blocks away, where nobody can reach them without mods.",
        "And here's the irony. That same update added a brand new splash text to the title screen: Check out the far lands!",
        "As far as anyone can tell, Notch fixed the bug by accident.",
        "Weeks earlier, while fans argued about renaming the Endermen to Far Landers, Notch had tweeted: How about we just rename the far lands to the end instead? That name ended up on a whole dimension.",
        "Kurt's answer to the update was simple. He froze his game in Beta 1.7.3, the last version where the Far Lands still exist, and he never left it.",
        "Years later, Java Edition 1.8 added a proper world border at twenty-nine million, nine hundred ninety-nine thousand, nine hundred eighty-four blocks. More than twice as far as the old Far Lands. A clean, glowing wall instead of a broken one.",
        "On Pocket Edition, the Far Lands came back with infinite worlds, and they lasted until Bedrock 1.17.30. On some devices you got the wall. On others, just an empty ocean and bedrock.",
        "Some even had a skygrid: single blocks hanging in the air, in a perfect grid, as far as you could see.",
    ]},
    {"id": "llegada", "frases": [
        "Meanwhile, Kurt kept walking. And the further he got, the more the world started to shake.",
        "That shake isn't the Far Lands. It's a different precision bug, and it doubles again and again with distance. Past eight million, three hundred eighty-eight thousand blocks, everything jumps a full block at a time.",
        "In episode four hundred seventy, in 2015, Kurt noticed the jitter had doubled. In 2020, past four point one nine million blocks, it doubled again. He kept walking.",
        "In 2024, Guinness World Records gave him the record for the most money raised by a charity walk in a video game.",
        "Was he the first to arrive? No. In June 2020, a player called KilloCrazyMan finished his own walk, and Notch donated six thousand dollars.",
        "Notch tweeted: Turns out I was wrong about nobody ever walking to farlands!",
        "Then, on Saturday, October 4th, 2025, live on stream, Kurt pressed F3 and read twelve million, five hundred fifty thousand, eight hundred twenty-five. He was standing on the Far Lands.",
        "A sign now marks the spot: Here Farlanders first set foot upon Far Lands. October 4, 2025.",
        "Fourteen and a half years. Eight hundred fifty-three episodes. More than half a million dollars for charity.",
        "About a month later, Mojang added a new splash text, just for him: One does not simply walk to the Far Lands.",
        "And in 2026, Mojang made a whole video about his walk. In their own words: We said it wasn't possible. Turns out we were wrong!",
    ]},
    {"id": "regreso", "frases": [
        "By then, the Far Lands had become a legend outside the game too. In Minecraft: Story Mode, one character's house is built right in the Far Lands. And in Super Smash Bros. Ultimate, Steve's Classic route is called Journey to the Far Lands.",
        "And that's where the story should have ended. Except, in September 2026, something strange showed up in Java Edition 26.3 Pre-Release 1.",
        "It wasn't in the patch notes. Players found it on their own: a hidden debug setting called ENABLE_FARLANDS, that turns off the Beta 1.8 fix.",
        "There's no button for it in any menu. You have to launch the game with special Java arguments.",
        "And with modern terrain, the classic Far Lands only show up in the Nether and the End. In the Nether, the broken walls rise over a sea of lava.",
        "Fifteen years after Notch removed them by accident, Mojang put them back on purpose.",
    ]},
    {"id": "cierre", "frases": [
        "So the Far Lands are a bug. A math mistake that Notch thought nobody would ever see.",
        "Instead, they became the most famous place in Minecraft, a place people spent fourteen years walking to.",
        "Speaking of long walks: in our last video, Foxitee3 commented that we should use our real voice, because it would be better. [deadpan] Great idea. We'll record it right after we walk to the Far Lands.",
        "If you like the hidden history behind every block, subscribe to Mapped in Blocks. And tell us in the comments: what's the farthest you've ever walked in a single world?",
        "And if you missed it, our last video tracks down a ghost that Mojang has removed thirty-three times.",
        "Somewhere out west, past twelve and a half million blocks, the wall is still standing. [short pause] Waiting for the next one to walk there.",
    ]},
]
