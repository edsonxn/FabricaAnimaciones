# -*- coding: utf-8 -*-
"""CHOVY se quedó SOLO · ~12-13 min · canal «Crónicas de ligoleyen» (subida por Studio).
Estilo DOCUMENTAL POLÉMICO (30-nov-2026): kit nucleo/mg_docu_lol.py (MG pre-renderizados como clips) + VOD oficial y videos
reales de YouTube (docs/estilo_mg_docu.md § «Tema LoL»). Estructura de JUICIO a temperatura 7/10: acusación → pruebas →
defensa → veredicto «tú decides». Burla de canal, sin insultos.

DATOS VERIFICADOS (investigacion/expediente_chovy.md; solo [OFICIAL]/[CONFIRMADO], cero inventos):
- 8 Mundiales seguidos (2019-2026), 4 organizaciones, 0 títulos (Strafe 8-nov). Eliminado por: 2019 IG 3-1 · 2020 DAMWON 3-0
  (jungla Canyon) · 2021 T1 3-0 · 2022 DRX 3-1 · 2023 BLG 3-2 · 2024 T1 3-1 · 2025 KT 3-1 · 2026 final BLG 3-1.
- Títulos: LCK ×6, LCK Cup 2026, MSI 2024 y 2025, EWC 2025, oro Juegos Asiáticos; MVP de temporada LCK ×5.
- Worlds 2026: suiza 3-0 (IG, HLE, LYON), cuartos LYON 3-0, semis IG 3-0 (su partida 100 en Mundiales = juego 3), final BLG 3-1
  (14-nov, Barclays Center). G1 Gen.G Syndra · G2 BLG 53:16 Orianna · G3 BLG Annie · G4 BLG Akali (pelea del Barón 3 por 1; el «+6,5 mil de Gen.G» de Insider Gaming es FALSO: era de BLG, ver vod_final.md).
  MVP Knight 13/6/41 vs Chovy 17/17/18. Viper = compañero de Chovy en Griffin 2018-2019. BLG eliminó a los 4 coreanos.
- Knight en su directo: «tras un minuto de línea contra Chovy les dije que ganaríamos fácil» (Strafe 15-nov).
- Chovy (rueda de prensa): «mi confianza en que podemos hacerlo mejor… no ha cambiado» · «en la selección no pudimos ejecutar
  lo que habíamos decidido». Ruler: «lo siento por mis compañeros». Antes de la final (Inven 7-nov): «no hubo un solo Mundial en
  el que jugara solo para disfrutar». Directo 25-nov: «ganar es más cuestión de suerte» + «que el equipo juegue mal no puede ser
  excusa para que yo juegue mal» (decir «en su directo»).
- Gen.G: contratos de Kiin y Canyon vencen (oficial, 16-nov EE. UU.); 24-nov ficha Siwoo (Dplus KIA), Sharvel (DN SOOPers) y Cloud
  (academia de T1, debuta en la LCK); Duro sale. 2027: Siwoo-Sharvel-Chovy-Ruler-Cloud. Contrato de Chovy hasta 2027.
- HLE: Canyon (#1, 24-nov), Kiin (#2, 26-nov), Career (#3, 28-nov); Zeka y Gumayusi siguen → Kiin-Canyon-Zeka-Gumayusi-Career.
  Zeus vuelve a T1 (oficial 25-nov). HLE campeón del MSI 2026.
NO usar: lo que dice el video «2027 Gen.G», cualquier frase de Chovy sobre Kiin y Canyon, destino de Duro, Sharvel «pedido por
Chovy», edades/duración de contratos de los nuevos, tope salarial.
Comentarios (investigacion/comentarios.json, todos 21-23 nov, ninguno usado antes): 6 gracias + 3 críticas con contraburla.
La voz no cita fuentes. Sin [excited] ni [whispers].
"""
import json as _json
import os as _os

_D = _os.path.dirname(_os.path.abspath(__file__))
TITULO = "CHOVY se quedó SOLO: 8 Mundiales y cero títulos"
ARCHIVO = "lol_chovy_solo"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 104
# JC - Energetic News Broadcaster (ElevenLabs, español): la voz de siempre del canal
VOZ = dict(motor="elevenlabs", voice_id="4XUsiqPDK4UACIM2BILe", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.6,
           sin_etiquetas=("whisper", "excit"))
