# -*- coding: utf-8 -*-
"""GUION · fls_fricks — primer video de Full Loot Stories (EN INGLÉS). Datos: investigacion.md. Voz Zane.
Atemporal; la voz no cita medios (§R22); lo no comprobado va atribuido («by the guild master's count», «reportedly»)."""

TITULO = "The Spy Who EMPTIED a Guild in Albion Online"
ARCHIVO = "fls_fricks"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 84
VOZ = dict(motor="elevenlabs", voice_id="G4MBEL8urIiRY12lcDzS", modelo="eleven_v4_turbo", idioma="en", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "shout"),
           referencia=r"C:\FabricaAnimaciones\videos\_atlas_albion\voz\zane3.mp3")
FONETICA = {}
# Falsas alarmas comprobadas (25-dic): Whisper escribe «guild» por «guild's» y «3.6 billion» por «three point six billion»; el resto, exacto
CER_MAX_POR_FRASE = {"night_0": 0.02, "tape_3": 0.17}

SECUENCIA = dict(
    fuente="yt", video_s=99999, clip_s=8.0, transicion="slideleft", fundido=0.35, ambiente=0.0, ambiente_por={},
    recorte_por={"scene-011": 0.04, "scene-043": 0.04, "scene-044": 0.04},   # barras a los lados (OlLFXJJBU00)
    yt=dict(sufijo="Albion Online", min_s=60, max_min=240, alto=1080, evitar_canales=[],
            evitar_palabras=["reaction", "podcast", "tier list", "shorts", "#shorts", "guide", "explained", "news", "mobile"]))
TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = dict(
    estilo="Dark medieval heist underscore: low strings, muted frame drum, plucked lute and hurdy-gurdy drones, tense and patient, "
           "instrumental only, no vocals, unobtrusive under narration.",
    escenas={}, tramos=[(["intro", "world", "fricks"], "Begin tense and quiet, open into a wide medieval theme; end on a held tone."),
                        (["climb", "night", "note"], "Patient stealth pulse that tightens, then an ironic calm; end on a held tone."),
                        (["theories", "after"], "Investigative, plucked and dry, slightly wry; end on a held tone."),
                        (["test", "tape"], "Curious ticking pulse that grows into dread; end on a held tone."),
                        (["lesson"], "The opening motif returns, solemn, then fades into silence.")])

ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[serious] In 2020, an Albion guild lost over a billion silver. Nobody drew a sword.",
        "The thief didn't break in. The guild voted them in.",
        "And on the way out, they left a note, politely asking for their permissions to be removed.",
        "[short pause] This is the story of a guild that trusted the wrong player. And of what happened when somebody tested everyone else.",
    ]},
    {"id": "world", "frases": [
        "Albion Online is a game about losing things.",
        "Out here, in the Outlands, whoever kills you can take what you were wearing, and everything you were carrying.",
        "Your sword. Your armor. The horse you rode in on.",
        "So almost nobody lasts out here alone. You join a guild. And sooner or later, a guild needs somewhere to keep its things.",
        "In January of 2020, an update called Queen let guilds build their own bases in the middle of the Outlands. Hideouts, with a bank inside.",
        "[thoughtful] Walls keep your enemies out. But the bank runs on something softer. Somebody has to decide who gets to open it.",
    ]},
    {"id": "fricks", "frases": [
        "One of the guilds living that life was called Fricks. And it had a very unusual reputation. It was nice.",
        "It took in beginners. The players who still hadn't learned which road would get them killed.",
        "It belonged to an alliance called CLAP. And it chose its officers with an internal vote.",
        "Convince enough people, and you're in the inner circle.",
        "[deadpan] Which is a lovely idea. It's also a security system that runs on applause.",
    ]},
    {"id": "climb", "frases": [
        "One member turned out to be very convincing. We're leaving their name out. This is about a heist, not a manhunt.",
        "They joined the events. They made themselves useful. Someone from the guild would later remember them as helpful.",
        "Then came the vote. And they won.",
        "Some players suspected the votes had been bought. The thief had another explanation. We'll get to it, because it's worse.",
    ]},
    {"id": "night", "frases": [
        "[serious] September, 2020. The guild's stores start going empty.",
        "Nobody storms the gate. Nobody sounds an alarm. An officer is moving guild property, and that's what officers do.",
        "By the guild's account, its leaders understood what had happened at the same moment a message appeared in their own Discord.",
        "The guild master's count went past one billion silver. And they were still counting.",
        "To picture that: a solid set of gear to lend a newer player can be worth about two million.",
        "[short pause] A billion is five hundred of them. Five hundred beginners, dressed from head to toe.",
    ]},
    {"id": "note", "frases": [
        "Now, the note. It wasn't angry. That's what makes it so strange.",
        "The thief said they had enjoyed the guild. They had enjoyed the events. And robbing it had been the goal all along.",
        "They said the alliance had enemies who would pay to see it hurt from the inside. That a good spy takes the long road: first the trust, then everything else.",
        "And that vote? They claimed they'd had help. That there were, in their words, many rats in the alliance.",
        "[deadpan] Then, a courtesy. Would somebody please remove their Discord permissions? Wrecking the server, they explained, would be in bad faith.",
        "[amused] A billion silver, gone. But the chat channels? A thief has to have principles.",
        "[thoughtful] Look at what that note does, though. The silver only leaves once. The word rats stays, and every officer has to look at every other officer.",
    ]},
    {"id": "theories", "frases": [
        "So, a master spy. Case closed? Not quite.",
        "Because other players remembered a different story.",
        "In that one, the thief had just lost a mammoth in battle. A war mount, and a painfully expensive one.",
        "They'd been shut out of the guild's big fights. They'd stormed off for five days.",
        "In that version, there is no long con. There's a grudge, an open chest, and a note written afterwards to make it look like a plan.",
        "A spy who waited for the perfect moment. Or a sore loser with the right permissions. The reports never settled it.",
        "And for the guild, it makes no difference. The chest is exactly as empty.",
    ]},
    {"id": "after", "frases": [
        "Either way, the thief now had every bank robber's problem. What do you do with it all?",
        "They reportedly tried to sell the loot in a Discord community with more than ten thousand members. The community banned them.",
        "They went looking for a new home. The big guilds said no.",
        "One guild did say yes. According to other players, it was a prank: let them in, just to leave them stuck on a three day cooldown.",
        "And the game itself? None of the reports mention a ban from Albion. Players argued over whether this was cheating, or exactly what the game is about.",
    ]},
    {"id": "test", "frases": [
        "Maybe Fricks was just unlucky. One bad apple. Well, somebody actually tested that.",
        "An Albion YouTuber called SwoleBenji built a guild for his own viewers, and filled its chests with gear to borrow.",
        "The deal was simple. Take a set worth about two million silver. Use it. Bring it back.",
        "He promised a reward for honesty. Four times what the set was worth. Then ten times. Then a hundred.",
        "That's two hundred million silver, for returning something worth two.",
        "By his count, hundreds of people took that test.",
        "[short pause] The number who put the gear back was zero.",
        "Some swore they had died and lost it. He checked their death records. They hadn't died.",
        "He asked them why. One answer was three words long. [deadpan] Because I can.",
    ]},
    {"id": "tape", "frases": [
        "[serious] And then, there's the heist you can actually watch.",
        "In July of 2025, a recording surfaced from the European server. The guild is called EQMS. No voice. No face. Just a cursor.",
        "Watch the number at the bottom. That's the game's own estimate of what's inside each chest.",
        "Three point six billion. [short pause] Click. One point eight. [short pause] Click. Eight hundred million.",
        "Armor. Empty. Weapons. Empty. Then almost three and a half billion in refined materials.",
        "We added it up. In about sixty-five seconds, more than nine billion silver leaves the guild's chests, and lands in a row of numbered ones.",
        "Some of it isn't even stolen. It's destroyed, on purpose, one confirmation at a time.",
        "Guildmates ride past the whole time. Nobody stops. From the outside, it looks like somebody tidying up.",
        "And in the corner of the screen, the guild's own guards send a warning. Hostiles spotted. [short pause] Outside.",
        "The video's title says fifteen billion. We can't confirm the total. But nine of it is right there on the screen.",
    ]},
    {"id": "lesson", "frases": [
        "Three guilds. And not one of them was beaten.",
        "Albion will let you build walls. It will let you hire an army. None of it matters to someone you gave the key to.",
        "[serious] In Albion, the deadliest weapon is trust.",
        "So, which one was it at Fricks? The patient spy, or the sore loser? Tell me what you believe.",
        "And if you like stories where losing means losing everything, subscribe. There are bigger vaults than this one.",
    ]},
]
