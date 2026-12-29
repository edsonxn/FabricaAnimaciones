# Voz: problemas ya vividos y cómo evitarlos

_Extraído de CLAUDE.md (1-oct-2026). Se lee solo cuando el video lo necesita._

## Origen de `Sarcastica.mp3` (encontrado el 30-oct-2026)
Es **Johnny - Mocking, Sarcastic and Rich**, ElevenLabs `HMCmDsbKeaSZp5LMOYKR`, en las cuentas 1 y 2 (la 3 no la tiene). Similitud de timbre
0,958 entre 2 415 voces; la siguiente, 0,86. Prueba con corchetes: `videos/tes_secretos_40/prueba_voz_eleven/` (Eleven y Chatterbox con las
mismas frases). Así se identifica cualquier otra voz: `resemblyzer` contra las muestras gratis de `/v1/voices`, `/v1/history` y `/v1/shared-voices`.

## REGLA: voz de ElevenLabs = CORCHETES de actuación (el usuario, 7-oct-2026; vale para TODOS los canales)
Siempre que un video use ElevenLabs, el guion lleva **etiquetas entre corchetes** que le dan ánimo y sentimiento a la voz según lo que
se narra. Ejemplo que mandó el usuario: `[thoughtful] Anselmo llevaba quince años abriendo la puerta… [short pause] Nadie sabía su
apellido. [sighs] Para los vecinos…`. Primer video hecho así: `videos/videollamada_falsa/` (LogIA).
- **Cómo:** en `guion.py`, `VOZ = dict(motor="elevenlabs", voice_id=…, modelo="eleven_v4_turbo", idioma="es", referencia=…, tomas=1, stability=0.5)`
  y las etiquetas dentro de las frases: `"[sighs] Esa regla murió una tarde de enero. [short pause] En Hong Kong."`.
- **Escritura NORMAL (12-oct-2026):** con ElevenLabs no se aplican reglas fonéticas (son de Chatterbox): números en cifras («11 de julio»), nombres bien escritos («Alice»). «Once de la noche» se leyó en inglés («uans»); «11» sale bien.
- **SIN SUSURROS NI EMOCIÓN FUERTE DE EXCITADO, EN TODOS LOS CANALES (el usuario, 2-nov-2026: «no hagamos susurros en la voz ni
  emociones fuertes de excitado… para los demás canales también»; «no me gustan mucho los susurros»).** Nunca `[whispers]`,
  `[excited]`, `[shouts]`, `[yells]`, `[screams]`, `[ecstatic]`, `[thrilled]`, ni escribir la frase para que se diga gritando o en
  susurro (tampoco en las voces de personajes de `VOZ_POR_FRASE`). `tts_eleven.SIEMPRE_FUERA` las quita solas aunque se cuelen.
  El tono lo dan la escritura, las pausas y los corchetes sobrios.
- **Etiquetas en inglés**, al inicio de la frase (tono) o en medio (pausa/gesto). Sí: `[thoughtful]`, `[serious]`, `[curious]`,
  `[nervous]`, `[sighs]`, `[short pause]`, `[long pause]`, `[sad]`, `[sarcastic]`, `[deadpan]`, `[amused]`, `[laughs softly]`,
  `[chuckles]`, `[exhales]`. Una o dos por frase y no en todas: que acompañen al guion (suspiro antes de la mala noticia, pausa
  antes del dato o del remate), no que lo adornen.
- **El núcleo las separa solo:** `config.py` guarda la frase con corchetes en `config.FRASES_TTS[clave]` y deja `ESCENAS` limpia, así
  Whisper (CER), `timeline.json`, el `.srt`, las anclas por palabra y el panel nunca ven las etiquetas. Cambiar una etiqueta regenera
  esa frase (`voz/textos.json` guarda el texto con corchetes). Con etiquetas, `tts_select` tolera silencios internos de hasta 2,5 s.
- **Modelos y costo real** (medido el 7-oct-2026 con la misma frase de 118 caracteres; `videos/videollamada_falsa/_modelos.py` lista
  los de la cuenta y `_prueba_voz.py <modelo>` compara): `eleven_v4` 13 créditos (≈ 0,11/carácter) · `eleven_v4_turbo` 6 ·
  `eleven_v3_conversational` 24 · `eleven_v3` 47 (≈ 0,40, igual que multilingual v2). **POR DEFECTO `eleven_v4_turbo` desde el
  26-oct-2026 (el usuario, al oír a Hope: «suena perfecto… el default debe ser turbo»)**: entiende los corchetes igual (Whisper no
  oyó ninguna etiqueta leída) y cobra **0,20 créditos/carácter frente a 0,40 de `eleven_v4`** (medido con `character-cost`;
  muestras en `videos/oot_remake_cambios/muestras/`). `tts_eleven.modelo()` pasa a turbo todo guion NUEVO que diga `eleven_v4`
  (copiado de un video viejo); un video con tomas ya hechas en v4 sigue en v4 (no cambia la voz a media obra); `VOZ["modelo_fijo"]
  = True` lo fuerza. `voz/eleven_log.json` anota `modelo` en cada toma. Guion de 15 min ≈ 13 800 caracteres ≈ 2 800 créditos.
  Antes (hasta el 26-oct) el defecto era `eleven_v4`: un video de
  6:30 (53 frases) costó ~600 créditos. **OJO: desde el 13-oct-2026 `eleven_v4` cobra ≈ 0,40 créditos/carácter** (medido en
  `sonic_exe`, `duo_promo` y `wow_tres_noches` con `voz/eleven_log.json`): un guion de 8:50 (7 100 caracteres) costó ~2 850. `eleven_multilingual_v2` y los flash/turbo v2 NO entienden corchetes (no los uses con etiquetas).