FONETICA = _json.load(open(_os.path.join(_D, "investigacion", "fonetica_lista.json"), encoding="utf-8"))
FONETICA.update({"Sharvel": "Shárvel", "Cloud": "Kláud", "Annie": "Áni", "Akali": "Akáli", "Griffin": "Grífin",
                 "DRX": "D R X", "DAMWON": "Damuón", "Hanwha Life": "Janjua Láif", "Friovy": "Friovi", "Whholf": "Uólf",
                 "Noizylol": "Nóisi lol", "MarcheToys": "Marche Tóis", "MarmoLimitSky": "Marmo Límit Skái",
                 "trevolchang": "Trévol Chang", "techno": "Tékno", "shaksword": "Shak suord", "SOOPers": "Súpers",
                 "Dplus KIA": "Di plas Kía", "KT": "Kei Ti", "Lehends": "Léjends"})
_ACE = _json.load(open(_os.path.join(_D, "voz_aceptada.json"), encoding="utf-8")) if _os.path.exists(_os.path.join(_D, "voz_aceptada.json")) else {}
CER_MAX_POR_FRASE = {k: v[0] for k, v in _ACE.items()}
TAIL_MAX_POR_FRASE = {k: v[1] for k, v in _ACE.items()}

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="fade",
    fundido=0.25,
    ambiente=0.0,
    ambiente_por={},
    yt=dict(sufijo="League of Legends Chovy Worlds", min_s=30, max_min=600, alto=1080, evitar_canales=[]),
)

TRANSICIONES = [("continua", 0.1)] * 60
LYRIA = dict(
    estilo="Dark documentary esports score: deep cinematic pulses, tense strings, glassy synth arpeggios, distant stadium "
           "reverb hits, instrumental only, no vocals, investigative and dramatic but unobtrusive under narration.",
    escenas={},
    tramos=[(["gancho", "gancho2", "friovy"], "Un juicio que empieza: tenso, expectante."),
            (["acusacion", "mundiales", "gracias"], "La acusación: ocho caídas, pulso grave que avanza."),
            (["camino", "final"], "La final: crece, épico, y se rompe."),
            (["knight", "criticas"], "El rival y los comentarios: ritmo, algo de ironía."),
            (["defensa", "solo", "nuevo"], "La defensa y la soledad: melancólico, frío."),
            (["veredicto", "cierre"], "Veredicto: reflexivo y luego firme.")])

