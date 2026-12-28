# -*- coding: utf-8 -*-
"""GUION · mc_mobs_secretos — «13 Minecraft Mobs Hiding DISTURBING Secrets» (Mapped in Blocks, EN INGLÉS; 4.º video, 1.ª LISTA).
Motor: SECUENCIA YT (gameplay puro, §R71) + Kit Atlas VOXEL ≥ 50 % (§C22). Datos: investigacion.md (cada uno con su fuente
primaria leída el 27-dic). Voz Alex. Atemporal. La voz no cita fuentes (§R22). Nada de C418/Lena Raine como MÚSICA (Disc 11 no
se nombra). `pausas` = silencio tras esa frase para que el SONIDO ORIGINAL del juego suene solo (§R17): lista en SONIDOS_DEMO.
Entrada directa al puesto 13: los dos videos medidos pierden ~45 % del público antes del 10 %.
"""

TITULO = "13 Minecraft Mobs Hiding DISTURBING Secrets"
ARCHIVO = "mc_mobs_secretos"

MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="yl2ZDV1MzN4HbQJbMihG", modelo="eleven_v4_turbo", idioma="en", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "shout", "laugh", "cheer", "giggl"),
           referencia=r"C:\FabricaAnimaciones\videos\_muestras_voz_mc_en\opcion_1_alex.mp3")
FONETICA = {"bunnymurder": "bunny murder", "Åberg": "Oberg", "T N T": "TNT"}

# 27-dic: transcripción completa comprobada frase por frase; Alex termina hablando hasta el final (cola) y Whisper escribe 175 / 1,200 / Pierce
TAIL_MAX_POR_FRASE = {"p12_3": 1.3, "p10_3": 1.3, "p5_3": 1.3, "p4_5": 1.3, "p2_3": 1.45}
CER_MAX_POR_FRASE = {"p11_4": .03, "p4_1": .035, "p2_1": .17, "p2_3": .13}