- Las voces de la biblioteca pública de ElevenLabs se usan por API con su `voice_id` sin añadirlas a la cuenta (Lily en `wow_tres_noches`).
- **Cuentas de respaldo (el usuario, 20-oct-2026):** además de `canales/tokens/elevenlabs_api_key.txt` (cuenta 1), cada clave extra va
  sola en `canales/tokens/elevenlabs_api_key_2.txt`, `_3.txt`… (no versionadas). `tts_eleven.post()` (voz y SFX de `secuencia_fx`)
  empieza por la primera cuenta con saldo y, si la API responde 401/402 (cuota agotada, clave rechazada), sigue con la siguiente sin
  parar; `voz/eleven_log.json` anota `cuenta` en cada toma. Saldo de todas: `python nucleo/tts_eleven.py`. La misma `voice_id` y el
  mismo modelo suenan igual desde cualquier cuenta, así que un video puede mezclar frases de dos cuentas. Los `fx_audio.py` viejos de
  cada video siguen leyendo solo la cuenta 1.
- Los modelos v3/v4 solo aceptan `stability` 0.0 (creativa) / 0.5 (natural) / 1.0 (robusta) y no reciben `previous_text/next_text`
  (`nucleo/tts_eleven.py` ya lo resuelve). Frases muy cortas («Caso abierto.») salen más inestables: revisar su transcripción.
- Una voz inglesa leyendo español (p. ej. «David») puede sesear raro una palabra (Whisper oyó «Quinze»): otra semilla
  (`tts_gen.py --seeds 3 --solo <clave>`; con `tomas=1` solo se usa la PRIMERA semilla de la lista, una por llamada).
- La voz ElevenLabs va ~2,5 palabras/s con estas etiquetas: para 6 min ≈ 800 palabras.
- **Varias voces = varios personajes (opción, el usuario, 7-oct-2026; pensada para LogIA/noir, vale en cualquier canal):** el narrador
  es `VOZ["voice_id"]`; para que otra voz interprete a un personaje (el estafador, un testigo, la víctima) se añade en `guion.py`
  `VOZ_POR_FRASE = {"llamada_4": "<voice_id>", …}` (clave `escena_índice`). Voces de la cuenta: `python videos/mods_ia_fusion/_voces.py`.
  Úsalo para frases dichas EN PERSONAJE (citas, diálogos cortos), con sus propios corchetes (`[whispers]`, `[nervous]`…); la similitud
  de voz de `tts_select` se mide contra la referencia del narrador, así que en esas frases saldrá baja (no bloquea: solo ordena tomas).
- **SFX de ElevenLabs para el drama (el usuario, 7-oct-2026):** además de los efectos sintetizados, golpes, subidas, truenos y texturas
  generados con ElevenLabs y anclados a las palabras (`fx_audio.py` del video → `audio/fx.wav`, que `mezcla` suma; ver CLAUDE.md
  «ARRANQUE RÁPIDO»).

## REGLA: Warcraft y Tamriel = JOHNNY de ElevenLabs (el usuario, 2-nov-2026)
**Narrador de los videos NUEVOS de Crónicas de Warcraft y Crónicas de Tamriel: Johnny** (`HMCmDsbKeaSZp5LMOYKR`, «Mocking,
Sarcastic and Rich», España), `eleven_v4_turbo`. Es la voz de la que salió `Sarcastica.mp3` (la de Tamriel en Chatterbox): el
usuario prefiere el original de ElevenLabs para los dos canales. Elegida entre 8 candidatas de la cuenta 1
(`canales/voces_prueba/warcraft_cuenta1/`) porque la cuenta 1 (la de más saldo) no puede clonar.
- **Sin `[whispers]` ni `[excited]`** («quitemos whisper o muy emocionado»; desde el 2-nov-2026 es regla de TODOS los canales,
  ver § Corchetes: `tts_eleven.SIEMPRE_FUERA` los quita aunque se cuelen). Sí: `[amused]`, `[sarcastic]`, `[laughs softly]`, `[deadpan]`, `[sighs]`, `[mischievously]`, `[short pause]`.
- Ya está en `videos/_plantilla_yt/guion.py` (`nuevo <v> --yt`); Tamriel deja la VOZ de la plantilla (antes la cambiaba a
  Chatterbox). Runa Caída sigue con Chatterbox `Faraon`.
