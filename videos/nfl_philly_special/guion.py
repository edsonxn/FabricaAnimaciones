# -*- coding: utf-8 -*-
"""GUION · nfl_philly_special — «Philly Special in 3D» (Snap Theory, EN INGLÉS; 1.er video del canal, 20-dic-2026).
Motor: SECUENCIA + Kit Atlas NFL 3D (sesión Gavilán `gavilan-nfl`): la jugada RECREADA es el clip. CERO metraje/fotos de la NFL
(Content ID apaga el doblaje; RGC §C14). Datos: investigacion.md (cada cifra/cita con su fuente; lo ⚠ no confirmado NO entra:
pistol vs shotgun → «standing back from the center»; diálogo → solo «Philly Philly?», que está en las dos versiones; cobertura de NE
→ solo lo que dicen las fuentes: Roberts sigue a Clement, Van Noy tarde, Jeffery se lleva a su corner, Smith también libre).
Atemporal: sin «hoy/esta temporada». La voz no cita fuentes (§R22). Canal nuevo sin comentarios de NFL: sin tarjetas (§R18, nunca inventar).
Voz Hank 6F5Zhi321D3Oq7v1oNT4 (la eligió el usuario el 20-dic entre 5 muestras de videos/_muestras_voz_nfl_en/).
"""

TITULO = "Philly Special in 3D: Why It FOOLED New England"
ARCHIVO = "nfl_philly_special"

MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
# Hank - Deep and Engaging Narrator (biblioteca pública, por id en cualquier cuenta)
VOZ = dict(motor="elevenlabs", voice_id="6F5Zhi321D3Oq7v1oNT4", modelo="eleven_v4_turbo", idioma="en", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "shout", "laugh", "cheer", "giggl"),
           referencia=r"C:\FabricaAnimaciones\videos\_muestras_voz_nfl_en\opcion_3_hank.mp3")
# ElevenLabs dice el inglés nativo: aquí solo lo que se oiga mal (oírlo antes de añadir)
FONETICA = {}

# 20-dic: Whisper escribe distinto nombres y cifras (Peterson/Pederson, Kelsey/Kelce, Jeffrey/Jeffery, Foals/Foles, Van Nooy,
# «1,151», «6'6"», «1.»/«One.»): transcripciones revisadas una por una, el texto dicho es el del guion → tope por frase
CER_MAX_POR_FRASE = {"banda_1": 0.024, "banda_2": 0.085, "banda_4": 0.033, "banda_6": 0.044, "cierre_1": 0.104, "cierre_3": 0.085, "contexto_0": 0.038, "contexto_3": 0.026, "despues_1": 0.061, "despues_2": 0.189, "despues_3": 0.026, "formacion_10": 0.037, "formacion_1": 0.057, "formacion_8": 0.029, "formacion_9": 0.03, "jugada_11": 0.039, "jugada_1": 0.034, "jugada_2": 0.08, "jugada_6": 0.031, "jugada_8": 0.03, "origen_7": 0.031}
TAIL_MAX_POR_FRASE = {"jugada_6": 1.3}   # termina hablando («He's open too.»), transcripción completa

