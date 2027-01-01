# -*- coding: utf-8 -*-
"""GUION · mc_ancient_city — «What Mojang HID Under Minecraft's Ancient City» (Mapped in Blocks, EN INGLÉS; 5.º video, UN misterio).
Motor: SECUENCIA YT (gameplay puro, §R71) + Kit Atlas VOXEL ≥ 50 % (§C22) con los PLANOS REALES del juego (.nbt del client.jar).
Datos: investigacion.md. Voz Alex. Atemporal. Nada de C418/Lena Raine ni discos. `pausas` = silencio para que el SONIDO ORIGINAL
del juego suene solo (§R17): sonidos_demo.py."""

TITULO = "What Mojang HID Under Minecraft's Ancient City"
ARCHIVO = "mc_ancient_city"

MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 84
VOZ = dict(motor="elevenlabs", voice_id="yl2ZDV1MzN4HbQJbMihG", modelo="eleven_v4_turbo", idioma="en", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "shout", "laugh", "cheer", "giggl"),
           referencia=r"C:\FabricaAnimaciones\videos\_muestras_voz_mc_en\opcion_1_alex.mp3")
FONETICA = {}
TAIL_MAX_POR_FRASE = {"cuarto_4": 1.15, "llave_11": 1.1}
CER_MAX_POR_FRASE = {"ciudad_4": .02, "portal_5": .02, "llave_6": .05, "casas_7": .03}   # sculk/Keraun: Whisper los escribe a su modo; llave_6 dice «are» por «were», se entiende igual

SECUENCIA = dict(
    fuente="yt", video_s=99999, clip_s=8.6, transicion="slideleft", fundido=0.35, ambiente=0.0, ambiente_por={}, recorte_por={},
    yt=dict(sufijo="Minecraft ancient city", min_s=40, max_min=300, alto=1080,
            evitar_canales=['Block Facts', 'Skip the Tutorial', 'PrestonPlayz', 'EYstreem', 'Farzy', 'Flush', 'Wifies', 'Crescendex',
                            'Flatlife', 'Sipover', 'PARSULY', 'MagmaMusen', 'CubeMoai', 'The Games Professor', 'Anqes', 'acetwothree',
                            'TheWitherKing', 'Knuxy', 'AntVenom', 'SalC1'],
            evitar_palabras=["reaction", "react", "podcast", "tier list", "news", "shorts", "#shorts", "ai generated", "animation",
                             "realistic", "explained", "origins", "lore", "facts", "secrets", "myth", "theory", "mod ", "mods",
                             "modded", "addon", "story of", "vs "]),
)
TRANSICIONES = [("continua", 0.1)] * 40

LYRIA = dict(   # §C22: NADA de C418/Lena Raine; de la biblioteca propia (fab.py biblioteca usar)
    estilo="Sparse eerie ambient piano with soft analog pads, deep cave drones and distant music box touches, investigative, "
           "instrumental only, no vocals, unobtrusive under narration.",
    escenas={"gancho": ("dark cave, a secret, suspense", 5), "ciudad": ("deep dark drones, uneasy silence", 4), "marco": ("ominous mystery, ancient ruins", 4),
             "puerta": ("creeping suspense, investigation", 4), "llave": ("curious investigation, playful mystery", 3), "cuarto": ("quiet wonder, abandoned classroom", 2),
             "casas": ("nostalgic, melancholic, abandoned home", 2), "otros": ("lonely, uneasy, footprints of strangers", 3), "portal": ("epic wonder, a door opens", 5),
             "nombre": ("ethereal then dark revelation", 5), "cara": ("ominous discovery", 4), "cierre": ("quiet, unresolved", 2)},
    tramos=[(["gancho", "ciudad"], "suspense"), (["marco"], "mystery"), (["puerta", "llave"], "investigation"), (["cuarto", "casas"], "nostalgic"),
            (["otros", "portal"], "lonely, then wonder"), (["nombre"], "revelation"), (["cara", "cierre"], "ominous, then quiet")])