- Escritura normal: el inglés sale nativo («World of Warcraft», «Blizzard», «Illidan»); `FONETICA` solo para lo que se oiga mal
  al revisar (en Tamriel, oír los nombres daédricos antes de copiar la tabla vieja de Chatterbox).
- Johnny es de la biblioteca compartida: se usa por id desde cualquier cuenta sin añadirlo (probado 2-nov).
- Videos ya hechos (Applio o Chatterbox) se quedan como están: no cambiar la voz a media obra.
- **La voz VIEJA de Warcraft es Applio DE VERDAD** (el usuario: «la voz vieja tiene que ser de applio»): en un video de
  ElevenLabs, `VOZ_POR_FRASE = {"cambio_voz_1": "applio", ...}` → `tts_gen.py` genera esas frases con `tts_applio` usando
  `VOZ_APPLIO` y `FONETICA_APPLIO` de guion.py (ya en la plantilla), sin corchetes; las demás, ElevenLabs. Reglas de Applio en
  esas frases: < ~200 caracteres, nunca de 1-3 palabras, nombres ingleses en `FONETICA_APPLIO`. La mezcla del video usa la
  cadena de ElevenLabs para todo: oír que la voz vieja no quede más fuerte o más opaca que Johnny.
- **Remy Eleven** = clon instantáneo de la voz Applio en ElevenLabs (cuenta 3 `sm2N86ydG2QhV8LIVa9b`, cuenta 4 `85fXV7fDzTkc42RZ8wJT`
  desde el 2-dic, cuenta 2
  `Syrb04Gbt8V9UQZNUAmw`; la 1 es «payg», `paid_plan_required`), con corchetes; `VOZ["por_cuenta"]` en `tts_eleven` (sus frases
  llevan su propio puntero de cuenta: Johnny sigue en la 1). En la plantilla: `VOZ_POR_FRASE = {...: VOZ_REMY_ELEVEN}`.
- **Primer video de Warcraft con Johnny = video del cambio de voz, con TRES voces** (el usuario, 2-nov-2026):
  1. ABRE con la mini discusión de las tres (Johnny, la de siempre con Applio y Remy Eleven): explican el cambio y piden
     comentar cuál de las tres prefieren. **APROBADO tal cual por el usuario el 2-nov («Así queda»).** Borrador (~65 s, 10 frases): `canales/voces_prueba/warcraft_cambio_voz/`
     (`guion.py` con `VOZ_POR_FRASE`; tomas en `voz/cands/`, se copian al `voz/cands/` del video si el texto no cambia;
     `borrador_cambio_voz.mp3`). La versión de dos voces aprobada antes quedó en `_aprobado_2voces/`.
  2. Durante el video la narración **cambia AL MENOS 2 VECES entre Remy Eleven y Johnny** (p. ej. Johnny → un tramo de
     puestos con Remy Eleven → Johnny → otro tramo con Remy Eleven → Johnny en el cierre), por secciones enteras, no a media
     frase: `VOZ_POR_FRASE` con todas las frases de esas escenas. En pantalla, una ficha pequeña de quién narra en cada
     cambio (lo que dice la voz se ve; la discusión anunció «por turnos»).
  3. Saldo: Remy Eleven solo cobra de la cuenta 3 (~1 270 créditos el 2-nov, la 2 casi vacía) ≈ 6 000 caracteres de turbo
     en total; repartir sus tramos dentro de eso o recargar la 3 antes de `voz`.
  4. A los 7 días, contar en los comentarios cuál de las tres prefiere la gente y decírselo al usuario.

## TAMRIEL: EL GANADOR NARRA (el usuario, 12-nov-2026, `videos/tes_builds_rotas/` v3)
Ganó el Profeta (9 votos; Johnny, MariCarmen y Hope 2 cada uno) → `VOZ` = Profeta (plano, `sin_etiquetas` de Runa Caída) y narra
**8 de cada 10 datos**; la «banca» se queda ~18 % de las frases vía `_POR_FRASE`, **peleándose entre ellos** dentro de la propia frase del
dato («este dato es mío», «tú ya tuviste tu mito»), y **el Profeta se burla desde arriba** («peleen más bajo», «se dice por favor»,
«no va a pasar»). El resultado de la votación se dice tras 1-2 datos, con `mg_tes.votacion`; placa automática en cada relevo
(bloque v3 al final de su efectos.py). Lo de abajo (7 voces compitiendo) queda para especiales.