ESCENAS = [
    # ── GANCHO: VOD final, G4 (Akali), el nexo de Gen.G cae y BLG campeón; post para que se oiga la narración original ──
    {"id": "gancho", "pre": 3.0, "post": 5.0, "frases": [
        "Sábado catorce de noviembre, Nueva York. Después de ocho Mundiales, Chovy por fin juega una final. Y la pierde.",
    ]},
    {"id": "gancho2", "pre": 0.3, "frases": [
        "Dos días después, Gen.G deja ir a su top y a su jungla, Kiin y Canyon. Y la semana pasada, los dos aparecieron con camiseta nueva: la de Hanwha Life.",
        "Así que hoy hacemos un juicio. ¿Chovy es el mejor mid del mundo que no ha ganado un Mundial… o es el problema?",
        "En este video: los ocho Mundiales y quién lo eliminó en cada uno, la final pausa por pausa, lo que dijo él, y el equipo con el que se quedó.",
    ]},
    # ── WHHOLF «Friovy» (21-nov): entra el acusado ──
    {"id": "friovy", "pre": 0.5, "frases": [
        "En el video de Doran, Whholf escribió que Friovy le pague a T1 para que aspire al campeonato. Whholf, aquí lo tienes: hoy el acusado es Friovy.",
    ]},
    # ── LA ACUSACIÓN: gana todo, menos lo que importa ──
    {"id": "acusacion", "pre": 0.5, "frases": [
        "La acusación es sencilla. Chovy lo ha ganado casi todo. Seis ligas de Corea. Dos MSI seguidos. La Copa del Mundo de los esports. Y una medalla de oro en los Juegos Asiáticos.",
        "Cinco veces lo eligieron el jugador más valioso de la temporada en Corea. Pero en el único torneo que de verdad cuenta, el Mundial, tiene cero.",
    ]},
    # ── LOS OCHO MUNDIALES (MG nuevo: línea de tiempo con cada verdugo) ──
    {"id": "mundiales", "pre": 0.5, "frases": [
        "Y no es mala suerte de un año. Son ocho Mundiales seguidos, con cuatro equipos distintos.",
        "2019, con Griffin: lo elimina Invictus Gaming en cuartos. 2020, con DRX: DAMWON, tres a cero. Y apunta ese nombre, porque el jungla de DAMWON era Canyon.",
        "2021, con Hanwha Life: T1, tres a cero. 2022, ya en Gen.G: DRX en semifinales, que acabó campeón. 2023: Bilibili, en cuartos.",
        "2024: otra vez T1, en semifinales. 2025: KT, también en semifinales. Ocho intentos, y siempre alguien en el camino.",
    ]},
    # ── GRACIAS (≥ 4, comentarios del video de Doran, 21-23 nov) ──
    {"id": "gracias", "pre": 0.5, "frases": [
        "Antes de seguir, gracias a los que siguen el canal en cada video. A Paco Moreno, que se llevó el comentario más votado del video de Doran: le hicieron casita, así de simple.",
        "A MarcheToys, que lo dijo igual de claro: le tocó a Doran porque era el más fácil para pegarle. A Noizylol, por defenderlo en las respuestas. Y a MarmoLimitSky, por el aporte de cómo jugaba Doran en Corea.",
        "Hoy cambiamos de acusado. Y a este no se le puede llamar el blanco fácil.",
    ]},
    # ── EL CAMINO 2026: por fin la final ──
    {"id": "camino", "pre": 0.5, "frases": [
        "Porque 2026 parecía distinto. Gen.G llega como primer sembrado de Corea, y en la fase suiza va invicto: tres victorias, una de ellas contra Hanwha Life.",
        "En cuartos, tres a cero a LYON. Y en semifinales, tres a cero a Invictus Gaming. El mismo equipo que lo eliminó en su primer Mundial. Esa serie trae su partida número cien en Mundiales.",
        "Antes de la final, Chovy lo dijo así: mirando atrás, no hubo un solo Mundial en el que jugara solo para disfrutar. Esta vez quería disfrutarlo, y ganar.",
    ]},
    # ── LA FINAL: 4 partidas (VOD fFlOTEiQ9x0) ──
    {"id": "final", "pre": 4.0, "post": 2.0, "frases": [
        "La final, contra Bilibili. Primera partida: Chovy juega Syndra, una pelea enorme decide el juego, y Gen.G gana. Uno a cero.",
        "Segunda partida: cincuenta y tres minutos, la más larga del torneo. Chovy con Orianna. Canyon le roba el dragón ancestral a Bilibili… y aun así, Gen.G pierde.",
        "Tercera: Chovy con Annie, y Bilibili gana veinte asesinatos a ocho. Dos a uno.",
        "Y la cuarta. Chovy con Akali. Minuto veintiséis: Bilibili gana la pelea del Barón, tres por uno, y ya no suelta la partida.",
        "Bilibili es campeón del mundo. Y para llegar ahí, eliminó a los cuatro equipos coreanos del torneo.",
    ]},
    # ── KNIGHT: el duelo de mid (MG nuevo: duelo de números) + aporte de trevolchang ──
    {"id": "knight", "pre": 0.5, "frases": [
        "El jugador más valioso de la final fue Knight, el mid de Bilibili. Su rival directo: Chovy.",
        "En las cuatro partidas, Knight hizo trece asesinatos, murió seis veces y dio cuarenta y una asistencias. Chovy: diecisiete asesinatos, diecisiete muertes y dieciocho asistencias.",
        "Y en un directo, Knight contó esto: después de un minuto de línea contra Chovy, les dijo a sus compañeros que ganarían fácil. Gracias a trevolchang, que nos lo recordó en los comentarios.",
        "Y en el lado de Bilibili estaba Viper. Su tirador. El que fue compañero de Chovy en Griffin.",
    ]},
    # ── CRÍTICAS CON CONTRABURLA (xxluffykunxx, techno_r3c, shaksword7214; 30-nov: Aguirre_29 fuera por R46, su hilo ya salió en tl_josedeodo) ──
    {"id": "criticas", "pre": 0.5, "frases": [
        "Pausa para los comentarios que no nos quieren tanto. Luffy Kun festejó que por fin botaran a Doran de T1. Luffy, con esa lógica, Gen.G tendría que haber botado a Chovy. Y mira: soltó a tres… y a él se lo quedó.",
        "Techno dice que los comentarios que leemos son de bots. Techno, si fueran bots, por lo menos estarían de acuerdo con nosotros. Y la mitad nos regaña.",
        "Y Shaksword escribió que sí fue culpa de Doran… y en la misma frase culpa al tirador, al jungla y al draft. Shaksword, eso ya no es un culpable. Es la plantilla completa.",
    ]},
    # ── LA DEFENSA: lo que dijo Chovy ──
    {"id": "defensa", "pre": 0.5, "frases": [
        "Ahora, la defensa. Después de la final, Chovy no culpó a nadie. Dijo que quedar subcampeón decepciona, pero que su confianza en que pueden hacerlo mejor no ha cambiado.",
        "Y dio una pista: en la selección de campeones, no pudieron ejecutar lo que habían decidido. Su propio entrenador lo confirmó: debieron elegir mejor en el lado de arriba del mapa.",
        "Ruler, su tirador, fue más lejos: dijo que lo sentía por sus compañeros, por no guiarlos en la dirección correcta.",
        "Y en su directo, días después, Chovy dijo que ganar es más cuestión de suerte. Pero añadió algo que casi nadie compartió: que el equipo juegue mal no puede ser excusa para que él juegue mal.",
    ]},
    # ── SOLO: Kiin y Canyon a HLE (videos oficiales HLE #1 y #2), Career #3 (MG nuevo: tarjetas que cambian de camiseta) ──
    {"id": "solo", "pre": 0.5, "frases": [
        "Y entonces, el golpe. El dieciséis de noviembre, Gen.G anuncia que los contratos de Kiin y Canyon terminaron. Tres años juntos: un MSI tras otro, una racha de veintisiete victorias seguidas, y la final.",
        "El veinticuatro, Hanwha Life presenta a Canyon. El veintiséis, a Kiin. Y el veintiocho, al soporte Career, campeón de la Copa del Mundo de los esports con Dplus KIA.",
        "Canyon. El mismo jungla que eliminó a Chovy en 2020. Ahora vuelve a estar del otro lado.",
        "Y en Hanwha Life se encuentran a Zeka y a Gumayusi, dos veces campeón del mundo con T1. Ese equipo ya no persigue a Gen.G: se llevó a dos de sus titulares.",
    ]},
    # ── EL NUEVO GEN.G 2027 (MG nuevo: antes/después de la plantilla) ──
    {"id": "nuevo", "pre": 0.5, "frases": [
        "¿Y Gen.G? Ese mismo veinticuatro de noviembre, presentó a sus reemplazos. En el top, Siwoo, de Dplus KIA. En la jungla, Sharvel, de DN SOOPers. Y en el soporte, Cloud, de la academia de T1, que debutará en la liga.",
        "De la plantilla que llegó a la final, solo quedan dos: Ruler y Chovy. Y Chovy subió un video a su canal con un título de dos palabras: 2027 Gen.G.",
        "Se queda. Y su contrato termina justo en 2027. Su último año, con tres compañeros nuevos.",
    ]},
    # ── VEREDICTO ──
    {"id": "veredicto", "pre": 0.5, "frases": [
        "Entonces, el veredicto. A favor de Chovy: llegó a su primera final, ganó la primera partida, y venció al equipo que lo había eliminado en 2019.",
        "En contra: en la final murió diecisiete veces, y el mid rival se llevó el premio al más valioso.",
        "Nuestra conclusión: Chovy no está maldito. Este año, con uno a cero, estuvo a dos victorias del título. Pero la defensa termina aquí: en 2027 ya no tiene a Kiin ni a Canyon para repartir la culpa.",
        "Si gana el Mundial con este equipo nuevo, nadie volverá a decirle Friovy. Si no, la acusación se queda para siempre.",
    ]},
    # ── CIERRE ──
    {"id": "cierre", "pre": 0.5, "post": 2.0, "frases": [
        "Y ahora te toca a ti, que eres el jurado: ¿Chovy es culpable, o está maldito? Déjalo en los comentarios, que todos se leen.",
        "Y si te gustó este juicio, suscríbete, para que no te pierdas el siguiente.",
    ]},
]