SECUENCIA = dict(
    fuente="yt", video_s=99999, clip_s=8.6, transicion="slideleft", fundido=0.35, ambiente=0.0, ambiente_por={},
    recorte_por={"scene-016": (0, .033, 0, .033), "scene-021": (0, .033, 0, .033), "scene-030": (0, .004, 0, 0), "scene-032": (.005, 0, .005, 0),
                 "scene-050": (0, 0, .018, 0), "scene-051": (0, 0, .018, 0), "scene-066": (.011, 0, .011, 0),
                 "scene-074": (0, .042, 0, .036)},   # 27-dic: franjas negras de los clips
    yt=dict(sufijo="Minecraft", min_s=40, max_min=300, alto=1080,
            evitar_canales=['Ossy Flawol', 'kwproductions4all', 'SkitlessQ', 'LowLevelNoob', 'BoxBlair', 'GrammaCrackers',
                            'Replaying Classics', 'ducethecat', 'FurtherSecrets', 'notgracelive', 'ISAAK', 'Dultrax', 'Nexint',
                            'SalC1 and Minecraft@Home', 'Minecraft@Home', 'SalC1', 'AntVenom', 'TheAetherGamer', 'FixLab',
                            'Pawin Vechanon', 'toBlue49', 'BrosClanYt', 'CorruptedTree',
                            # 27-dic: explicadores con tarjetas/cara de los mismos temas
                            'Block Facts', 'Skip the Tutorial', 'PrestonPlayz', 'EYstreem', 'Farzy', 'Flush', 'Wifies', 'Crescendex',
                            'Flatlife', 'Sipover', 'PARSULY', 'MagmaMusen'],
            evitar_palabras=["reaction", "react", "podcast", "tier list", "news", "shorts", "#shorts", "trailer", "ai cine",
                             "ai movie", "ai generated", "animation", "realistic", "100 days", "explained", "origins", "lore",
                             "facts", "secrets", "myth", "scary", "horror", "mod ", "mods", "modded", "addon", "how to", "tutorial",
                             "story of", "every mob", "vs "]),
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = dict(   # §C22: NADA de C418/Lena Raine; de la biblioteca propia (fab.py biblioteca usar)
    estilo="Sparse eerie ambient piano with soft analog pads, music box touches and distant low drones, investigative, "
           "instrumental only, no vocals, unobtrusive under narration.",
    escenas={"p13": ("night, eerie, a lullaby gone wrong", 4), "p12": ("tense, ticking fuse", 4), "p11": ("melancholic, warm and sad", 3),
             "p10": ("dark cave, uneasy", 4), "p9": ("playful with a dark turn", 3), "p8": ("nostalgic, tender, ruins in the sky", 3),
             "p7": ("lonely, ghostly", 3), "p6": ("creeping suspense, near silence", 4), "p5": ("tender, a lost pet", 2),
             "p4": ("deep dark drones, heartbeat", 5), "p3": ("ominous investigation", 5), "p2": ("underwater, melancholic wonder", 3),
             "p1": ("cosmic dread, slow collapse", 5), "cierre": ("quiet, unresolved", 3)},
    tramos=[(["p13", "p12"], "Begin from silence, eerie lullaby, then tense; end on a held tone."),
            (["p11", "p10"], "Melancholic, then uneasy; end on a held tone."), (["p9", "p8"], "Playful, then nostalgic; end on a held tone."),
            (["p7", "p6"], "Lonely, then creeping suspense; end on a held tone."), (["p5", "p4"], "Tender, then deep and dark; end on a held tone."),
            (["p3", "p2"], "Ominous investigation, then melancholic wonder; end on a held tone."),
            (["p1", "cierre"], "Cosmic dread building slowly, then quiet; fade into silence.")])

ESCENAS = [
    {"id": "p13", "num": 13, "pre": 0.3, "pausas": {0: 2.6, 1: 0.5}, "frases": [
        "Listen to this.",
        "That's a phantom. And that scream belongs to a real baby.",
        "When Mojang's sound designer, Samuel Åberg, needed a voice for the monster that hunts you when you don't sleep, he used recordings of his own baby son, screaming.",
        "He buried the sound under heavy effects, and put it in the sky of every world.",
        "[deadpan] So if you stay up for three nights in Minecraft, what comes for you is a crying baby. Any parent will tell you that's realistic.",
        "And that's only number thirteen. These are thirteen mobs you've met a hundred times, and the disturbing things hiding behind them. The last one has been doing something to your world this whole time.",
    ]},
    {"id": "p12", "num": 12, "pausas": {2: 2.4, 4: 2.2}, "frases": [
        "Number twelve. The creeper.",
        "You know the hiss, and you know what comes next.",
        "But that isn't the sound of an explosion.",
        "The game's first composer, Daniel Rosenfeld, didn't have any explosions. What he could easily find on the internet were gunshots. So he took gunshots, and slowed them down.",
        "And the game slows them down again, every time a creeper goes off.",
        "Even the hiss is borrowed. It's the fuse of a block of T N T, played at half speed.",
        "Jeb, who runs the game today, has admitted that a monster like this probably wouldn't be added anymore. It destroys what players build. The creeper only survives because it's famous.",
        "[short pause] So the most famous monster in Minecraft is a burning fuse, followed by a gun.",
    ]},
    {"id": "p11", "num": 11, "pausas": {}, "frases": [
        "Number eleven. The strider.",
        "Take one out of the lava and it turns purple, and starts to shiver. It looks sad. The first version was much worse.",
        "In an early build, a strider on dry land pulled its legs into its body.",
        "Then it bounced around, helpless, taking damage, until it died.",
        "The developer who made it, Brandon Pearce, called that kind of sad, and took it out. Now they're only cold.",
        "But something stayed. Players dig little pools of lava at home, just to keep their striders warm. The game never asks them to.",
    ]},
    {"id": "p10", "num": 10, "pausas": {1: 2.3, 5: 1.8}, "frases": [
        "Number ten. The zombie.",
        "This is the first monster most of us ever heard in the dark.",
        "It isn't an actor. It's a sick man.",
        "Rosenfeld had a horrible flu, and his throat was destroyed. Most people would go to bed. He decided it was the perfect day to record a zombie.",
        "So he leaned into a microphone, and gurgled.",
        "And here's the strange part. Rosenfeld also did the voice of the villagers. That hmm is him too.",
        "So when a zombie breaks down a door and catches a villager, it's the same man on both sides. [deadpan] He's hunting himself.",
    ]},
    {"id": "p9", "num": 9, "pausas": {5: 2.2}, "frases": [
        "Number nine. The parrot, and the cookie.",
        "Before parrots were officially released, you tamed them by feeding them cookies. Cute, right? There was one problem. Chocolate is poison for real parrots.",
        "Players asked Mojang to change it, before some kid tried it on a real pet.",
        "They did more than change it. Now, on Java Edition, one cookie kills a parrot instantly. And the damage it does is a three, followed by thirty-eight digits.",
        "To compare: the ender dragon has two hundred health.",
        "And if you keep yours alive, listen closely. One of its normal sounds is a word.",
        "It's saying hello.",
    ]},
    {"id": "p8", "num": 8, "pausas": {}, "frases": [
        "Number eight. The iron golem.",
        "Sometimes a golem stops in the middle of the village, and holds out a poppy to a child.",
        "It's the sweetest thing in the game, until you know where it comes from.",
        "It's a tribute to Castle in the Sky, the 1986 film by Hayao Miyazaki. In it, a giant robot covered in moss is the last guardian of an empty city.",
        "The people it protected are long gone. And the robot offers a flower, to be left at a grave.",
        "[short pause] So next time a golem hands a flower to a little villager, remember what the flower was for.",
    ]},
    {"id": "p7", "num": 7, "pausas": {1: 2.6, 4: 2.4}, "frases": [
        "Number seven. The ghast.",
        "Out in the Nether, this can sound like someone crying.",
        "It's Rosenfeld's cat.",
        "He said the cat had a strange habit. If you woke him up, he sounded very human. One day there happened to be a microphone next to him when he complained.",
        "And there's another ghast sound, one that has been sitting in the game's files, unused, for over a decade. The file is called affectionate scream.",
        "[deadpan] We have no idea who the ghast was being affectionate to, and we're not going to ask.",
    ]},
    {"id": "p6", "num": 6, "pausas": {1: 2.4}, "frases": [
        "Number six. The creaking.",
        "It only moves when you look away. And when it does, it sounds like this.",
        "There's wood in there. Twigs, dead leaves, an old chair dragged across the floor.",
        "But the sound designer wanted the walk to feel like bones. So he also recorded teeth.",
        "And a man at Mojang, Anthony Toczek, gave them something else. The cracking of his own knuckles.",
        "So when you hear a creaking coming closer in the Pale Garden, part of what you hear is a person.",
    ]},
    {"id": "p5", "num": 5, "pausas": {}, "frases": [
        "Number five. A rabbit called Toast.",
        "Put a name tag on any rabbit, write the word Toast, and its fur changes. Black and white, with a pattern no other rabbit has.",
        "Toast was real. In June 2014, a player wrote to Mojang for his girlfriend. Her rabbit had gone missing that week.",
        "She asked them to put him in the game, so she could remember him each time she played. And a developer, Ryan Holtz, did it.",
        "There's one last detail. If you breed Toast, the babies never look like him. In every world, you only get the one you name.",
        "[short pause] Meanwhile, in the game's files, the sound of a rabbit dying is called bunnymurder. So not everyone at Mojang was in the same mood.",
    ]},
    {"id": "p4", "num": 4, "pausas": {4: 2.6}, "frases": [
        "Number four. The warden.",
        "Mojang went through a hundred seventy-five designs to get this monster right. But the first one that walked in the dark was a cow.",
        "To test the darkness, they put a plain cow in a cave, and made the lights flicker around it.",
        "The disturbing part is in the final version. Look at its chest. Those shapes glowing between the ribs are souls.",
        "Its creator said those souls were incredibly important to its story. Now listen to it breathe, and to the heart.",
        "And one more thing. The warden is blind. But if you look through its eyes in Spectator mode, it can see perfectly. Players reported it as a bug. Mojang's answer: it works as intended.",
        "The game never tells you whose souls they are. It only shows you that they're inside, and that they glow with every heartbeat.",
    ]},
    {"id": "p3", "num": 3, "pausas": {2: 2.3, 3: 4.2, 5: 2.0, 6: 2.6}, "frases": [
        "Number three. The ravager.",
        "It looks like an animal. A big, angry bull that the pillagers ride into your village. So let's listen to one dying.",
        "This is a ravager.",
        "And this is a pillager, one of the raiders who ride it. First at normal speed, and then slowed down to seventy percent.",
        "It's the same scream. And it isn't the only one. We compared the files.",
        "This is a villager, refusing a trade.",
        "And this is the ravager breathing.",
        "There's an evoker in there too. Under the armor, the beast speaks with the voices of people.",
        "[short pause] Mojang never explained what a ravager is made from. We'd rather not know.",
    ]},
    {"id": "p2", "num": 2, "pausas": {}, "frases": [
        "Number two. The axolotl.",
        "The blue one is the rarest thing you can breed in the game. One chance in one thousand two hundred.",
        "That number isn't there for balance. It's a count.",
        "When Mojang was making the axolotl, there were only about one thousand two hundred of them left in the wild. In the whole world.",
        "Their last home is the canals of Xochimilco, in Mexico City. And in the wild, they're almost gone.",
        "So every time you breed two axolotls and hope for a blue one, your odds are the entire species.",
        "And there's a message about them. In the notes of an old Minecraft launcher update, someone hid a line in the alphabet of the enchanting table. Translated, it says: The axolotls are not what they seem.",
        "[deadpan] Nobody at Mojang has explained that one either. They're very good at not explaining things.",
    ]},
    {"id": "p1", "num": 1, "pausas": {1: 2.0}, "frases": [
        "Number one. The enderman.",
        "You've seen it a thousand times. A tall black figure, in the distance, carrying a block of grass.",
        "It looks random. Almost funny. It takes a block from here, and leaves it over there. Players have joked about it since 2011.",
        "But an official Minecraft book, about how the game was designed, calls the reason a well-kept secret.",
        "The endermen are trying to bring about the collapse of all dimensions.",
        "The blocks they move are key to the world's existence. And they're taking them away, one at a time.",
        "It's hilariously slow, the book admits. But they have eternity on their side.",
        "So that hole you found in your lawn, the one you filled with dirt and forgot about, wasn't a glitch. It was progress.",
    ]},
    {"id": "cierre", "frases": [
        "Thirteen mobs you thought you knew. A baby, a gun, a sick man, a cat, a lost pet, and the slow end of the world.",
        "Which one got you? Tell us in the comments. And if you know a darker one, leave it there, because this list can grow.",
        "If you like what's hidden behind every block, subscribe to Mapped in Blocks.",
        "And if you want the one monster that was never in the game at all, our investigation on Herobrine is right here.",
        "[short pause] Before you go, check your world. Count the blocks.",
    ]},
]