## DICCIONARIO DE PRONUNCIACIÓN: CON ELEVENLABS GANA EL TEXTO TAL CUAL (el usuario, 12-nov-2026)
Pidió que «Tamriel» y los demás nombres los pronuncien bien todas las voces. Prueba A/B con el Profeta, Johnny, MariCarmen y Hope
leyendo el mismo texto (Skyrim, Alduin, Paarthurnax, Sheogorath, Miraak, Volkihar, Vivec, Daggerfall…) **tal cual** y con fonética
española: **eligió la versión TAL CUAL**. Regla: con voces de ElevenLabs, nombres con su grafía real y SIN `FONETICA`; solo se añade
una entrada a un nombre concreto que se oiga mal al revisar (y se comprueba oyéndolo). Las tablas viejas de los videos de Tamriel
(hechas para Chatterbox: «Escairim», «Támriel»…) NO se copian a los videos con ElevenLabs. «Tamriel» se escribe tal cual (UESP:
«tamri-EL»; el español sin tilde lo lee igual). Audio de la prueba: `videos/tes_builds_rotas/salida/pronunciacion_prueba.mp3`.
Queda el mecanismo para voces que SÍ lo necesitan (Applio, Chatterbox): `nucleo/datos/fonetica/tes.json` (338 nombres unificados,
sin los 14 choques que había entre videos) + `FONETICA_CANAL = "tes"` en guion.py; la `FONETICA` del video manda encima. **No se
declara en videos narrados con ElevenLabs.**

## CRÓNICAS DEL GAMING: CARLOS AGUILAR (el usuario, 12-nov-2026)
Pidió una voz «grave y profunda como la del Profeta» para Gaming. 8 candidatas graves latinas/españolas de la biblioteca (sin las de
otros canales), misma frase, con Hope y el Profeta como referencia: `videos/_muestras_voz_gaming/` (`_generar.py` + `_armar.py` = mp4
con cartela por opción, 53 créditos c/u en turbo). Eligió **Carlos Aguilar** `8MeTTgXVwMEhRVfblXOj`. El 1.er video pregunta al público
con un pedacito de Hope (`canales/formula/cronicas_gaming.md` § 12-nov).

## VARIAS VOCES QUE COMPITEN + el público vota (el usuario, 3-nov-2026, `videos/tes_sentinel_teaser/`)
«La voz no termina de convencerme: varias voces, una narrando 2 datos cada una y compitiendo entre ellas, y que el público vote».
- **Elegir:** muestras de 8 voces con la MISMA frase del guion (`audio/muestras_voces/_generar.py`, cuenta con más saldo, ≈ 67 créditos
  c/u en turbo; biblioteca compartida por `GET /v1/shared-voices?language=es&gender=…`), SendUserFile y que el usuario elija. Sin las
  voces de otros canales (Damián, Alberto, Alejandro Durán, El Faraón, Dan). Elegidas: Johnny, Edoardo, Hope, José, Mario, MariCarmen y
  «el Profeta» (God - Deep, Powerful, `HNSF1CTQmub252yhXROX`, la favorita: más líneas).
- **guion.py:** `VOCES` (nombre en pantalla → id), `_POR_ESCENA` + `_POR_FRASE` → `NARRA` («escena_i» → nombre) y `VOZ_POR_FRASE`.
  Escena `voces` al principio (cada una se presenta con un pique), un pique en el primer renglón de cada relevo, y en el cierre la llamada
  a votar con cada voz pidiendo su voto. La voz clonada del usuario va con `VOZ["por_cuenta"]` y se llama «el Humano tras el Telón»
  (memoria `voz-clonada-el-jefe`), con 5-7 líneas en varias apariciones y las demás voces burlándose de él con cariño.
- **Retención: la presentación de las voces NO va de entrada (el usuario, 6-nov-2026, viendo `wow_errores_forever`: «deja que el
  narrador original presente uno o dos datos antes de presentar a las demás voces… si dura mucho la presentación, la gente se va»).**
  Orden: gancho → la voz de siempre del canal narra 1-2 datos o puestos completos → escena `voces` CORTA (una frase por voz, unos 30 s
  en total) → relevos. Nunca abrir con la presentación, ni alargarla con datos repetidos.
- **Pantalla:** `mg_tes.narrador(nombre, lema, n, de)` = placa «NARRA · VOZ n DE 7» abajo a la derecha en cada presentación y relevo;
  `mg_tes.votacion(titulo, nombres, remate)` = papeleta donde cada voz marca su casilla cuando pide el voto.
- **Cambiar la voz de un video ya montado sin perder los clips:** antes de `voz`, apartar las tomas de las frases que cambian de voz
  (`voz/_cands_v1/`) y copiar `beats/busquedas/fuentes` a `*_v1.json`; tras `beats`, `python _remapear.py [--de v2]` da a cada beat
  nuevo el clip del viejo con más palabras en común (hardlinks en `medios/_v1/`), re-indexa `ambiente_por` y deja la lista de
  huérfanos para `bajar … --rehacer`. `vid(n)` de efectos.py apunta a `medios/_v1/`. Whisper oye «Eduardo» por Edoardo: `CER_MAX_POR_FRASE`.

## REGLA: mezcla de Applio = cadena «suave» (el usuario, 13-oct-2026)
El Montaje del panel reproduce la voz cruda (~-20 LUFS) y el MASTER la pasaba por la cadena de Chatterbox/ElevenLabs
(-2 dB 280 Hz, +2 dB 3,5 kHz, compresor 3:1 +3 dB, reverb 5 %, todo a -14 LUFS): «se escucha diferente, más fuerte». En el A/B
de `wow_pistas_futuro` el usuario eligió la **B**: con `VOZ motor="applio"` la mezcla usa HP 70 Hz + compresión 1,6:1, sin EQ de
timbre ni reverb (`config.CADENA_VOZ="suave"`, automático). `guion.CADENA_VOZ="completa"` fuerza la vieja (solo `wow_pistas_futuro`
se quedó con la A). El loudness final sigue a -14 LUFS.