SECUENCIA = dict(
    fuente="yt",            # NO se baja nada de YouTube en este canal: todo el cuadro = tomas Atlas NFL + MG (efectos.py)
    video_s=0,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    yt=dict(sufijo="", min_s=40, max_min=300, alto=1080, evitar_canales=[]),
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = dict(   # §C14: música propia sin reclamos (nada de NFL Films ni himnos de equipos)
    estilo="Cinematic sports-documentary underscore: tight hybrid drums, deep sub pulses, muted electric guitar textures, "
           "soft analog synth arpeggios, tension that builds and releases, instrumental only, no vocals, unobtrusive under narration.",
    escenas={"intro": ("tense and charged, a ticking pulse, the play about to snap", 4),
             "contexto": ("big-game pressure, low drums building", 4),
             "banda": ("quiet, intimate, a held breath on the sideline", 3),
             "formacion": ("analytical, clean plucked synth grid, curious", 4),
             "jugada": ("tension winding up, then a release on the catch", 5),
             "origen": ("warm, nostalgic, a road-trip pulse across years", 4),
             "brady": ("ironic, light, a running gag with soft plucks", 3),
             "despues": ("triumphant but restrained, rising strings and drums", 5),
             "cierre": ("the opening pulse returns and resolves", 3)},
    tramos=[(["intro", "contexto"], "Begin with a tense ticking pulse; build big-game pressure; end on a held tone."),
            (["banda", "formacion"], "Quiet and intimate, then clean and analytical; end on a held tone."),
            (["jugada"], "Wind up the tension, release on the catch; end on a held tone."),
            (["origen", "brady"], "Warm and nostalgic, then light irony; end on a held tone."),
            (["despues", "cierre"], "Restrained triumph, then the opening pulse returns and resolves into silence.")])

ESCENAS = [
    # GANCHO (la mejor animación del video, §R61): la jugada COMPLETA en 3D a velocidad real (estadio de noche, la cámara baja
    # sobre la zona de anotación), luego se CONGELA en el instante del pase y la cámara gira alrededor de Foles solo.
    {"id": "intro", "pre": 0.3, "frases": [
        "Fourth and goal from the one. Thirty-eight seconds before halftime of the Super Bowl.",
        "The quarterback walks away from his spot, waving his arms like he's changing the play.",
        "The ball goes to the running back. Then to a tight end running the other way.",
        "[short pause] And the tight end throws it. To the quarterback. [deadpan] Nobody is anywhere near him.",
        "This is the Philly Special. The most famous trick play in football.",
        "Today we're rebuilding it in 3D, player by player, to find the exact moment New England lost it.",
        "And by the end, you'll see why the Patriots should have known it was coming. [short pause] They had run it themselves.",
    ]},
    {"id": "contexto", "frases": [
        "Super Bowl fifty-two. February 4th, 2018. U.S. Bank Stadium, in Minneapolis.",
        "On one side, the Patriots, with Tom Brady and Bill Belichick, favorites by four and a half points.",
        "On the other, the Eagles, with their backup quarterback, Nick Foles, playing only because Carson Wentz had torn his ACL in December.",
        "And this game was a shootout. Just before this drive, James White ran it in from twenty-six yards. New England missed the extra point. Fifteen to twelve, Eagles.",
        "Philadelphia got the ball back with about two minutes left in the half, and Foles found rookie Corey Clement on a wheel route for fifty-five yards.",
        "Two runs later, the ball sat on the New England one. Third down, an incomplete pass to Alshon Jeffery.",
        "Fourth and goal. Thirty-eight seconds left. And Philadelphia called its first timeout.",
    ]},
    {"id": "banda", "frases": [
        "Any coach takes the field goal here. Three easy points, a six-point lead at halftime.",
        "Doug Pederson had already told his staff on the headset: We're going for it right here.",
        "Foles jogged to the sideline. And this is the part NFL Films caught on a microphone.",
        "Foles looks at his coach and asks: [short pause] Philly Philly?",
        "[short pause] Pederson thinks about it for a second. Yeah, let's do it.",
        "[amused] Here's the funny part. The play wasn't called Philly Philly. Foles said the name wrong. In the huddle, he called it right: Philly Special.",
        "Foles said later it felt almost like playing backyard football. And one receiver, Torrey Smith, didn't even hear the call, so they had to repeat it.",
    ]},
    {"id": "formacion", "frases": [
        "Let's freeze the field and build it, piece by piece.",
        "Five linemen. Jason Kelce, number sixty-two, at center.",
        "Nick Foles, number nine, standing back from the center. Corey Clement, number thirty, right behind him.",
        "On the left, a tight bunch: Torrey Smith, Zach Ertz, and the third tight end on the depth chart, Trey Burton, number eighty-eight.",
        "Alone on the right, Alshon Jeffery, number seventeen.",
        "Now watch the quarterback. Before the snap, Foles starts shouting and pointing, like he's changing the protection.",
        "He walks up to the line, next to right tackle Lane Johnson, and gives him a pat. He looks like a guy who's done with this play.",
        "That's the trick. Foles can't be a receiver from under the center. By stepping out of the backfield, he becomes a legal target.",
        "And there's a twist. The NFL needs seven players on the line. In the photos, you can count only six. Jeffery looks a step too far back.",
        "Rules analyst Mike Pereira said it on TV: They lined up wrong. The league said the officials judged Jeffery was close enough.",
        "And Jeffery knew it. Before the snap, he pointed at the line judge, again and again, and got a nod.",
    ]},
    {"id": "jugada", "frases": [
        "Now, let's run it. In slow motion.",
        "While Foles is still talking to his tackle, Kelce snaps the ball. Not to Foles. Directly to Corey Clement.",
        "That snap was the hardest part of the play. Foles is six foot six. Clement is five ten. And Kelce snaps it hard.",
        "Clement runs to his left. And the defense goes with him. Linebacker Elandon Roberts, number fifty-two, follows him step for step.",
        "Behind the formation, Trey Burton is running the other way. Clement flips him the ball. A reverse.",
        "Burton catches it around the eight-yard line, moving right. Now the whole defense has to turn around.",
        "On the far side, Jeffery drags his cornerback out of the picture. Torrey Smith slips behind the coverage. He's open too.",
        "And Foles? He waited a beat after the snap, selling it. Then he drifted into the end zone, toward the right corner.",
        "Linebacker Kyle Van Noy, number fifty-three, reacts. [short pause] Too late.",
        "Here's what almost nobody knew. For Burton, throwing wasn't the plan. His first three options were to run it. The pass was option number four.",
        "But New England had the run sealed. So Burton threw it softly. Pederson had told him: like a butterfly with sore feet.",
        "Foles catches it alone in the corner of the end zone. Touchdown. Twenty-two to twelve.",
        "And on the New England sideline, safety Patrick Chung said it out loud: They drew it up good.",
    ]},
    {"id": "origen", "frases": [
        "So where did a play like this come from? [short pause] A napkin.",
        "In 2011, at Gray Military Academy, a small school in South Carolina, Hunter Spivey drew it up. He called it Detroit. D, for direct snap.",
        "A year later, he challenged Clemson's offensive coordinator, Chad Morris, at a coaching clinic. Morris drew it on a napkin right there.",
        "Clemson ran it with receiver DeAndre Hopkins throwing a two-point conversion to his own quarterback.",
        "Then it went to Texas, to Westlake High School, where they called it Money 5. [short pause] Westlake is Nick Foles's high school.",
        "On January 1st, 2017, the Chicago Bears ran it against the Vikings, and quarterback Matt Barkley caught the touchdown. The Bears called it the Clemson Special.",
        "Look at where that happened. U.S. Bank Stadium. The same building, the same end zone as the Super Bowl, thirteen months earlier.",
        "And the decoy on that Bears play? Alshon Jeffery. The same receiver who was standing alone on the right in the Super Bowl.",
        "In Philadelphia, an assistant named Press Taylor kept trick plays in a folder. When offensive coordinator Frank Reich asked for his five best ideas, this one was in the list.",
        "They almost used it in the NFC Championship against the Vikings. Reich saved it, because that game was already decided.",
    ]},
    {"id": "brady", "frases": [
        "Now here's the irony. The Patriots had already seen this kind of play. In 2015, against these same Eagles, New England ran a version where Tom Brady caught a pass for thirty-six yards.",
        "And in this Super Bowl, in the second quarter, they tried it again. Third and five, at the Philadelphia thirty-five.",
        "Brady hands off to James White. White pitches to Danny Amendola. Amendola throws back to Brady. [short pause] Wide open.",
        "[deadpan] And the ball goes right through Brady's hands.",
        "New England went for it on fourth down. And failed.",
        "Same game. Almost the same play. One quarterback dropped it. The other one caught it in the end zone.",
    ]},
    {"id": "despues", "frases": [
        "That touchdown sent the Eagles into halftime up by ten. And the second half was even wilder.",
        "Brady threw for five hundred and five yards, a Super Bowl record. And lost.",
        "The two teams combined for one thousand, one hundred and fifty-one yards, the most in any NFL game ever. And there was only one punt all night.",
        "With just over two minutes left, Brandon Graham stripped the ball from Brady. Philadelphia won, forty-one to thirty-three. Their first Super Bowl title ever.",
        "Nick Foles was named MVP. And he became the first player to throw and catch a touchdown in the same Super Bowl.",
        "The Eagles put the play on their championship rings: one hundred twenty-seven diamonds. Thirty, plus eighty-eight, plus nine. Clement, Burton, Foles.",
        "Later that year, a bronze statue of Foles and Pederson went up outside the Eagles' stadium, frozen in that exact conversation.",
        "And the name that Foles got wrong? It turned into a play of its own. The next season, the Eagles ran Philly Philly, copied from the play Brady dropped.",
        "As for the Patriots, more than a year later, linebacker Kyle Van Noy was still bringing it up. When you've been hit with that dumb Philly Special, he said, that's an everlasting thought in your mind.",
    ]},
    {"id": "cierre", "frases": [
        "So why did it work? Three things.",
        "One. The quarterback acted like he wasn't part of the play, so nobody covered him.",
        "Two. The reverse turned the whole defense around, at the worst possible moment.",
        "Three. A coach who said yes on fourth and goal in the Super Bowl, when everyone expected a field goal.",
        "This is Snap Theory. Every play, rebuilt in 3D. If you want to see the next big play taken apart like this, subscribe, and turn on notifications.",
        "And tell us in the comments: which play should we rebuild next?",
        "Because the next Philly Special is already sitting in some coach's folder. [short pause] Waiting for fourth and goal.",
    ]},
]