ESCENAS = [
    {"id": "gancho", "pre": 0.3, "pausas": {2: 1.8}, "frases": [
        "There's a hidden door in Minecraft's Ancient City, and most players walk right over it.",
        "It has no handle, no button, and no sign. And in one of every three cities, it only opens for one sound.",
        "This one.",
        "That's you. Eating.",
        "Somebody built a secret room under the most dangerous place in the game. And the answer to who lived there was buried in the files.",
        "So we took the whole city apart, block by block. We found a door, a key, a machine, and a name. The name is the part that keeps us up at night.",
    ]},
    {"id": "ciudad", "pausas": {3: 2.4, 5: 2.8}, "frases": [
        "This is an Ancient City. Its floor always sits at the same depth, minus fifty-one, in a darkness where nothing else is born.",
        "It can stretch for more than two hundred blocks. And look at what the streets are made of. Wool.",
        "That isn't decoration. Wool swallows footsteps. Whoever lived here paved an entire city so that nobody would hear them walk.",
        "Because of this.",
        "That's a sculk shrieker. Set it off once, and something under the ground takes notice.",
        "The fourth time, it comes.",
        "So remember the one rule of this place. Down here, sound is what kills you.",
    ]},
    {"id": "marco", "pausas": {}, "frases": [
        "And in the middle of all that silence stands this.",
        "A frame. Twenty-two blocks wide, eight blocks tall, facing the only road in.",
        "It's made of a block called reinforced deepslate, and it doesn't follow the rules. Pistons can't push it. The wither can't destroy it. Not even the dragon can.",
        "You can dig one out by hand, if you're patient. It takes more than a minute, and it gives you nothing.",
        "Every player who has ever seen it thought the same thing. That's a portal. So they tried to light it, and nothing happened.",
        "But there was a clue, long before anyone could walk in here.",
        "Months before the city was in the game, a test version already had this block. It had no picture, only the purple and black squares of a missing texture. And it had a name.",
        "Mysterious frame.",
        "And in a developer version made for China, there was a second one, with a hole through the middle. That texture was called sculk portal.",
        "A frame, and a portal. The files had already said it. When people asked, its creator only said that the block was doing its job. Adding mystery.",
    ]},
    {"id": "puerta", "pausas": {2: 1.8}, "frases": [
        "Now forget the frame, and look down.",
        "Under the wooden bridge, between the city center and its outer wall, there's a piece of wall that isn't a wall.",
        "It's a piston door.",
        "And behind it, in the dark, there's a sensor. It's listening through the floor, to whoever stands in front of that frame.",
        "The city center comes in three versions, and each one has a different lock.",
        "In the first one, any noise will do. Take a step, and the door opens. Nine seconds later, it closes behind you.",
        "The next one works like a light switch. One noise opens it, and it stays open, until something else makes a sound.",
        "[short pause] And then, there's the third lock.",
    ]},
    {"id": "llave", "pausas": {8: 1.0, 9: 1.8}, "frases": [
        "You see, that sensor doesn't only know that you made a noise. It knows what you did.",
        "In Minecraft, every action has a number. A footstep is a one. Eating, or drinking, is an eight. And this door only opens for an eight.",
        "Look at how they did it. Inside the machine, there's a furnace that has never been lit.",
        "Open it, and you'll find a wooden shovel, and twenty-four blocks of deepslate. It looks like garbage somebody forgot.",
        "It's not. A furnace filled exactly like that sends out a signal of seven. So the machine takes what it heard, and subtracts seven.",
        "Only an eight leaves a one. [deadpan] Somebody at Mojang used a shovel as a password.",
        "But how were you supposed to guess that you have to eat?",
        "They told you. In that version of the city, right in front of the frame, there's a chest. And it always holds the same thing.",
        "One golden apple.",
        "Eat it right there, and the wall opens.",
        "The key was on the table the whole time. People take the apple, put it in their pocket, and leave.",
        "And in the test versions, it wasn't an apple. It was a golden carrot. They changed the food, but they never changed the rule.",
    ]},
    {"id": "cuarto", "pausas": {}, "frases": [
        "So, what's down there? What does the scariest place in Minecraft hide behind a door like that?",
        "[deadpan] Homework.",
        "There's no treasure. There are small machines, already built, one next to the other.",
        "One of them has a target block, so you can see what happens when something hits it. Another one reads the page of a book on a lectern.",
        "And this one is made of lamps. It shows which blocks let a signal go through them, and which ones don't.",
        "This isn't a vault. It's a classroom. Somebody down here was learning how redstone works.",
        "And whoever it was, the lesson was never cleaned off the board.",
    ]},
    {"id": "casas", "pausas": {5: 2.0}, "frases": [
        "So who were the students? The city has no signs, and no names on the doors.",
        "But in the files, every ruin is a separate building. And every building has a name.",
        "Barracks. Camp. Chamber. Ice box. Sauna.",
        "Mojang wanted a place that once was full of life, and now has none. And those names tell you how that life was.",
        "They had a bath, with candles all around the water. They had barracks, and there's still a skull inside.",
        "And the ice box is exactly what you think. It's their fridge. The chest inside has its own list: stew, golden carrots, baked potatoes. Walk in, and step on the plates by the entrance.",
        "Two note blocks, hidden in the floor. In a city where sound can kill you, [deadpan] the refrigerator has a doorbell.",
        "By the way, a viewer called Keraun The King says that we'll have ten thousand subscribers in less than three months. We love the faith. That's more people than this city has seen in centuries, so if you want to help him win that bet, subscribe.",
    ]},
    {"id": "otros", "pausas": {}, "frases": [
        "But the people who built the city weren't the last ones to walk through it.",
        "Look at the light. Everything here burns blue. Soul fire, and soul lanterns.",
        "Except in some of the ruined halls. There, you'll find wooden beams, and normal torches. That looks like scaffolding. Like somebody came from outside, and tried to hold this place up.",
        "The wood is dark oak. It's what woodland mansions are made of, and we all know who lives in those.",
        "In The Rift, the official novel, that's who finds the city. A group of illagers. They moved in, and invented a sign language, so they could talk without making a sound.",
        "But they only found it. The ones who built it were already gone.",
        "[short pause] So where do you go, when you live at the bottom of the world?",
    ]},
    {"id": "portal", "pausas": {}, "frases": [
        "Through the frame.",
        "In twenty twenty-six, after four years of silence, Mojang finally turned it on. It wasn't here. It was in another game, Minecraft Dungeons Two.",
        "In front of the frame, there's a row of eight note blocks, one for each color. You play them in order, from red to purple, and the portal wakes up.",
        "Players had tried fire. They had tried everything you can throw or burn. And the key was a song.",
        "Think about that for a second. In this city, sound is what kills you. And sound is also the only way out.",
        "On the other side, there's a whole dimension. It's called the Sift. That's where sculk comes from.",
        "And it isn't empty.",
    ]},
    {"id": "nombre", "pausas": {5: 3.2}, "frases": [
        "These are the singers. They're peaceful. They don't have words, they only have songs. And they build golems, by singing until they come to life.",
        "They look harmless. But look at them again. The long body. The two horns. That blue green color.",
        "Now, every creature in a game has a real name, the one that only the developers see. For the singer, that name is in the files, on its own sounds.",
        "It isn't singer.",
        "[slowly] It's healthy warden.",
        "Healthy.",
        "So the thing that hunts you in the dark, blind, with souls trapped in its chest, might be one of them. A sick one.",
        "In the novel, there's a moment when the portal opens, and a singer sings through it. And the warden, in the middle of a fight, stops. And it starts to sway.",
        "Mojang has never explained that name. They only left it where somebody would find it.",
    ]},
    {"id": "cara", "pausas": {}, "frases": [
        "And then, they did it again. In your game.",
        "At the end of twenty twenty-six, Minecraft got an update about ice. Hidden in the list of changes, there was one block that had nothing to do with it. The notes only said that you could find it, somewhere.",
        "Somewhere was here. In the chests of the Ancient City.",
        "It's called chiseled soulshale. It isn't even in the Creative menu. And it has a face carved on it.",
        "It's the face of a singer.",
        "So it looks like somebody here knew exactly who was on the other side. And they carved their portrait in stone.",
        "In your world, that frame is still off. But Mojang has already announced that the Sift is coming to Minecraft. If the portal works there the way it did in Dungeons, then every Ancient City you've ever found has a door waiting in the middle.",
    ]},
    {"id": "cierre", "pausas": {1: 1.8, 5: 2.6}, "frases": [
        "So the next time you're down there, forget about the loot. Walk up to the frame, and eat something.",
        "And listen.",
        "If the wall opens, tell us what you found behind it. And tell us what you think the singers were running from.",
        "If you like what's hidden behind every block, subscribe to Mapped in Blocks.",
        "And if you want the story of a monster that was never in the game at all, our investigation on Herobrine is right here.",
        "[short pause] One last thing. If you hear this on the way out, don't run.",
        "[slowly] Try singing.",
    ]},
]