## REGLA: voz Applio (Crónicas de Warcraft) = FONÉTICA para el inglés (el usuario, 13-oct-2026)
- **`idioma_voz` NO basta (el usuario, 12-nov-2026: «Ochenta suscriptores, Yorsh.» y «Quita la interfaz, si quieres» sonaron en inglés y pasaron):** nombres de quien comenta al inicio o al final de la oración (Yorsh, Fetixe, Arnold…) y las oraciones de 2-4 palabras seguidas arrastran a Applio al inglés. Tras `seleccionar`, Whisper con idioma AUTOMÁTICO por ventanas de 3 s (paso 1,5 s) sobre TODAS las tomas: `videos/wow_forever_experiencia/_check_nombres.py`; toda ventana con p(es) < 0,8 se oye y se reescribe (nombre en medio de la oración: «Un compañero, Yorsh, nos sigue…»).
- **Nunca una oración de 1-2 palabras suelta (el usuario, 12-nov-2026, `wow_forever_experiencia`: «la palabra gratis la dice mal, en inglés»):** Applio (Edge multilingüe) lee en inglés las oraciones cortas sueltas aunque sean españolas («Gratis.», «Literalmente.», «Vívelo.», «Muere bien.», «Saluda.»), y `idioma_voz` no siempre lo caza. Se unen con coma o «y» a la oración vecina («siéntate y saluda», «gratis, gratis de verdad, y no cuesta…»). Antes de `voz`, busca en el guion toda oración de ≤ 2 palabras que no sea «Número N.» y reescríbela.
- **2-dic-2026: Microsoft RETIRÓ `fr-FR-RemyMultilingualNeural` de Edge** (ya no sale en `edge_tts.list_voices()`; si se pide,
  lee el español con fonética FRANCESA y `seleccionar` rechaza las 161 frases con p(es) ≈ 0). Las multilingües que no son en-US
  (de-DE Florian, it-IT Giuseppe) también leen ya en su idioma. Probadas con RVC RemyOriginal (similitud ECAPA con la Remy
  publicada): **`es-MX-JorgeNeural` 0,87 (elegida, `wow_bandas_9dic`)** · es-ES Álvaro 0,866 · en-US Andrew multilingüe 0,865 ·
  en-US Brian 0,77. Muestra: `videos/wow_bandas_9dic/previews/voz_base_muestras.mp4`. Lo de abajo sobre «multilingüe» vale
  para la base vieja; con Jorge (monolingüe español) las palabras inglesas se leen a la española: la FONETICA sigue igual.
  **DECISIÓN DEL USUARIO (2-dic-2026): Crónicas de Warcraft = REMY ELEVEN** (clon de la voz Applio en ElevenLabs, cuenta 3
  `sm2N86ydG2QhV8LIVa9b`, cuenta 2 `Syrb04Gbt8V9UQZNUAmw`), tono ORIGINAL (probó -2 semitonos y no), «al menos es más real y tiene
  pronunciación perfecta». Oyó Jorge+Remy / Remy Eleven / Johnny (`previews/voz_eleven_muestras.mp4`). Actualizar edge-tts NO
  la regresa (7.4.2 probada: el servidor contesta «Remy» con la voz de Henri). Guion: `VOZ = dict(motor="elevenlabs",
  voice_id=VOZ_REMY_ELEVEN, por_cuenta={2: …, 3: …}, modelo="eleven_v4_turbo", …)`, `FONETICA = {}`, corchetes sobrios, sin
  `VOZ_POR_FRASE`; ejemplo `videos/wow_bandas_9dic/guion.py`. Costo ≈ 0,2 créditos/carácter (25 min ≈ 4 100): el clon solo vive
  en las cuentas 2 (pago fallido), 3 y **4 (`85fXV7fDzTkc42RZ8wJT`, clonado el 2-dic con la MISMA muestra del de la 3, por orden del usuario;
  `canales/voces_prueba/warcraft_eleven/_clonar_cuenta4.py`; similitud ECAPA 0,731 frente a 0,721 del de la 3)**: `por_cuenta` lleva las tres. `VOZ["semitonos"]` existe en
  `tts_eleven` (crudo en `cands/_crudo/`, rubberband) por si algún día se pide otro tono.
Applio = Edge TTS `fr-FR-RemyMultilingualNeural` (hasta el 2-dic-2026) + RVC. La voz base es **multilingüe**: una palabra en inglés la hace cambiar de
idioma («Overgear» leído como se escribe) y una frase suelta muy corta sale con acento de otro idioma («Oficialmente.» →
portugués, «Guarda ese dato.» → italiano). Al revés que ElevenLabs, aquí SÍ hay fonética:
- `FONETICA = {"Overgear": "Óverguir", "Forever": "Foréver", ...}` en guion.py: `config.py` la aplica solo al texto del TTS
  (`FRASES_TTS`); el guion conserva la grafía real (.srt, Montaje, apoyos, YouTube) y `seleccionar` acepta la CER más baja de
  las dos grafías. Cambiar la tabla regenera solo las frases afectadas. Lista y ejemplos: `docs/estilo_secuencia_yt.md` § «Voz Applio».
- **CHATTERBOX NO LEÍA LA FONETICA hasta el 20-oct-2026** (`jalpa`): `tts_gen.py` generaba con la grafía real y solo Applio/ElevenLabs
  usaban `FRASES_TTS`; al cambiar la tabla se borraban las tomas pero salían IDÉNTICAS (misma semilla, mismo texto). Arreglado: Chatterbox
  lee `FRASES_TTS` sin etiquetas `[..]`. Tamriel y Runa Caída (Chatterbox + FONETICA) nunca la tuvieron: el «Skirim» del punto 10 puede
  venir de ahí; en su próximo video, revisar si la fonética ya resuelve esos nombres.
- Nada de frases de 1-3 palabras sueltas; `seleccionar` (con Applio) mide el idioma de cada toma con Whisper sin idioma
  forzado y rechaza p(es) < 0,90 con el aviso «suena a OTRO IDIOMA» (si al oírla está bien: `IDIOMA_LIBRE = ["clave"]`).
- Edge TTS es determinista: regenerar no cambia nada; se reescribe la frase.
- **REGLA: LA VOZ NUNCA HABLA EN OTRO IDIOMA (el usuario, 10-nov-2026, todos los canales y voces).** En `wow_secretos_primeros_niveles`
  (ya programado) Remy leyó en inglés una oración del gancho («Un brazo de Terminator…») y «Número cinco. Kyle ha desaparecido.»:
  estaban en `IDIOMA_LIBRE` y `seleccionar` mide la toma entera, así que una oración mala dentro de una toma larga pasa.
  Comprobación obligatoria después de `seleccionar` y antes de `video`: **`python nucleo/idioma_voz.py <v>`** (idioma ORACIÓN POR
  ORACIÓN, p(es) ≥ 0,80, sale con código 3 y escribe `voz/idioma.json`; `fab.py <v> chequeo` lo corre solo si falta o es viejo).
  Arreglo: FONETICA en español para TODO nombre extranjero, también de cine/pop («Terminator» → «Terminátor»); si no basta,
  reescribir la oración (más larga, el nombre en medio) y regenerar solo esa frase (`--solo clave`). `IDIOMA_LIBRE` ya no se usa
  sin oír la toma, y nunca en una frase con nombre extranjero.

## Voz: problemas ya vividos y cómo evitarlos (voynich, 29-sep: la voz tardó ~1 h en vez de ~10 min)
Antes de generar voz, revisa esta lista. Cada punto costó una ronda completa (~4 tomas x cada frase afectada).
1. **Escribe el guion FINAL antes de `voz`.** Ampliar y luego recortar obligó a generar 116 tomas y a rehacer 20 más. Fija la duración objetivo
   ANTES: ~2,4 palabras/s de voz; el video dura ~voz + 0,4 s por pausa + relleno hasta el compás (a 96 BPM ≈ +1,5 s por escena).
   Para N minutos de video: ~(N x 60 - 25) s de voz (2 min ≈ 105 s de voz ≈ 250 palabras). OJO: eso vale para la voz Enigma; **Dan lee a ~3,3-3,4 palabras/s** (`tesoro_moctezuma`: 918 palabras = 297 s de voz, video de 5:50): para 6 min con Dan ≈ 900 palabras. (`oxigeno_5s`, 14-oct, GAP 0,35: 941 palabras = 303 s de voz → 5:52 de video; calcula ≈ N×60×2,7 palabras para N min con Dan y pausas cortas.) `python fab.py <v> tiempo` muestra la duración natural.
2. **Cambiar el texto de una frase borra sus tomas** (por clave `escena_i`); insertar o quitar frases DESPLAZA los índices y regenera todas las siguientes.
   Añade/quita frases al FINAL de la escena o acepta el coste.
3. **Whisper es el juez, no el oído:** el control exige CER 0. Lo que falla aunque el TTS lo diga bien:
   - números romanos ("siglo XX", "Rodolfo II") -> arreglado en `qa.normaliza`; cifras (1639, 600) ya se normalizan.
   - nombres raros: "Beinecke" (Whisper oye "Weinecke"), "Athanasius" (oye "Atanasius"), "Baresch" (a veces "Bares"). Solución: quitarlos de la narración
     ("biblioteca de libros raros de la Universidad de Yale", "Atanasio Kircher") y dejar el nombre exacto solo en pantalla.
   - siglas ("ADN" -> "Adán"), tildes de nombres ("Púrpura" sí pasa).
   - Umbrales por frase en guion.py (Chatterbox): `CER_MAX_POR_FRASE` (nombres que Whisper escribe distinto), `TAIL_MAX_POR_FRASE`
     (frases que hablan hasta el final) y `GAP_MAX_POR_FRASE` (pausa larga a propósito tras un punto; 18-oct-2026). Úsalos solo
     tras leer en `voz/eval.json` que la transcripción está completa y termina bien.
   - **Whisper corrige solo los nombres (28-dic-2026, `wow_oro_1_30`):** la voz dijo «Nadie Li la Misión», Whisper escribió «Lee» y dio CER 0; lo cazó Edson con el video ya programado.
     Los nombres de canales propios se comprueban por formantes (F1 de «Lee» ≈ 380-410 Hz; «Li» ≈ 220-280): ejemplo en `videos/wow_oro_1_30/avance/arregla_nombre.py`.
4. **Si una frase falla 4 tomas seguidas, no insistas con más semillas: reescríbela** (o quita el nombre propio). `todo` ya reintenta 2 rondas de 4 semillas.
5. **GPU compartida = voz 40x más lenta.** Chatterbox va a ~30 it/s; con la GPU llena (VRAM > 7,5 GB de 8) baja a ~1 it/s y una toma tarda 15 min. Los culpables vistos:
   el locutor del panel y `fab.py avisar` (hasta el 26-oct eran Chatterbox, ~3 GB; **desde el 27-oct-2026 los avisos van por ElevenLabs y no tocan la GPU**) y otros programas del usuario.
   Antes de `voz`/`seleccionar` mira `nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv`: si hay > 4 GB usados sin que corra nada tuyo, espera a que baje
   (no mates el panel: ver memoria "panel-nunca-detener"). Regla: NO lances `voz` y `seleccionar` (Whisper) a la vez, ni depth/rembg mientras genera voz.
6. Los avisos por voz del panel se disparan al terminar cada etapa: lanzar muchas etapas seguidas mantiene el locutor cargado y frena la voz. Encadena las etapas en un script.
7. Comandos largos por consola (heredocs > ~8 KB, o con ``/comillas triples) se rompen: escribe los parches con Write y ejecútalos (`` se convierte en backspace: usa `chr(92)+"b"`).
8. Flujo eficiente: guion final -> `voz` -> `seleccionar` (una sola vez) -> mientras tanto trabaja SOLO en imágenes (CPU) -> `tiempo` -> resto. Usa `videos/voynich/_ronda2.py` como plantilla
   de "voz + seleccionar con reintentos" en segundo plano.
9. **CER 0 no garantiza que suene bien (historia_espana, 4-oct-2026):** Chatterbox a veces suelta un sonido ininteligible (0,1-0,4 s) ANTES de la primera
   palabra, separado de ella por un silencio; Whisper (GPU, beam 5) lo ignora y la toma sale con CER 0, pero el oído lo nota («oas, Fenicios…»). Whisper en CPU
   (`WhisperModel("large-v3", device="cpu", compute_type="int8")`, `word_timestamps=True`) sí lo transcribe: úsalo para diagnosticar. Desde esa fecha
   `qa.silenciar_arranque` (llamado por `tts_select`) silencia ese bloque si el primero es ≤ 0,35 s, el hueco ≥ 0,20 s y queda ≥ 1 s de voz; conserva la duración,
   así que los tiempos no cambian. Si el usuario dice que «al principio dice otra cosa», mira la envolvente (RMS cada 0,1 s) de `voz/final/<clave>.wav`: bloque corto, silencio, palabra.
10. **Un nombre inglés con diptongo se COMPRIME en la frase aunque la FONETICA esté bien (tes_exploits_rotos, 17-oct-2026):** con Chatterbox
   `Sarcastica`, «Eskáirim» suena bien en una prueba aislada pero dentro de la frase sale «Skirim» en casi todas las tomas; Whisper escribe
   «Skyrim» de todas formas (CER 0) y nadie lo cazó hasta que el usuario lo oyó. Arreglo: grafía con la vocal alargada («Eskaai rim») y elegir
   la toma donde la palabra DURA más (word_timestamps de faster-whisper: buena ≥ 0,55 s, comprimida ≈ 0,32-0,45 s; Whisper aislado en la
   comprimida oye «Ski»/«Skidding»). Detector y generador en el scratch de esa sesión; método: generar 3 semillas con la grafía nueva, medir la
   palabra, mover las otras tomas a `voz/_descartes/` (y quitarlas de `eval.json`), `seleccionar`, `tiempo`, **`reajustar`** (nunca `beats`).
   Afecta a TODO video de Tamriel/Skyrim con esta voz. **Desde el 23-oct-2026 la grafía es `"Skyrim": "Escairim"`** (el usuario: «Eskaai
   rim» sonaba mal en `tes_cosas_inutiles`); el método de medir cuánto dura la palabra y quedarse con la toma más larga sigue valiendo.

## Guion rehecho = apartar la voz vieja (wow_oro_60, 9-dic-2026; RGC §R61-15)
Si el guion se reescribe (no un par de frases), antes de `voz` se mueven `voz/cands`, `voz/final`, `voz/eval.json`, `voz/palabras.json`,
`voz/idioma.json` y `voz/regenerar.json` a `voz/_v1/`. Sin `voz/textos.json`, `tts_gen.py` no puede saber qué tomas son del texto
viejo y las reusaría; desde el 9-dic se detiene con un mensaje (seguir a propósito: `FAB_VOZ_SIN_TEXTOS=1`).

## Voz sin GPU y selección en CPU (banjo_tooie, 19-oct-2026)
- `fab.py <v> voz` con `motor="elevenlabs"` ya NO hace cola de GPU (es una API). `seleccionar` con `$env:FAB_WHISPER_CPU = "1"` evalúa con
  Whisper en CPU (int8) y tampoco hace cola: sirve cuando otra sesión ocupa la GPU con Chatterbox (~30 s por frase en vez de ~3).
- `tts_select` reutiliza las frases cuya toma elegida ya estaba limpia y alineada (`palabras.json` + `voz/final`): rehacer 3 frases ya no
  realinea las 86.
- Cambiar de narrador en un video hecho: la voz nueva puede durar MUY distinto (Hope +14 % frente a Chatterbox Sarcastica). Medirlo
  (suma de `voz/cands`) y preguntar al usuario antes de seguir: velocidad natural (rebajar clips) o acelerar.

- **`silenciar_arranque` borraba una 1.ª palabra corta seguida de pausa** («Hoy, Jalisco…», historia_jalisco 22-oct-2026; `verificar` dio CER 3,9 % en la mezcla). Arreglado en `tts_select.py`: tras silenciar, Whisper vuelve a oír la toma y, si ya no aparece la primera palabra del guion, la toma se deja entera. Para rehacer una frase ya elegida: borra `voz/final/<clave>.wav` y corre `seleccionar` (la duración no cambia: basta `mezcla` + `final`).

## Voz de Edson PLANA en los reels de Juchipila (12-nov-2026)
- **«guácala» SIEMPRE con acento en el texto de la voz (29-dic-2026, corrección de Edson en `er_fia_atrocidades`):** un comentario decía «wakala» y ElevenLabs lo leyó «wakála». Las palabras de comentarios mal escritas (wakala, guakala) se pasan a su grafía correcta con su acento en `guion.py`; la tarjeta deja el texto tal cual lo escribió la persona. Arreglo barato sin mover nada: grabar solo esa oración (13 créditos) y empalmar la palabra de silencio a silencio (`_guacala.py` + `_guacala_empalma.py` de ese video).
- **Nombres locales (23-dic-2026, corrección de Edson al oír `jch_calle_presidencia`: «lo dice mal»):** Amoxóchitl → `FONETICA = {"Amoxóchitl": "Amosóchil"}` en el `guion.py` de cada reel que lo nombre (suena a-mo-SÓ-chil, sin «x» ni «tl»); en pantalla se escribe siempre «Amoxóchitl». Es excepción pedida por él a la escritura normal. Whisper lo transcribe raro: no es error. Los nombres locales nuevos que él corrija se suman aquí.
- El usuario eligió la «opción A» para `jch_gorditas`: su voz clonada `GUEeiSJYQQdbv0NJ86Im` (cuenta 2; en la 3 `hCU4QZdzzUliy58ezPBz`, `VOZ["por_cuenta"]`), `eleven_v4_turbo`, stability 1.0, style 0, SIN corchetes de emoción (`sin_etiquetas` con laugh/amused/warm/serious/calm). Muestra: `videos/jch_gorditas/audio/prueba_voz_edson_A_plana.mp3`.
- **Cuenta 4 (3-dic-2026, `jch_topes_54`):** el clon también vive en la cuenta 4 (`3QkWPKtPhtG7qje5lcqN`, mismas 2 notas, con su OK); las cuentas 2 y 3 se quedaron sin saldo. `por_cuenta = {2: …, 3: …, 4: "3QkWPKtPhtG7qje5lcqN"}`.
- Con stability 1.0 cada toma sale igual: si `seleccionar` la rechaza, regenerar no sirve; o se ajusta `CER_MAX_POR_FRASE`/`TAIL_MAX_POR_FRASE` tras revisar la transcripción, o se reescribe la frase («Aquí te esperamos» → «Aquí te estamos esperando»).
- **«Voz total» de `seleccionar` = solo las frases ACEPTADAS (16-nov-2026, `er_sinluz_atrocidades`):** con 87/139 frases aceptadas decía 1 019 s y se creyó que el video quedaba corto (se escribieron 7 escenas de más); con umbrales por frase (`_revisar_voz.py --umbrales`) eran 2 223 s (38 min). Antes de juzgar la duración: `ls voz/final | wc -l` = nº de frases del guion, o mirar el timeline de `tiempo`. Y tras regenerar una frase, `tiempo`+`beats` pueden recortar distinto TODO el video (192 → 193 beats): los clips van por id de beat; regenerar voz DESPUÉS de `bajar` obliga a remapear (`_reasignar.py` del mismo video).
