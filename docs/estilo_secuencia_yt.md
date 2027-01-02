# Estilo SECUENCIA YT — gameplay de YouTube por beat (Crónicas de Warcraft; luego Tamriel y Runa Caída)

Creado el 13-oct-2026 en la mudanza desde `C:\googleimagenes` (`docs/migracion_googleimagenes.md`).
Motor: `nucleo/secuencia_yt.py` (fuente de medios) + `nucleo/secuencia.py` (beats y armado de siempre).

## REGLA DE ORO Y LISTA DE CONTROL (el usuario, 30-oct-2026; leer ANTES de escribir `efectos.py`)
> **REGLA 13-dic-2026 (el usuario, viendo el MASTER de `wow_16dic`; TODOS los canales) · LOS CLIPS SON GAMEPLAY PURO Y LO QUE SE DICE SE COMPRUEBA.** RGC §R71.
> (1) **Nada de tarjetas ni animaciones de otros canales** (min 14:54: tarjeta «Quest Log · Ancient Gurubashi Idol · STEPS» de otro youtuber sobre el mapa):
> del clip de YouTube solo entra el juego; vale el HUD propio (barras, minimapa, bolsas, diario de misiones, diálogo de PNJ, tooltip nativo). Fuera
> infografías, fichas dibujadas, listas/tablas animadas, carteles de capítulo, caricaturas, mascotas, subtítulos, logos y anuncios. Los datos los ponen
> NUESTRAS animaciones, en español. (2) **Nunca la CARA de otro youtuber** (min 15:41: Burnout Dad hablando a cámara, 2 veces), ni en esquina ni a
> cuadro entero. (3) **Nada de la información que explica el OTRO video** (min 16:45: rótulo «Scarlet Commander Mograine · Level 42. Tank him away
> from your healer» y «Footage: Bulwark gameplay» de Bulwark): sus rótulos, consejos y guías en inglés no son nuestra narración aunque el tema se
> parezca. (4) **Vetar un canal = purgar YA sus clips fijados:** `evitar_canales`/`evitar_videos` solo filtran búsquedas NUEVAS; los beats fijados a
> mano en `busquedas.json` siguen ahí (en `wow_16dic` quedaron 14, entre ellos el de Burnout Dad). Tras vetar, cruzar `fuentes.json` contra las
> listas y rehacer los que caigan. (5) **Revisar cada clip en 3 cuadros** (0,5 s, mitad, final) antes de `fx`: dos revisiones de UN cuadro dejaron
> pasar ~40 clips así. Canales «explicadores» (videos hechos con diapositivas/tarjetas) → `evitar_canales` desde la investigación; preferir
> gameplay largo «no commentary». (6) **Lo que la voz afirma de un comentario se cuenta en su texto real** (min 17:02: «Buen video» son DOS palabras
> y la voz dijo «tres palabras, y las tres ciertas»): número de palabras, letras, emojis, fecha, todo contra el comentario cotejado. (7) **Kit
> Atlas: el modelo que pelea MIRA a su blanco** toda la pelea (en el gancho el orco estaba de espaldas al bicho); en la revisión de cuadros de una
> toma, mirar hacia dónde mira cada personaje.
> (8) **TODO SE LEE SOBRE CUALQUIER FONDO (RGC §R72):** el sello gris «LOS QUE NO HEMOS JUGADO» se perdía en una pelea; nada de texto
> translúcido, gastado o en gris/verde/rojo oscuro directo sobre el clip: placa opaca o contorno negro grueso, letra clara. Arreglado en
> `mg_atlas.sello` e `icono_dato`; en la hoja final (640×360) cada texto se lee o no pasa. (9) **Glifos que la fuente no trae** (Cinzel sin
> «→» = cuadro vacío): `mg_atlas._SUPLENTES` los cambia solo; en otro kit, comprobar con fontTools antes de usar flechas o símbolos.

> **REGLA 10 · LO QUE LA VOZ MANDA ESCUCHAR SE OYE (el usuario, 19-nov-2026, TODOS los canales):** en `cod_mandela3` ninguna cita de audio original se oía (elevador de No Russian original y japonés, y otras), aunque estaban en `PISTAS`. Tras `mezcla`/`final` y ANTES de subir: cada tramo que la voz manda escuchar se extrae de la MEZCLA FINAL, se pasa por Whisper y se mide contra la música; música agachada o en silencio, sin voz encima. Todas juntas en `previews/citas_audio.mp3` para oírlas. Detalle: RGC §R04 (10) y §R17.

> **REGLA 9 · SIN PRISAS (el usuario, 12-nov-2026):** el video queda bien DESDE EL INICIO. Nada de coordenadas, nombres, rutas ni fotos de memoria o «para salir del paso»: cada dato visual con su fuente comprobada, y la hoja final mirada cuadro por cuadro (cada marcador de cada mapa) ANTES del render. Si se acerca el corte de contexto, checkpoint y la pieza la hace bien la sesión siguiente; improvisar y arreglar después (re-render, resubida, voz) cuesta más tokens. Caso: `wow_forever_experiencia` (mapas en el mar, ruta inventada, Mina de los Ecos, «Montañas Crestagrana», voz en inglés).

> **REGLA 13-nov-2026 (el usuario) · HISTORIAS DE LORE: CADA CLIP ENCAJA CON LA FRASE.** En `tes_reina_loba` v2 había clips que no contaban la línea,
> un glitch de Skyrim a los 6:10 y textos de youtubers (tops, rótulos). Arreglo de la v3: (1) cada beat revisado contra su frase; glitch, mod, meme, top o
> marca de agua = fuera (`texto_clips.py` + `_texto_visible.py`, que lista los segundos con texto quemado NO tapados por una pantalla); (2) MUCHAS escenas
> de Flow (98 en 35 min) a cuadro entero con parallax (`fl3()` en `videos/tes_reina_loba/efectos.py`, plan cruzado con `_flow3_plan.py`), con ingredientes
> reales y fieles a Skyrim vanilla o al Oblivion de 2006 (no el remaster); (3) redes de intenciones (quién quiere qué, quién paga a quién) repetidas a lo
> largo de la historia para no perder el hilo; (4) las placas «narra» no caen sobre los nombres de un versus; (5) un bloque nuevo de FX va AL FINAL de
> `efectos.py` (`_ajustes.json` se aplica por índice); (6) a la tele, copia ligera NVENC ~3,2 Mbps (el MASTER de 2 GB corta la conexión).

> **REGLA 11-nov-2026 (el usuario): REVISAR CADA ANIMACIÓN EN SU CUADRO FINAL ANTES DEL RENDER.** `FAB_FX_FINAL=1 python fab.py <v> fx hoja`
> saca cada MG, mapa y pegatina justo antes de salir (todas las marcas disparadas). Errores que aparecieron en `wow_errores_30_60`:
> (1) `mg_wow.filas` con la etiqueta debajo de las casillas (ARREGLADO en el kit: ahora mide la etiqueta); (2) MG que nunca sale
> porque su ancla de cierre («o más», «del Alba Argenta») aparece antes en el guion → usar un trozo ÚNICO de la frase; (3) `PE.banda`
> con un ícono de objeto (56 px) estirado = mancha borrosa → solo con imagen grande; (4) `M.tiempos` con tramos de peso 1 y texto
> largo se corta en los bordes → pesos ≥ 6 y texto corto; (5) dos `com()` a la vez encimados → separarlos en x/y; (6) efectos de < 2 s
> (`fx --seco`: buscar duraciones cortas); (7) ROTULO con color fuera de la paleta (`verde`) tumba el render al 98 %.
> (8) **MAPAS: la foto o el rótulo de un punto saltaba de lado con el zoom de la cámara** (el usuario, 11-nov-2026: «primero estaba
> del lado izquierdo del punto y ahora está arriba… se desacomodan los elementos, sobre todo con rutas»). Causa: `mg_wow.ruta` elegía el
> hueco libre EN CADA CUADRO. ARREGLADO en el kit: cada rótulo y foto elige su lado UNA vez (cámara asentada en su paso) y lo mantiene
> (`LADO_ROT`/`LADO_FOTO`). Al revisar mapas, mirar 3+ cuadros del mismo mapa en distintos momentos del zoom. Si otro kit de mapas
> (`mg_mapa`, `mg_tes`, `mg_er`) coloca cosas «en el hueco libre» cuadro a cuadro, aplicarle lo mismo.
> (9) **TARJETAS: el personaje sin cara** (el usuario, 11-nov-2026: «se le corta la cabeza… hay que confirmar que se le vea la
> cara, lo que importa para reconocerlo», carrusel «¿Quién te la da?» con Ashlam). ARREGLADO en `peg_anim._llena` (lo usan pv, filav,
> carrusel, versus…) y `peg_estilos` (recorte cuadrado): una foto más alta que la tarjeta se recorta por ARRIBA. Al revisar la hoja
> final, toda tarjeta o marco con un personaje debe enseñar su CARA; si no, recortar la pegatina a mano (cara + hombros).
> `mg_mapa` (Tamriel, Runa, Gaming) ya fija también el lado de nombres y fotos (`LADO`, cuadro de referencia 0,9 s tras su marca).
> (10) **Rótulos largos cortados por los dos lados** («LAS VERDES COLINAS DE TUERCESPINA» en una reliquia de 340 px, la píldora de
> «Franclorn Forjador · solo estando muerto» más ancha que su tarjeta): `peg_estilos._rotulo` encogía la letra pero no el espaciado, y
> `peg_anim.m_clasico` tenía letra fija. ARREGLADO en el kit (mide hasta que cabe; el subtítulo también). Aun así, un nombre de 30+
> letras en una pegatina chica queda diminuto: partirlo en nombre + subtítulo. (11) `M.tiempos` con relleno claro (amarillo) ya pone
> el texto oscuro. (12) La franja del pie de cada miniatura de la hoja TAPA 26 px de abajo: algo pegado al borde inferior (las
> píldoras del `versus`) parece cortado y no lo está; en caso de duda, sacar el cuadro suelto. La hoja ya cierra cada clip (antes,
> con ~100 efectos y otro render en paralelo, se quedaba sin RAM).
> (13) **Opciones de una VOTACIÓN encimadas** (el usuario, 13-nov-2026, `tes_reina_loba`: «HISTORIAS DE LORE COMO ESTA» se montaba
> sobre «SOLO LISTAS Y TOPS»): `mg_tes.votacion` ponía dos columnas con letra fija sin medir. ARREGLADO en el kit: mide cada opción;
> dos columnas solo si todas caben (letra 50 → 40), si no, una columna. Mismo criterio para cualquier MG con textos lado a lado en
> otros kits (`mg_wow`, `mg_er`, `mg_cod`): si coloca textos en columnas fijas, que MIDA. En la hoja, mirar que ningún texto toque al vecino.
> (14) **`PE.banda` NEGRA o vacía** (mismo video: la pantalla de carga de la calavera de Potema, casi toda negra, con el `foco` por
> defecto de cara `(.5, .3, 2.0)` dejó una tira negra con un pedazo de calavera cortado en la esquina). La banda es una tira 6:1:
> el `foco` se pone SOBRE EL SUJETO de esa imagen (aquí `(.5, .47, 1.0)`), nunca el de por defecto a ciegas; con zoom 2 una imagen
> 1920 solo enseña 960×160 px. ARREGLADO a medias en el kit: `banda` imprime «⚠ banda CASI VACÍA» si la parte visible no tiene
> contenido — leer la salida de `fx hoja` buscando «⚠». Las pantallas de carga (`carga_*`) además traen TEXTO EN INGLÉS: el recorte
> no debe enseñarlo.
> (15) **CLIP DE FONDO CON TEXTO QUEMADO** (el usuario, 13-nov-2026, `tes_reina_loba`: «el video detrás tiene texto que no debe
> ir» = subtítulos amarillos en inglés del youtuber, «and grab the… tombs key on him», asomando junto a un versus). `_hoja_clips.py`
> mira 2 cuadros chicos por clip y los subtítulos van y vienen. AHORA: `python nucleo/texto_clips.py <v> -j 4` (OCR local
> `rapidocr-onnxruntime`, 1 cuadro/s de cada clip → `previews/texto_clips.json`) justo tras `bajar` y otra vez tras cada
> `--rehacer`; `chequeo` lo corre solo (sección 6). **22-nov-2026: solo marca texto con forma de AJENO** (subtítulo centrado
> abajo, rótulo centrado ancho o título grande, con frase de ≥ 12 letras): antes marcaba 168/210 clips de wow_errores_60, casi todo
> HUD, y la lista no servía. Guarda las cajas en `previews/texto_clips_cajas.json` → `--refiltrar` re-filtra sin OCR; `--todo` = lo
> de antes. Una marca de agua CHICA en una esquina ya no la ve (es igual que el HUD): esa sale en las hojas de `medios`.
> **4-dic-2026 (`cod_villanos_zombies`, ~15 clips medidos a mano):** ahora también ve la letra CHICA del juego (CoD < 3 % del
> alto, BOCW/BO4 al 60 %: diálogo «Nombre: frase» del 55 % hacia abajo), el aviso de trofeo/logro de la consola, la barra
> FPS/LATENCY del streamer pegada arriba y el texto dentro de las franjas negras de una cinemática (mide las dos franjas), y
> PROPONE el `recorte_por` de cada clip con la regla del 30-nov (franja negra incluida), listo para pegar. Lee el
> `recorte_por` de guion.py: lo que ya queda tapado sale ✔ y no entra en `texto_clips.json`, así el `chequeo` §6 solo enseña
> lo que se sigue viendo. `--cada 0.5` = 2 cuadros/s (subtítulo que asoma medio segundo). Subtítulos, rótulos o títulos de otro canal = `bajar N --rehacer` u otra fuente;
> el HUD/menús del propio juego sí valen. En las búsquedas, evitar «guide/walkthrough with captions»; preferir longplays sin narrar.
> (16) **VERSUS SOLO CON DUELO REAL** (el usuario, 13-nov-2026: «a veces pones el versus en situaciones donde no encajan… ponla
> bien y no nada más porque sí»). `PR.versus` = dos lados que CHOCAN en el guion en ese momento (uno le pone una trampa al otro y
> alguien gana, un combate, una rivalidad por lo mismo) y, si hay `ganador`, la voz lo dice. NO para dos cosas que solo se nombran
> juntas, comparaciones sin conflicto o «A y B» (eso es `carrusel`/`tabl`/`podi`). Potema contra Antíoco por el trono sí encaja
> (aprobado por el usuario). (17) **LA IMAGEN DEL PERSONAJE ES LA DE ESE MOMENTO DE LA HISTORIA**: en la misma pegatina, Potema
> VIVA y joven salía como su CALAVERA de Skyrim (además una imagen de 512 px estirada a media pantalla = pixelada). En una
> historia de lore, mientras el personaje vive va su retrato vivo; calavera, espíritu o estatua solo cuando la voz llega a eso.
> En la hoja de pegatinas, mirar cada personaje contra la frase y la ÉPOCA de la frase.
> (18) **EL CLIP DE FONDO DE UNA FRASE DE PERSONAJE ENSEÑA A ESE PERSONAJE** (el usuario, 13-nov-2026, `tes_reina_loba` min 30:15:
> mientras hablaba el espíritu de Potema salía Falk Barba de Fuego, «es un hombre hablando»). Toda frase de `VOZ_POR_FRASE` se mira
> contra su beat: nadie de otro sexo, edad o especie hablando en cuadro; mejor el personaje mismo (su pelea, su escena) o un plano sin
> nadie que hable. Menús del juego (habilidades, trueque) tampoco van detrás de una cita.
> (19) **ÁRBOL GENEALÓGICO EN HISTORIAS DE FAMILIA** (13-nov-2026: «para no perdernos»): `mg_tes.arbol` (genérico) + un `_arbol.py`
> por video con personas, lazos y retratos; aparece 4-5 veces, CRECIENDO con la historia (ver/foco/tacha/nota por marca). Hoja del
> cuadro final de cada aparición antes del render (`_arboles_hoja.py` de `tes_reina_loba`).
> (20) **VOZ DE ESPÍRITU / MUERTO**: `VOZ_FX = {key: "espiritu"}` en guion.py (`nucleo/voz_fx.py`, en la mezcla: voz grave doblada,
> metal, reverb de cripta y eco, tipo caballero de la muerte; aprobado por el usuario el 13-nov-2026). El mismo personaje VIVO va limpio.
> (21) **MÚSICA QUE LA VOZ EVOCA, CON LA VOZ CALLADA**: «Sangre de Dragón» → el tema *Dragonborn* suena solo unos segundos (el usuario,
> 13-nov-2026). Pausa en el timeline ya hecho con `_pausa.py T D scene-NNN` (corre timeline, beats y transiciones; beat nuevo con
> su clip) y `DESTACADOS` en `armar_musica_ost.py`. Mejor decidirlo ANTES de `tiempo`/`beats` (un `tiempo` nuevo borra la pausa).
> (22) **RENDER POR TRAMOS = UNIR ANTES DE `final`**: `final` lee `salida/video_sin_audio.mp4`; si los tramos no se unen
> (`ffmpeg -f concat … -c copy`), sale el MASTER con el render VIEJO (tes_reina_loba, 13-nov-2026). Tras `final`, mirar 3 cuadros
> donde hubo cambios contra la ventana de su FX (`_ventanas.py`): un FX adelantado o atrasado = video viejo.
`videos/tes_secretos_40/` es el nivel mínimo: el usuario lo aprobó con «la edición quedó perfecta, el guion perfecto, la burla perfecta» y
pidió aplicarlo en todos los demás canales. Vale para Warcraft, Tamriel, Runa y Gaming con su kit y su interfaz; los canales con otro
motor aplican las mismas ideas con el suyo (`docs/reglas_globales_completas.md` § «REGLA DE ORO»).

**SIN TRAMOS VACÍOS Y EL GUION INVOCA IMAGEN (el usuario, 3-nov-2026, `cod_mw4_secretos`: «le faltan más animaciones y pegatinas, hay momentos donde se sienten vacíos; que el guion invoque más animación o pegatinas, sobre todo en el gancho del primer minuto»).** El video ya subido se rehízo: tenía 545 s de 1004 con el clip solo. (1) **El guion se escribe para que cada frase nombre algo que se pueda VER** (personaje, objeto, arma, logro, lugar, cifra); el gancho, una cosa visible por frase. (2) **Gancho saturado:** un elemento nuevo cada 2-3 s (pegatina, MG o corte de plano); cortes rápidos con OTROS clips ya bajados como FX `video` a cuadro entero (`vid()` de `videos/cod_mw4_secretos/efectos.py`, van PRIMERO en FX) sin renumerar beats. (3) **Ningún tramo de > ~4 s sin pegatina ni MG** salvo que suene un audio nombrado o el clip enseñe la pantalla real: medirlo con `fx --seco` (script de huecos en el ESTADO del video) ANTES de `fx hoja`; meta ≥ 5 MG y ≥ 5 pegatinas por minuto. (4) MG de relleno nuevos en `mg_cod`: `objetivo` (casilla que se marca), `marcador` (rombo sobre algo del clip con metros que bajan), `contador` (cifra que rueda) + `zoom` lento. (5) Rótulos SIEMPRE con `dur` (sin él duran hasta el final del beat y tapan lo siguiente). (6) Anclas `de=` únicas: «En Bombay, Gaz» casó 7 min antes y dejó un legajo en pantalla 4 minutos.

**Las reglas SUMAN, nunca sustituyen.** Lo que perdió la primera versión de ese video fue justo eso: al añadir mapas bajaron las fichas
de ~28 a 11, el primer MG salió en 3:42 y no hubo otro hasta 13:12. Todo pedido nuevo se añade encima de esta lista:

| Capa | Mínimo | Cómo |
|---|---|---|
| Clip por beat | Enseña lo que dice la voz, del MISMO juego | `fuentes.json`, hojas `medios`; un clip de otro juego no se tolera ni 1 s |
| Lo que dice la voz se VE | Lugar, persona u objeto nombrado: imagen real en ese momento | Clip, `pant()` o pegatina; «se ve X» = X en pantalla (Torre Blanca, no un lago) |
| **Lo que no existe o no se encuentra (el usuario, 5-nov-2026)** | Si no hay imagen ni clip real (cortado, beta, sin arte, nunca terminado), se GENERA en Flow como captura real del juego | Receta abajo, § «Lo que no existe: Flow con ingredientes del juego» |
| Fichas de interfaz | ≥ la mediana del canal (`chequeo`) | Translúcidas, con la interfaz del juego |
| MG | Desde el gancho y repartidos, sin huecos de minutos; nuevos para ESTE guion | Kit `mg_wow`/`mg_tes`/`mg_er`/`mg_gaming`; más si el guion lo permite |
| Mapas con ruta | ≥ mitad de los puestos en listas de misiones; siempre que se hable de dónde | § MAPAS REALES CON RUTA |
| Pegatinas | Cada nombre real; ≥ 1 de cada 3 en estilo no estándar | Abajo |
| Comentarios | ≥ 4 agradecimientos (con anécdota/remate, sin anunciar la pausa, nunca tras Overgear; §R50) + 2-3 críticas con burla disfrazada | § COMENTARIOS, puntos 2b y 2c |
| Sonido del juego | OST oficial, `ambiente_por`, SFX del mismo juego | § Sonido original |
| Lo que la voz dice que SUENA se OYE | Cada «escucha…», música, voz o grito nombrado: su tramo audible con la voz callada | § Sonido original, «Si la voz nombra un sonido» |
| Campaña de suscripción (Runa, Tamriel) | 6-10 s hacia el 70-80 % | § CAMPAÑA DE SUSCRIPCIÓN |
| Nada se sale del cuadro ni se encima (el usuario, 3-nov-2026, `tes_sentinel_teaser`: cifras de `contadores` cortadas por el borde derecho, una ficha tapando el título del intro) | Todo MG, ficha y pegatina con margen ≥ 4 % en su punto MÁS ancho; dos gráficos a la vez nunca se tapan | `python _bordes.py` (copiar de `videos/tes_sentinel_teaser/`) ANTES de renderizar: 0 encimados; con `x=.76` un `contadores` de `ancho=1100` se sale: x ≤ .70 o ancho menor |
| Clip de otro TEMA (el usuario, regla 3) | Ni memes con escenas de series o películas | `video-meme` de búsqueda (p. ej. «When Stormcloak fans learn…» metía a un actor de Breaking Bad): mirar `previews/final_hoja.jpg` y rehacer |

**Medición de referencia** (`tes_secretos_40`, por minuto): fichas 1,7 · MG 1,4 · mapas 0,7 · pegatinas 3,1 · comentarios 0,5.

**Animaciones de presentación variadas (el usuario, 5-nov-2026, TODOS los canales: «tienen que ser muchas más formas para que no se sienta repetidas»):** la mayoría de las pegatinas van con `pv()` / `filav()` / `pil()` de la plantilla (`nucleo/peg_anim.py`: 8 marcos × 21 entradas × 7 estancias × 18 salidas, con un rotador por video que nunca repite la misma dos veces seguidas y recorre todo el catálogo); `peg()` clásica solo de vez en cuando. Tabla en § «CATÁLOGO DE ANIMACIONES DE PEGATINAS»; `chequeo` mide la variedad.
**Pegatinas variadas (`nucleo/peg_estilos.py`, temas `tes`, `wow`, `er`, `gaming`):** `silueta` = personaje SIN fondo a media pantalla con
la cara bien visible y el video corriendo detrás (colocar con `pos_silueta`); `reliquia` = objeto sobre círculo de runas; `banda` = tira
de cine con los ojos; `camafeo` = medallón para menciones rápidas; `legajo` = expediente; `abanico` = cartas al enumerar. Cambia también
tamaño, posición y giro de las normales, y diseña estilos nuevos: no debe sentirse que todas son iguales. **Iconos de objeto (2-nov-2026, `wow_objetos_secretos_forever`: medallones VACÍOS):** rembg se come los íconos de Wowhead (ilustración cuadrada a sangre): `reliquia` detecta el recorte fallido (`recorte_fallido`, < 17 % opaco) y hace flotar el ícono ENTERO en marco de MMO; `camafeo` ya no amplía más de 1,25x (para íconos, `foco=(.5, .5, 1.0)`); los nombres largos se encogen. Si el ícono por sí solo no se entiende (Página quemada = retazos de cuero), en el mapa va su FICHA real de Wowhead: punto `(x, y, nombre, sub, "ficha:" + ruta del apoyo wowhead)` (`mg_wow._foto`). Mira SIEMPRE la hoja de pegatinas con los recortes (`pegatinas/_rec/`) antes de renderizar. Para silueta usa un fotograma
nítido ≥ 1000 px; si rembg arrastra a otro personaje, recorta antes. **PERSONAS REALES = NUNCA TRANSLÚCIDAS (el usuario, 10-nov-2026, `wow_secretos_primeros_niveles`: la foto de Michel Koiter salió con `silueta` fundida con el gameplay y solo se leía el rótulo):** rembg sobre una foto real (persona, grabado) deja un alfa parcial y la cara se transparenta; para gente real, `pv(..., marco="museo"|"polaroid"|"carta", tam≥600)` opaco a media pantalla con la cara recortada de antemano (que el marco no la corte), o `pant()`. `silueta` solo para personajes del juego con fondo limpio. **MG de pasos (`M.cadena`) nunca con nodos que esperan marcas lejanas: si la voz recorre lugares, MAPA con ruta** (el puesto 1 del mismo video: «LA CADENA SIGUE» se quedó quieto con 2 nodos mientras la voz nombraba 6 zonas y tapaba la recreación de Flow). Código de ejemplo: `videos/tes_secretos_40/efectos.py`.

**Antes de renderizar:** `python fab.py <v> chequeo` (también corre solo antes de `video`; nunca bloquea). Da la densidad contra la
mediana del canal, lo que la voz nombra sin apoyo (`previews/chequeo_narracion.md`) y los clips de otro juego. Es una pista de texto: lo
que marca se mira a mano.

### Lo que no existe: Flow con ingredientes del juego (el usuario, 5-nov-2026, TODOS los canales)
«Cuando tengas que mostrar una imagen o vídeo que no exista o no encuentres, genérala con Flow usando como ingredientes ejemplos
del juego, para que salga como foto real del juego, respetando el estilo gráfico.» Casos: contenido cortado o beta (la torre de
la bruja que nunca se terminó, el Jinjo musculoso de `bt_50_secretos`, que se quedaron sin imagen), personajes o escenarios sin
arte en ninguna wiki, ideas de documentos de diseño (un jefe que iba a ser una roca), versiones prototipo.
1. **Antes**, buscar de verdad (wiki por API, Commons, TCRF/archive.org, YouTube con `ytsearch`). Solo si no hay nada, Flow.
2. **Ingredientes reales** (Ctrl+V en el campo del prompt, `flow-ingredientes-ctrl-v`): 2-3 capturas del juego del mismo sitio o
   personaje (cuadros 1080p con `yt-dlp -g` + `ffmpeg -ss`, renders de la wiki) para que copie la paleta, las texturas y la
   resolución. Nano Banana 2.1, 16:9, x2.
3. **Prompt**: «in-game screenshot of <juego> (<consola, año>), <qué se ve>, same low-poly models and textures, same camera and
   lighting as the reference images, no text, no UI overlays, no watermark». N64 = polígonos y texturas de N64, nunca ilustración
   ni render moderno. Para beta: «unfinished beta/prototype build look» si ayuda.
4. **Honestidad**: lo generado NO se presenta como captura auténtica. Lo cortado/beta lleva en su ficha o rótulo una marca chica
   («RECREACIÓN» / «ASÍ PUDO VERSE»), y la voz no dice «esta es la imagen real». Personas reales nunca se generan.
5. **Uso**: `pant()` a pantalla completa o pegatina/banda en el momento en que la voz lo nombra; guardar en `pegatinas/flow_<slug>.png`
   y anotar en `pegatinas/_fuentes.txt` «Flow, recreación con ingredientes: …». Mirar el resultado antes de usarlo (sin manos raras,
   sin texto inventado, sin otro juego).
6. Vale igual para clips (Flow video, `docs/estilo_secuencia_flow.md`) cuando lo que falta es una acción y no una imagen fija.
### CADA IMAGEN ES DE LO QUE SE NOMBRA (el usuario, 6-nov-2026)
«Moggies» (guerreros tigre de Targitzan, wiki «Moggy (Enemy)») salió con la foto de Moggy, el osito hijo de Boggy. Antes del render:
hoja `previews/pegatinas_check.jpg` (cada imagen de efectos.py + la frase que la llama) mirada a mano, y la página de origen de cada
descarga comprobada (infobox: especie, mundo, juego). Detalle y pasos: `docs/reglas_globales_completas.md` § «CADA IMAGEN ES DE LO QUE SE NOMBRA».

### PROMESAS VISUALES: comprobación obligatoria antes del render (el usuario, 5-nov-2026)
«Hay ocasiones donde el guion menciona algo que se debe ver y no sale en video ni imagen, como el puesto 2 de los 50 secretos de Banjo
(la formación de rocas de Terrydactyland vista desde arriba): debes asegurarte de que se vea lo que dice el guion.»
1. Tras escribir `efectos.py`, hacer `promesas.md` en la carpeta del video: una fila por frase que describe algo concreto que el
   espectador debería estar viendo (una forma, un letrero, un objeto, un personaje haciendo algo, «vista desde arriba», «junto a…»,
   «escucha…»), con el segundo del timeline y CÓMO se ve (clip `scene-NNN` + segundo de la fuente, pegatina, `pant()`, Flow).
2. Sacar un cuadro de cada promesa (de los medios + capa de fx, o del MASTER) en una hoja `previews/promesas_NN.jpg` y MIRARLA.
3. Lo que no se ve: otro segundo del clip, una captura (`yt-dlp -g` + `ffmpeg -ss`), pegatina o Flow con ingredientes (sección
   anterior). Si ni así, se reescribe la frase ANTES de la voz. Nunca se entrega una promesa sin imagen.
4. **Anclas repetidas (10-nov-2026, `wow_secretos_primeros_niveles`):** `ancla()` toma la PRIMERA vez que la voz dice esas palabras;
   el gancho suele adelantar frases de los puestos («Una estatua con los ojos rojos»), y la recreación de Flow del puesto 7 salía en el
   segundo 30. Toda ancla de `pant()`/`pv()`/rótulo debe ser única (más palabras o `"…#2"`), y las `marcas` de MG/mapas también: tras
   escribir `efectos.py`, recorrer `capa.fx` y avisar de toda marca con `_marcas` < 0 o > duración. Plantilla: `videos/wow_secretos_primeros_niveles/_promesas.py`
   (promesas con cuadro real) y `_peg_check.py`.

### La voz no cita fuentes (el usuario, 12-nov-2026, TODOS los canales)
«Dices mucho UESP… debes narrar más como si fuera experiencia propia o simplemente no decirlo; "según UESP" se escucha como que
no sabemos y nos guiamos solo de eso». Fallo: `tes_builds_rotas` dijo «UESP» 12 veces («según UESP», «UESP lo midió», «literal de UESP»).
- La voz habla como quien lo jugó y lo comprobó: «lo probé y…», «haz la cuenta: …», «el juego no lo cuenta como crimen», o el dato a secas.
- Nada de «según UESP / la wiki / Wowhead / Fextralife / la guía / los foros», ni «revisé los videos». Las fuentes van en la descripción.
- Un mito se desmiente con autoridad propia: «La pantalla de carga dice que duplica tu magia. Mentira: duplica lo rápido que vuelve».
- Excepción: un comentario o un datamine famoso que ES la noticia («un minero de datos encontró…») puede nombrarse una vez.
- `chequeo_yt` (antes de `voz` y en `chequeo`) avisa de cada frase con la fuente citada → reescribir antes de generar la voz.

### LAS ESCENAS IMPORTANTES SE VEN EN MOVIMIENTO (el usuario, 18-nov-2026, TODOS los canales)
«Hay partes donde el guion menciona una escena o algo importante que podría ser interesante de ver… sí busques ese clip, para que
el espectador vea la escena importante. Y como última opción, si no existe, la generes con Flow, un video cortito de 4 o 6 segundos,
en baja calidad para luego reescalarlo. No en todo el video, solo donde sí sea realmente necesario.» Fallo: `fo_refugios_25`, la
bicicleta del Refugio 88 (5 % de probabilidad de electrocutarse) iba con pegatina y un clip de otra cosa; pasaba igual en otros puestos.
1. **Qué cuenta como ESCENA IMPORTANTE:** un suceso que la voz cuenta y que el espectador querría VER pasar: una muerte, una descarga,
   una explosión, una traición, una puerta que se abre, una reacción, el remate de una misión o de un experimento. No los datos
   sueltos (fechas, cifras, quién lo diseñó). Al terminar el guion: lista `escenas.md` (frase, segundo, qué debería verse) junto a
   `promesas.md`; en un video de lista, ≈ 1-3 por puesto.
2. **Orden:** (a) el clip REAL del juego con ESE momento en ese segundo: buscarlo con los subtítulos automáticos de las guías
   (`yt-dlp --write-auto-subs --skip-download`, grep de la palabra clave) o por capítulos, y comprobar el cuadro; (b) otra guía,
   otro idioma de búsqueda (en inglés suele haber más), cinemáticas o «all endings»; (c) **último recurso: video de Flow de 4-6 s**
   desde un cuadro clave de Nano Banana con ingredientes reales del juego (mismo estilo gráfico, el personaje real), generado en
   **360p** y descargado como **«720p · Resolución mejorada»** (gratis; `docs/estilo_secuencia_flow.md` § «Clips de video»),
   prompt con «Sin diálogo, sin voces audibles», marcado RECREACIÓN como las imágenes de Flow.
3. **Cómo entra:** como medio del beat (`bajar N --url --desde` o el .mp4 de Flow en `medios/scene-NNN.mp4`), a pantalla
   completa en el segundo en que la voz lo cuenta; la pegatina va ENCIMA o después, nunca en lugar de la escena.
4. **Comprobación:** cada fila de `escenas.md` con su cuadro del MASTER (hoja `previews/escenas_NN.jpg`) antes de entregar.

### CADA ÍTEM MUESTRA LO QUE SE NARRA, AUNQUE EL CLIP SEA FEO (el usuario, 10-dic-2026, TODOS los canales) → RGC §R69
En listas (raros, jefes, secretos, objetos) cada beat del ítem lleva un clip donde SE VE ese ítem: varios tramos de su video (aunque sea 360p con interfaz) valen más que clips bonitos de su zona. En `busquedas.json`, para cada beat del ítem, `{"url", "desde"}` con el segundo en que aparece; las búsquedas de zona solo para frases que hablan de la zona. En la hoja de `medios`: «¿se ve al que se nombra?» beat por beat.

### TODO LO QUE SE NOMBRA SE MUESTRA, CON VIDEO DE PREFERENCIA (el usuario, 10-nov-2026, TODOS los canales; OBLIGATORIO en secretos y huevos de pascua)
«Siempre lo que hables se tiene que mostrar con imágenes o videos de preferencia, sobre todo objetos, personajes o locaciones.
En secretos y huevos de pascua nos tenemos que apoyar con videos e imágenes obligatoriamente.» Fallos en `wow_secretos_primeros_niveles`:
el brazo de Terminator era un recorte verde borroso que no se distinguía; la caja de pesca hundida de Loch Modan y los secretos de las
Ruinas de Lordaeron (la chimenea, los jefes ocultos) iban solo con mapa y fichas, sin enseñar el objeto ni el sitio.
1. **El mapa NO basta.** Mapa = dónde está; además hace falta QUÉ es: el objeto en su sitio, el PNJ que habla (con su cara), la sala o
   el rincón exacto, el paso que desbloquea el secreto (clic, gesto, objeto) y lo que pasa después (aparece el jefe, sale el mensaje).
2. **Orden de preferencia:** (a) clip del beat que enseña ESE secreto en ese segundo (guía del propio secreto, con `desde` exacto);
   (b) si el clip no lo enseña claro: captura a resolución completa de la guía (`yt-dlp --download-sections` a la mayor calidad +
   `ffmpeg -ss`, recorte limpio sin rótulos del youtuber) como `pant()` a pantalla completa o pegatina GRANDE (`tam` ≥ 600, media
   pantalla); (c) varias capturas en secuencia (`carr`/`tabl`/`vs`) cuando el secreto tiene pasos; (d) Flow con ingredientes reales
   solo si no existe material.
3. **Que se distinga:** una pegatina borrosa, diminuta o recortada de un cuadro de 480p no cuenta; buscar otra fuente (4K/1080p) o
   pasar a `pant()`. Se mira en la hoja de promesas a tamaño real.
4. La comprobación va en `promesas.md`: cada objeto, personaje y lugar nombrado = una fila, aunque la frase no diga «se ve».
5. Las frases de la voz hablan como quien estuvo ahí («recorrí esas salas», «le hice clic»), nunca «revisé los videos» ni «uno de los
   que lo grabó» (el usuario, 10-nov-2026).

7. **Ampliada (el usuario, 5-nov-2026): «si necesitas generar pegatinas o mapas o lo que sea, también puedes apoyarte de Flow cuando
   no encuentres material o quieras enriquecer».** Flow vale también para ENRIQUECER aunque haya material: pegatinas con más calidad
   (render limpio del personaje desde una captura borrosa), mapas ilustrados de zonas que la guía no cubre (vista aérea del sitio
   con el estilo del juego, con la geografía REAL conocida: nunca posiciones inventadas; rótulo «mapa ilustrado»), fondos y escenas
   de apoyo. Siempre con ingredientes reales y respetando el estilo gráfico del juego o del canal.

## Flujo
```
python fab.py nuevo <v> --yt          plantilla videos/_plantilla_yt (VOZ = Johnny de ElevenLabs, 2-nov-2026; SECUENCIA fuente="yt", LYRIA épica)
python fab.py <v> voz | seleccionar | tiempo
python fab.py <v> beats               cortes en pausas reales, ~8,6 s (clip_s)
python fab.py <v> busquedas           crea busquedas.json vacío y lista los beats; Claude escribe una búsqueda por beat; repetir valida
python fab.py <v> bajar [-j 4]        busca (ytsearch), elige tramo, baja SOLO ese tramo (≤1080p, ≥720p) y lo corta a medios/scene-NNN.mp4
python fab.py <v> medios              hojas previews/medios_NN.jpg — MIRARLAS
python fab.py <v> bajar 12,15-17 --rehacer        otro tramo/candidato
python fab.py <v> bajar 12 --q "Thunder Bluff"    otra búsqueda solo para ese beat
python fab.py <v> bajar 12 --url https://youtu.be/ID --desde 312   video y segundo exactos
python fab.py <v> fuentes             beat → video/canal/segundo; salida/creditos.txt para la descripción
python fab.py <v> video [--tramo a-b]  arma con transición slideleft (0,35 s)
```
Velocidad medida: 4 clips en 37 s con `-j 4` (≈ 100 clips de un video de 15 min ≈ 15 min).

## Cómo escribir busquedas.json (lecciones heredadas del sistema viejo)
- **2-4 palabras, en INGLÉS, nombre propio primero**: «Thunder Bluff», «Thrall Orgrimmar», «Kith'ix raid».
- **Nunca varios nombres propios juntos**: YouTube devuelve CERO (probado: «Ratchet centaur chase Barrens»).
- Lista = respaldos en orden: `["Kith'ix raid", "Unbinding of Kithix", "WoW raid boss fight"]`. Lo recién salido
  (parche de esta semana) tiene pocos videos: pon siempre un respaldo genérico.
- El sufijo `World of Warcraft` se añade solo (salvo que la búsqueda ya diga WoW).
- `{"url", "desde"}` para lo que hay que enseñar sí o sí (la captura del tema, un jefe concreto).
- **«no commentary» / «gameplay» mejor que «guide» / «farming»** (wow_clases_ocultas, 13-oct): las guías traen rótulos
  gigantes, tablas y webcam (35 de 80 clips rechazados en la primera pasada); «Westfall no commentary» sale limpio.
- `--rehacer` recuerda los videos rechazados por beat (`fuentes.json` → `_rechazados`) y no los vuelve a elegir.
- **Listas largas de lugares/PNJ de Classic (`wow_curiosidades_reinos_este`, 216 beats, 18-oct-2026): 89 rechazados (41 %)** en 6
  vueltas: guías con fichas/mapas (Thraex, Platinum WoW, WoWAholics101), webcams, marcas (DRDEEPWOUND, MACHINIMA, THELTCOLONEL),
  «like & subscribe», Warcraft II/III, cinemáticas de BfA. Lo más limpio por zona: **Meisio** («<zona> - Music & Ambience» / «Gameplay,
  No Commentary, ASMR», 1 h, 4K) → para la 2.ª vuelta, «<zona> no commentary» o `--url` de un video de Meisio con otro `--desde`.
  Revisar los rehechos en un mosaico propio (ffmpeg, un cuadro por clip) es más barato que regenerar todas las hojas.
- Búsquedas iguales en beats seguidos: el motor toma otro tramo, pero mejor variar el plano.

- **`wow_curiosidades_kalimdor` (108 beats, 21-oct-2026): 54 rechazados (50 %) en 6 vueltas.** Fuentes nuevas que ensucian: Warcraft III
  («Frozen Throne bonus campaign», RTS), retail («Midnight Falls», «Mechagon», Frondavil moderno con franjas), Turtle WoW (servidor
  privado), «Then and Now» con rótulos de zona, videos de lore/guía con su propio gráfico encima (texto del libro + portada de EverQuest
  + marca), webcams y carteles (DCARR GAMING, Noob2Boss, «Join on twitch»), mapas abiertos o pantallas de carga. Una búsqueda de zona
  puede devolver OTRA zona («Desolace Meisio» → Feralas, «Un'Goro Crater Meisio» → Crestagrana): leer el TÍTULO en la salida de `bajar`
  antes del mosaico. Planos de ambiente casi fijos (Meisio parado) se salvan con `CAMARA = {"scene-NNN": dict(a=(1,0,0), b=(1.15,0,-.1))}`
  en efectos.py (acercamiento lento) en vez de rehacer.
  OJO (29-nov, cod_zombies_eliminado): `CAMARA` solo se aplica a FOTOS (`Imagen`, secuencia.py:755); en un beat de CLIP de video
  no hace nada. Para quitar números/marcas de un clip: `SECUENCIA["recorte_por"]` (acepta tupla izq, arriba, der, abajo).

## Filtros automáticos (`_apto`, `_juzgar`)
- Duración del video 90 s – 240 min; fuera títulos con reaction/podcast/tier list/news/shorts; `evitar_canales`.
- Tramo dentro del 12 %–88 % del video (sin intros ni outros), sin repetir tramo del mismo video (±L+20 s) y los
  videos de beats cercanos pasan al final de la cola.
- Rechaza clip **oscuro** (luz media < 0,07), **quieto** (menús, pantallas de carga) y **webcam de streamer**: cara
  Haar que se queda fija (±12 px) en ≥ 3 de 4 cuadros fuera del centro. El tono de piel NO sirve (la madera tauren da
  94 % «piel», probado 13-oct); lo que distingue la webcam es que no se mueve con la cámara del juego.
- Sin audio: se baja solo la imagen (`ambiente=0`).

## Voz Applio: fonética (el usuario, 13-oct-2026)
**Desde el 2-nov-2026 los videos NUEVOS de Warcraft y Tamriel usan JOHNNY de ElevenLabs** con corchetes (sin `[whispers]`
ni `[excited]`) y escritura normal; el primero de Warcraft abre con la mini discusión del cambio de voz: `docs/voz.md`
§ «Warcraft y Tamriel = JOHNNY». Lo de abajo vale para Applio.
La voz base (`fr-FR-RemyMultilingualNeural`) es multilingüe: una palabra en inglés le hace cambiar de idioma/acento
(«Overgear» como se escribe, frases en otro idioma). Regla: **todo nombre en inglés sin traducción oficial va en
`FONETICA`** de guion.py (`"Overgear": "Óverguir"`, `"Forever": "Foréver"`, `"Blizzard": "Blízard"`, `"self-play": "sélf pléi"`,
`"Coldflame Saber": "Cóldfleim Séiber"`…; grafías del canal en `C:\googleimagenes\FONETICA_CHECKLIST.md`). El TTS lee la
fonética y el guion queda con la grafía real (.srt, Montaje, apoyos, YouTube); `seleccionar` acepta la que dé menos CER.
Con traducción oficial (Wowhead es), se usa la traducción. «WoW» se escribe «World of Warcraft» (así lo dice la voz).
**Nada de frases sueltas de 1-3 palabras**: «Oficialmente.» salió en portugués y «Guarda ese dato.» en italiano; se alargan
(«Al menos, eso es lo oficial.»). Comprobación: Whisper sin idioma forzado por frase (`language=None`) → toda frase con
idioma ≠ es o p(es) < 0,95 se reescribe. Palabra que acaba frase y RVC emborrona («la Horda.» → «la orba»): moverla al medio.
**REGLA: LA VOZ NUNCA HABLA EN OTRO IDIOMA (el usuario, 10-nov-2026, `wow_secretos_primeros_niveles` ya programado: hacia el
segundo 30 Remy leyó en inglés «Un brazo de Terminator sobre un pedestal…»; «Número cinco. Kyle ha desaparecido.» igual).**
`seleccionar` solo mide el idioma de la TOMA ENTERA: una oración en inglés dentro de una frase larga pasa, e `IDIOMA_LIBRE`
dejó pasar dos sin oírlas. Desde ahora: (1) **`python nucleo/idioma_voz.py <v>`** (Whisper sin idioma forzado, ORACIÓN POR
ORACIÓN de `voz/final`, umbral p(es) ≥ 0,80, `voz/idioma.json`) después de `seleccionar` y antes de `video`; `chequeo` lo corre
solo (punto 5) si falta o es viejo, y un fallo BLOQUEA la entrega. (2) Arreglo: todo nombre extranjero, también los de cine
o cultura pop («Terminator» → «Terminátor»), en `FONETICA` con grafía española; si sigue, reescribir la oración (más larga, el
nombre en medio, no al principio). (3) **`IDIOMA_LIBRE` queda prohibido** en Applio salvo oído a mano y sin nombre extranjero.

## Lo que la revisión de la hoja tiene que cazar (los filtros no lo ven)
Otro juego u otra expansión que no toca, texto/logos de otro canal encima, fan-art estático de videos de lore,
interfaz recargada que tape el sujeto, el sujeto equivocado (otra raza/zona). Se rehace con `--rehacer` o `--q`.

## Apoyos, motion graphics y patrocinio (S2b/S3, 13-oct-2026; primer uso `wow_clases_ocultas`)
Todo vive en `videos/<v>/efectos.py` (capa de `nucleo/secuencia_fx.py`), anclado a palabras de la voz:
```
python fab.py <v> apoyos            APOYOS -> apoyos/<hash>.png (Chrome headless vía Playwright) + hoja previews/fx_NN.jpg (MÍRALA)
python fab.py <v> fx                audio/fx.wav (sin SFX nuevos no gasta créditos)
python fab.py <v> fx montaje        tramos con MG/videos pre-renderizados a 960 px para la vista «Montaje» del panel
                                    (desde el 19-oct-2026 `fx` lo hace SOLO: regla del usuario, el Montaje enseña siempre MG,
                                    pegatinas, fichas y pantallas en Warcraft, Tamriel, Runa Caída y Crónicas del gaming)
```
- **Apoyos** (`nucleo/apoyos.py`, ~30 en 11-12 min, regla de canal): `wowhead="classic/929"` = tooltip REAL en es-MX (también
  `classic/npc/3887`, `classic/spell/N`); `tarjeta=dict(titulo, calidad, icono, lineas, pie, ancha)` SOLO con datos del guion;
  `web=URL` (captura 1920x1080, oculta avisos de cookies sin aceptarlos); `img=ruta|URL` con marco dorado y `titulo` debajo.
  Centro `size` .56-.62 (el objeto es el protagonista); a un lado `x≈.72, size .40-.50` (más chico no se lee: < 30 px de letra).
  Si el clip de debajo trae su propio tooltip grande, tarjeta al centro + FX `oscurecer` en el mismo rango. Una lista que
  crece (p. ej. los 11 conceptos) = varias tarjetas seguidas con `anim="fade"`.
  Íconos: nombres de Wowhead (`wow.zamimg.com/images/wow/icons/large/<n>.jpg`, comprobar con HEAD). warcraft.wiki.gg BLOQUEA
  scripts (403 «Blocked»): para jefes/PNJ usar el tooltip de PNJ de Wowhead.
- **Motion graphics** (`nucleo/mg_wow.py`, por código; sustituye a Remotion): `filas` (casillas que se llenan: 3/5/10),
  `grupos` (19 libros = 9 + 9 + «?») y `contadores` (119 pergaminos, 12 reinicios + remate verde). FX `mg` con `marcas`
  = anclas de la voz; `y=.76`. Cero cifras inventadas.
- **Patrocinio Overgear** (corregido por el usuario el 13-oct-2026): narración propia en el guion (texto aprobado por el
  usuario) **y el código también con nuestra voz** (frase propia «Usa el código CRONICAS10 y te llevas un diez por ciento de
  descuento.»). Del creativo (33,0-39,97 s) se usa **solo la imagen**, nunca su audio: el cambio de voz se notaba. Va como
  FX `video` (`desde=33.0`, `de=("scene-0NN", -6.97)`, `a="scene-0NN"`) con `FUNDIDO` 0 en ese beat y `PISTAS = []`;
  el `"post"` de la escena `overgear` estira la escena para que la imagen del código entre con «CRONICAS10» y acabe en el
  puesto siguiente. Assets de `D:\Cronicas de Warcraft\Overgear\` copiados a
  `medios/_overgear/` (pantalla verde → `croma=True`); captura de overgear.com/games/wow como medio de un beat (el brief la exige).
  **FONDO DE MARCA SIEMPRE (Alice 29-oct; el usuario 1-nov-2026: «es algo que quieren siempre»):** en TODO video con
  Overgear, `medios/_overgear/background/Background.mp4` (degradado morado con partículas) a cuadro entero, en bucle, DEBAJO
  de reseñas, packshot y código: FX `video` `nombre="og fondo marca"`, `de=` la frase de las reseñas, `a=` el mismo final que
  «og CODIGO», puesto ANTES que los demás «og …» en la lista. Las tarjetas de coaching y de los pros siguen sobre gameplay;
  nunca gameplay detrás del logo, reseñas, packshot ni código. Ejemplo: `videos/wow_primera_semana/efectos.py`.
  **Además:** «incluye promoción pagada» marcado (lo hace `yt subir`/`aplicar`) y en la descripción el enlace por
  integración que mande Alice (`overgear.s.gy/CRONICAS/N`), no el general.
- **Cambiar la voz con los clips ya bajados**: `voz` → `seleccionar` → `tiempo` → **`reajustar`** (mueve los cortes de
  beats.json a los tiempos nuevos SIN renumerar; base: `timeline_beats.json`, que `beats` guarda) → `fx`. NUNCA `beats` de
  nuevo (renumeraría los clips). Los efectos se anclan a palabras y se mueven solos.
  Los clips se bajan con solo 0,3 s de margen: si la voz nueva crece, casi TODOS los beats quedan cortos → `bajar <ids> --rehacer -j 2`
  con la misma url/desde (antes, sincroniza `busquedas.json` con `fuentes.json`: los beats bajados con `--url` a mano no quedan en
  busquedas) y revisa el FINAL de cada clip (negro/menú en el tramo nuevo). Lyria: `armar` solo estira ±12 %; si la duración cambia
  más, respalda los tramos y `lyria_tramos.py generar` los pide a la medida (~35 s cada uno). `fx` rehace ya los tramos del
  Montaje cuyos clips cambiaron (antes la firma no miraba `medios/`). Caso: banjo_tooie con voz Hope, 19-oct-2026.
- **Pantalla final**: `final` anexa el clip de salida del canal («Gracias por ver / Video anterior / Recomendado», 20,6 s,
  con su audio) de `canales/<alias>.json` → `pantalla_final` (`E:\FabricaAnimaciones\pantallas_finales\`). Los elementos
  de la pantalla final (video anterior, recomendado) se colocan en YouTube Studio sobre esos últimos 20 s.
  Los clips sustituidos van a `medios/_respaldo/` y su crédito a `fuentes.json` → `_reemplazados` (con `bajar --rehacer`,
  desde el 14-oct-2026, también; antes se borraban).
- Revisión: la hoja `fx` caza también clips malos que se colaron en `medios` (wow_clases_ocultas: un tramo de RuneScape
  dentro de un video «WoW Forever» y un rótulo «Hellfire Peninsula» de otro canal → `bajar N --rehacer --q "..."`).

## Música, render y miniatura (primer cierre: `wow_clases_ocultas`, 13-oct-2026)
- **MÚSICA = BANDA SONORA OFICIAL DEL JUEGO (el usuario, 23-oct-2026; Warcraft, Tamriel, Runa Caída y Crónicas del gaming): nada de
  Lyria.** Una pista por puesto elegida por lo que cuenta (tema del jefe/personaje del que se habla, la zona, el tema principal en gancho y
  cierre), de los canales oficiales «<compositor> - Topic» (Elden Ring: Yuka Kitamura, Shoi Miyazawa, Tai Tomisawa, Tsukasa Saitoh),
  `yt-dlp -x --audio-format wav` a `audio/ost/`, cada tramo igualado a la misma sonoridad, fundidos cruzados de 2 s y escrito en
  `audio/musica.wav` (lo que lee `mezcla`; ducking bajo la voz como siempre). Primer uso: `er_malenia_atrocidades` (lista en su ESTADO).
  **OST SIN CANTO bajo la voz (el usuario, 12-nov-2026: en `tes_builds_rotas` «pusiste música cantada» en el puesto 6 = Age of
  Oppression, coro entero):** antes de `armar_musica_ost.py`, `python nucleo/ost_canto.py <v>` (Demucs mide la voz humana de cada
  pista en ventanas de 5 s → `audio/ost/_canto.json`) y ninguna sección usa un tramo con canto (Skyrim: Age of Oppression entera,
  Ancient Stones 65 s y 115-205 s, Solitude 30-45 s). Solo si la voz NOMBRA la canción, con la voz callada.
  **Pantallas finales de youtubers en los clips (12-nov-2026, el 4:10 de la misma v2: «THANKS FOR WATCHING / SUBSCRIBE FOR MORE»):**
  la hoja de medios no ve el último segundo → `_ultimos.py` (primer y último cuadro de CADA clip, `videos/tes_builds_rotas/`) y se
  rehace todo clip con logo, cuenta atrás, texto del youtuber o fundido a negro.
  **Tarjetas A MITAD del clip (12-nov-2026, el 2:07 de la v3: tarjeta blanca a pantalla completa «#8 Skeleton Dinner Party /
  Top 10 Slo-Mo Bow Kills»; y en el 16:10 un recorte vertical sobre negro):** los videos «Top 10», «ranking», «compilation» y
  «best of» meten una tarjeta de título ENTRE puesto y puesto, y `_ultimos.py` no la ve. → `_tarjetas.py` (`videos/tes_builds_rotas/`)
  barre CADA clip entero a 3 cuadros/s (blanco dominante, fondo plano de un color, negro puro con texto o con un recorte) y hace
  hoja de los sospechosos; mirarla antes del render. Mejor aún: no tomar clips de compilaciones «Top N» (`evitar_canales` en cuanto
  salga una) y preferir gameplay continuo.
  Lo de abajo sobre Lyria queda para videos viejos. Riesgo: Content ID del OST (reclamo de monetización): anotarlo si llega. **Reclamos vistos:** Viva Piñata «Oven-Fresh Day» (TEOSTO_TONO_STEF_CS, `rare_auge_caida`, 28-oct): no usar la OST de Viva Piñata. Si llega un reclamo antes de publicar: cambiar la pista en `armar_musica_ost.py` → `mezcla` → `final` (solo audio, la imagen se copia) → resubir al mismo hueco y borrar el viejo.
- **Lyria**: `LYRIA` con `tramos` (cada uno <= 175 s) y `fab.py <v> musica` llama a `lyria_tramos.py`. En `estilo` NO pongas el
  nombre del juego («in the style of World of Warcraft»): el filtro rechaza nombres propios. Usa «classic high-fantasy MMORPG soundtrack».
- **Música del patrocinio (el usuario, 13-oct-2026): durante el anuncio de Overgear suena la «musica promo» del canal**
  (`D:\Cronicas de Warcraft\musica promo.mp3`, copiada a `medios/_overgear/musica_promo.mp3`), no la Lyria:
  `LYRIA["reemplazos"] = {"overgear": dict(archivo=..., desde=0.3, db=0, cruce=1.5)}`. `lyria_tramos.armar` la iguala al RMS de
  la Lyria de ese tramo (la mezcla no cambia) con fundidos cruzados de 1,5 s en los bordes de la escena.
- Applio: una frase corta suelta dentro de la línea («Después mostraba once conceptos.») también cambia de idioma, aunque la
  línea completa sea larga: unir con coma en UNA frase.
- **`video --hasta N` no funciona con el motor secuencia** (lo ignora y renderiza todo). Por suerte es rápido (~7,5 min para 11:39),
  así que la vista previa se corta del MASTER: `ffmpeg -i salida/<v>_MASTER.mp4 -t 60 -c copy salida/vista_previa_60s.mp4`.
- **Barras negras dentro del clip** (4:3 o letterbox de origen): la descarga ya escala a 16:9, así que las barras quedan
  incrustadas. Se arreglan con `SECUENCIA["recorte_por"] = {"scene-001": 0.05, "scene-023": 0.13}` (fracción por lado) sin rebajar.
- **Revisión del MASTER**: un cuadro cada 6 s en hojas 8x6 (3 hojas para 12 min). Cazó lo que no vieron las hojas de medios:
  barras en el clip del gancho y un mod con cara humana realista en un video de hardcore («close calls»).
  **Y además `ffmpeg -i MASTER -vf blackdetect=d=0.15:pix_th=0.06 -an -f null -`** (18-oct-2026, `wow_curiosidades_reinos_este`):
  los videos de origen traen cortes y fundidos a negro, mapas con media pantalla negra y RECTÁNGULOS negros que tapan algo;
  las hojas de medios (un cuadro a mitad del clip) no los ven. Hubo 4 negros + 2 rectángulos + 2 letterbox en 31 min: se
  arreglan con `bajar N --rehacer --q "..."` (mirar 6 cuadros del clip nuevo y pasarle blackdetect) o `recorte_por`.
  `video --rehacer` no sirve en este motor: se vuelve a renderizar todo (~29 min para 31 min).
- **Miniatura (el usuario, 13-oct-2026): Flow COMBINANDO ingredientes REALES del juego**, nunca una imagen inventada: cuadros de
  `medios/` (pantalla de creación de personaje, tooltip real, personaje, fondo) subidos como ingredientes con
  `python C:\googleimagenes\scripts\flow_thumb.py "<prompt>" --ingredientes a.jpg,b.jpg --variantes 2 --exacto` (Chrome con
  perfil `%LOCALAPPDATA%\ChromeFlowProfile` en el puerto 9222; 0 tokens de capturas). El prompt dice «image 1 as the base, keep
  the real interface faithful, do not redraw» y lo que se añade. Luego, con PIL, el logo real de Forever abajo a la izquierda. Receta y
  prompt: `videos/wow_clases_ocultas/prompt_miniatura.md`.

## Lecciones de `wow_pistas_futuro` (13-oct-2026)
- **Búsquedas de un animal/objeto suelto traen basura**: «WoW shark» devolvió *Baby Shark* (Pinkfong) y «Deadwind Pass
  Karazhan» una cinemática hecha con IA. `evitar_palabras` ya filtra «ai cine/ai movie/ai generated/pinkfong/baby shark/
  nursery/infantiles», pero la hoja `medios` sigue siendo obligatoria: 25 de 77 clips se rehicieron tras mirarla (webcams de
  streamer pequeñas que el filtro Haar no caza, logos de otros canales, una pantalla de Wowhead).
- **Lo de la beta con nombre propio = `{"url", "desde"}`** de un video buscado antes con
  `yt-dlp --flat-playlist "ytsearch5:WoW Forever Gilneas"`: salió limpio en Gilneas, Grim Batol y Cavernas del Tiempo. Si el
  video tiene webcam fija, usa otro creador (Kaghoegaming la tenía en los 3 tramos).
- **Clip 4:3 con barras laterales** (Warcraft I, pillarbox): `recorte_por` 0.13 lo llena. Lo cazó la hoja del MASTER, no la de medios.
- **Subtítulos del juego (30-nov-2026, `fo_yermo_capital`)**: `CAMARA` de efectos.py solo mueve imágenes fijas y NO recorta clips (el
  1.er MASTER salió con todos los subtítulos). Usa `recorte_por` = `(0, 0, 0, 1 − (y_min − 10)/H)` con el `y_min` del texto en
  `previews/texto_clips_cajas.json` (desde el 4-dic lo calcula `texto_clips.py`: `previews/texto_clips_recorte.json`), **con 10 px de margen**: sin él asoma el nombre de quien habla en FO4 (y≈400 de 540). En el mismo
  beat, suma arriba la franja negra de origen (0.085) y a un lado los avisos de misión de FO3 (075: izq. 0.3). Comprueba en el MASTER
  con una hoja de 3 cuadros por beat recortado; con `segmentos/` vacío, `video --rehacer` rehace el video entero (~20 min).
- **`img=` local en APOYOS**: ahora se incrusta como data URI (`nucleo/apoyos.py`); antes `file://` salía en blanco. Usa
  ruta absoluta con `/` (en `r"C:\...\videos"` el `\v` no se escapa si se edita con sed).
- `bajar` se cayó una vez con `WinError 32` (clip abierto por el Montaje del panel): repetir `bajar` completa lo que falte.

## Crónicas de Tamriel con este motor (primer video `tes_misiones_daedricas`, 13/14-oct-2026)
- **Desde el 2-nov-2026 la voz es JOHNNY de ElevenLabs, el original de `Sarcastica.mp3`** (la VOZ de la plantilla; `docs/voz.md`
  § «Warcraft y Tamriel = JOHNNY»). Hasta entonces:
- **Misma fórmula que Warcraft, voz Chatterbox `Sarcastica.mp3`** (`VOZ = dict(referencia=".../Sarcastica.mp3", idioma="es",
  exaggeration=.6, cfg_weight=.35, temperature=.75)`), `FONETICA` para los nombres (Boethiah → Boétia, Hircine → Írsin,
  Skyrim → Eskáirim…), `sufijo="Skyrim"`, sin patrocinio. Guion con la «gema» (memoria de googleimagenes).
- **Voz:** 4 tomas × 82 frases iba a ~2,4 h (≈ 2,3 tomas/min): usar `voz --seeds 1 2` y una ronda `--seeds 3 4 --solo` para
  las que fallen. Whisper escribe distinto los nombres daédricos (Boecia, Ircine, Falcreaz, «Harvalgruf», Berulus) →
  `CER_MAX_POR_FRASE` 0,03-0,045 tras leer cada transcripción; frases > 10 s que hablan hasta el final → `TAIL_MAX_POR_FRASE` .46.
- **Motion graphics por código `nucleo/mg_tes.py`** (interfaz de Skyrim: humo negro difuminado, separadores hueso con
  rombo, Bahnschrift Condensed en mayúsculas espaciadas, rojo sangre): `mision` (aviso «Misión iniciada», uno por puesto),
  `objeto` (ficha del inventario con las cifras en *negrita*; sustituye a los tooltips de Wowhead), `rejilla` (2 de 100),
  `traiciones` (siluetas que caen y contador), `reloj` (anillo que se vacía), `contadores`. Fichas a `x=.76, y=.30`, 780 px.
- **Clips malos que cazó la hoja** (35 de 76 en tres rondas): inventarios/menús, mapa, pantalla negra, estatua real
  desempaquetada, comentario de YouTube con cara, marcas de agua (BLUxCHEESE «Tweakedculture1», TIMENG, Bandicam,
  NCHOANTHOMZ), arte de ESO, rótulos grandes de otro canal («THE QUEST»). `evitar_canales` para los reincidentes.
  En `--q` NO uses apóstrofos («Haemar's Shame» tumbó la descarga): «Haemars Shame».
- **`bajar --rehacer` ya no borra el clip viejo** (14-oct): lo mueve a `medios/_respaldo/` y lo devuelve si la descarga
  nueva falla. Antes, un HTTP 429 / «Sign in to confirm you're not a bot» de YouTube (tras ~150 descargas en la sesión)
  dejó 4 beats sin clip. Ante un 429: esperar 30-60 min; no insistir.
- **Miniatura de Tamriel = estilo PROPIO del canal** (no el de Warcraft): ver `videos/tes_misiones_daedricas/prompt_miniatura.md`.
  **El personaje debe verse como el PNJ REAL del juego (render 3D de la imagen de la wiki), no como ilustración pintada**
  (el usuario, 23-oct-2026, `tes_cosas_inutiles`: eligió la versión con Nazeem «real» sobre la pintada). En el prompt: «keep the
  man from image 2 exactly as the in-game 3D character render, not painted».
- **Lecciones de `tes_exploits_rotos` (17-oct-2026):**
  - **FONÉTICA: `"Skyrim": "Escairim"`** (el usuario, 23-oct-2026, `tes_cosas_inutiles`: «dice mal Skyrim, ponlo como escairim»;
    sustituye a «Eskaai rim» del 17-oct). Si en alguna frase Whisper oye «Skirim», reescribir esa frase, no volver a la grafía vieja.
  - **PEGATINAS (el usuario, 17-oct-2026: «cuando hables de objetos, ropa o personajes busca una imagen de esa cosa y ponla como pegatina
    con animación»)**: `mg_tes.pegatina(ruta, titulo, tam)` — imagen REAL recortada con borde blanco y sombra (las fotos opacas, p. ej.
    retratos de PNJ, salen como tarjeta redondeada), entra con rebote y giro, se balancea y flota; píldora negra con el nombre. Helper
    `peg(en, slug, titulo)` en `videos/tes_exploits_rotos/efectos.py`, abajo a la izquierda (`x=.17, y=.64`) para no chocar con las fichas
    (arriba a la derecha) ni con los avisos; varias seguidas en fila (`x` .12/.29/.46/.63) cuando la voz enumera. ~26 en 10,5 min.
    Imágenes de la wiki de Fandom: `elderscrolls.fandom.com/api.php?action=query&prop=pageimages&pithumbsize=600&titles=Bucket (Skyrim)`
    (renders con fondo transparente); pociones/venenos: `prop=images` de «Potions (Skyrim)» y `prop=imageinfo&iiprop=url` del archivo
    (los títulos de efecto, «Fortify Restoration», traen el ÍCONO del efecto, no el frasco). Reabrir y guardar como PNG RGBA con PIL.
  - **Búsquedas con «exploit/glitch/potion/enchanting» = MENÚS** (37 de 74 clips rechazados en la 1.ª hoja, 49 en total): usar
    «no commentary», «walk», «4k» y, para alquimia/encantamiento, escanear UN video limpio a 360p (hoja cada 10 s) y fijar `--url --desde`.
    Canales a evitar: The Glitch Report (rótulo «Flying»), Swezz Cheese (marco de transmisión PS4), Barrett Knives (forja real).
  - **El bloqueo «Sign in to confirm you're not a bot» llega a ~130 descargas** y vuelve a los pocos clips si se insiste: reintentar cada 5 min
    en segundo plano y mientras tanto avanzar miniatura/mezcla/metadatos.
  - Tras `reajustar`, los beats que crecen > 0,3 s se vuelven a bajar con la misma url/desde: el mismo segundo puede caer ahora en un menú
    (scene-021): MIRA también esos.
  - Barras negras de origen medidas por código (media de columnas/filas < 12) → `recorte_por` para 8 clips sin mirarlos uno a uno.
- **Lecciones de `tes_misiones_nunca` (19/20-oct-2026, 120 beats, 17:30):**
  - **MG nuevos con RETRATOS REALES dentro del humo** (`mg_tes`, helper `_retrato`: cabeza y torso de la imagen de la wiki, sube la luz
    de las fotos oscuras, los objetos con fondo transparente van enteros por su contorno): `rehenes` (la cabaña de Astrid: quien está
    sobre el armario arriba en rojo, «?» rojos sobre los 3 atados, aspa al que matas; vuelve en el n.º 2 con Astrid tachada),
    `sospechosos` (tablero con hilo rojo amuleto → Wuunferth, sello ARRESTADO, el hilo se corta y pasa a INOCENTE, hilo nuevo a
    Calixto con sello EL CARNICERO), `cadena` (boda → Emperador → sopa → doble → traición → santuario: eslabones en serpiente, el
    último se rompe y la casilla arde) y `balanza` (3 000 monedas contra Shadowmere, 20 000, maestros, armadura, Cicero; cada cosa cae al
    plato y lo inclina). Un MG largo puede repartirse en 2 apariciones (cadena: p4_7 con 2 pasos y p3_2-p3_6 con el resto) para no
    tapar el aviso del puesto siguiente ni quedarse quieto > 2 s.
  - **`mg_tes.objeto`: lo pegado a una negrita («*10*.») contaba como dos palabras y la última línea perdía el final** (arreglado
    20-oct). Probar siempre las fichas en `fx hoja`.
  - **La hoja de `medios` (1 cuadro a mitad del clip) no basta: la de `fx hoja` cazó 7 clips más** (mapa, inventario, menú de pociones,
    subtítulos enormes de otro canal «Head to Movarth's…» / «Quickly loot her…», marca «Spoiler Alert Theater», final en negro).
    Hoja propia de 2 cuadros por clip (1 s y 6 s) + `blackdetect` para revisar solo los rehechos.
  - Búsquedas: 33 de 120 rechazados en la primera hoja y 4 pasadas más; las guías de misión de Skyrim traen menús y mapas, y los
    videos de lore traen fan-art, *Legends* (cartas), Minecraft o UE5. Para nombres de misión, fijar `{url, desde}` de un video
    «no commentary» ya visto bueno. **Un `{url}` en busquedas.json gana a `--q`**: cambiar la entrada antes de buscar otra cosa.
  - Imágenes de la wiki: `pageimages` a veces trae otra cosa (Stones of Barenziah = un cofre, Gaius Maro = el hijo y no el comandante,
    Shiv = un PNJ): MIRAR el mosaico y buscar el archivo con `list=allimages&aiprefix=` (`Commander_Maro.png`, `Delphine_Riverwood.png`).
  - **Revisión del MASTER (21-oct): las hojas de medios y de `fx hoja` dejaron pasar 10 clips** que cazaron las hojas cada 6 s + el
    barrido: rótulo de otro canal sobre un mapa («13. SUNDERSTONE GORGE»), logo «KEIZAAL ONLINE» (mod multijugador), menú de
    inventario, subtítulos grandes en inglés de un youtuber, icono de streamer, marca «msi», negro de 0,7 s dentro del clip y dos
    quietos > 2 s (un mapa y un clip `{url}` más corto que su beat). **Rehacerlos con `--q «… 4k no commentary»` falló en 6 de 10**
    (Solstheim por ruina dwemer, Gabriella por Ventalia, una casa por un barco): lo que funcionó fue bajar a 360p la guía de la misión,
    hoja cada 6-11 s y `--url --desde` (5 de 5 a la primera). Guías limpias, sin mods: **LiveAfterLaundry** («Quest Guide»),
    **ScorbasGaming** (walkthrough por partes), **Shadow Rose** (no commentary). Evitar: Saika (personaje con mods + «INSCREVA-SE»),
    Max Modded, Ero-sama (marca), OrcCorp (logo «msi»; se quitó con `recorte_por` 0,09), canales de Keizaal Online.
  - Logo pequeño en una esquina: medirlo en un recorte a tamaño real y poner `recorte_por` = su distancia al borde + 1 %.
  - `ffmpeg -ss 3 -i MASTER -vf fps=1/6,…,tile=8x6` se saltó un tramo entero (867-1023 s) sin avisar: comprueba que las etiquetas
    de la última hoja lleguen al final del video; si hay hueco, saca ese tramo aparte.
  - `bajar --rehacer` truena con `PermissionError` si el 🎞 Montaje del panel tiene abierto el clip: reintentar basta.
- **Lecciones de `tes_cosas_inutiles` (23-oct-2026, 115 beats, 16:35, todo en 1 sesión):**
  - **6 MG nuevos en `mg_tes`** (cada uno para su idea, con retratos reales): `agenda` (reloj de 24 h con sectores por tramo del
    día y medallón del PNJ al centro; remate «Horas de trabajo: 0»), `lena` (troncos que se apilan y contador que se dispara hasta
    el precio de la casa, barra que se llena), `salud` (barras de salud rojas: 5 contra 25 y cinco bollos que igualan la poción),
    `receta` (ingredientes que entran uno por palabra y se funden en el resultado), `trato` (bifurcación del trato daédrico: camino
    A se apaga, camino B con aspa, datos y sello; en dos apariciones) y `compraventa` (línea de tiempo con +2 000/-4 000 y
    «TU BALANCE» que corre). Hojas de prueba con un script propio antes de `fx` (cuadros a varios dt sobre fondo gris).
  - **Clips: 30 + 13 + 4 + 2 rehechos en las hojas y 5 + 3 más en `fx hoja` y el MASTER.** Lo nuevo que ensucia: videos de COCINA
    con personas reales («sweetroll», «cooking»), un mando de Xbox real, teclado real, Elden Ring («mounted combat … vs Elden Ring»),
    «Unbreakable»/perks a pantalla completa, rótulos de listas de otros canales («#8 FRENZY RUNE», «Instant Kill again!!»),
    chat de stream a un lado, letreros de mods («JK's Dragonsreach», «BANDICAM» → `recorte_por`). Lo limpio: **Loopy Longplays**
    (longplays no commentary por facción), Kasaru (Gremio de Ladrones), Otaku Gamboa, guías de UESP-estilo sin rótulos.
  - Música: Lyria API sin saldo (402) → biblioteca de OTROS canales + OST original de Skyrim (el usuario lo autorizó); la OST se
    acredita en la descripción (Jeremy Soule / Bethesda) y puede traer Content ID. No catalogar esos tramos como Lyria.
- **Lecciones de `tes_armas_poderosas` (23-oct-2026, 113 beats, 16:33, todo en 1 sesión; tema elegido por Claude):**
  - **4 MG nuevos en `mg_tes`**: `ruleta` (rueda del Wabbajack que gira y frena en cada marca; giros seguidos se acortan solos para
    no pisarse; lista de resultados al lado), `niveles` (escalera del arma nivelada; `notas` enmarcan la trampa: «No se mejora en la
    forja», «Promete 30, hace 20»), `golpes` (¿cuántos golpes para tumbar a X? en dos fases: la barra de salud se vacía y el contador
    corre; en la fase B la mejor fila se pone en oro) y `barras` (barras comparadas + líneas de referencia punteadas, p. ej. la salud
    de los dragones). `_icono` tumba en horizontal las armas largas con fondo transparente (si no, quedan como astillas).
  - **Anclas y marcas = primera aparición en TODO el video**: «La Desgarradora gélida» (marca de un MG del n.º 1) casó con el aviso
    del n.º 3 y la barra salió antes de tiempo; «tiene un error» casó con «tiene un error precioso» de otro puesto. Usa un trozo que
    solo exista en esa frase. Revisar SIEMPRE en `fx hoja` que cada ficha sale en su puesto.
  - **Búsquedas «… no HUD»** (no HUD sword fight / dungeon / shout / ward spell…) salieron limpias 13 de 14 a la primera; «no
    commentary» seguía trayendo menús de forja, inventario, diario y árbol de ventajas. 56 de 113 clips rehechos en 5 vueltas. Canales a
    evitar añadidos: Spoiler Alert Theater, PIXEL STORYZ, Syzleaf, RGR29 (marcas de agua); contadores de FPS/GPU en una esquina →
    `recorte_por` .04-.09. Hoja propia de 2 cuadros por clip (1 s y 6 s, `videos/tes_armas_poderosas/_hoja_clips.py`) antes de `fx hoja`;
    los beats de más de 10 s, mirar también el final (uno acababa en el menú de la forja a los 12 s).
  - **Arreglar un tramo sin re-renderizar 20 min**: `video --tramo a-b` (sale `salida/tramo_a_b.mp4`) y empalmarlo por número de cuadro
    en `video_sin_audio.mp4` (trim start_frame/end_frame + concat, 30 fps) y repetir `final`. NO empalmar sobre el MASTER: el concat
    pierde la pantalla final. Si `final` truena con PermissionError, el panel tiene abierto el MASTER: renombrar el `.tmp.mp4` y repetir.
  - Rigor del MASTER con `_rigor.py` (un `-ss` por cuadro cada 6 s, hojas 8×6 con la hora + blackdetect/freezedetect): cazó 10 clips más.
  - **Render cortado a mitad (27-oct-2026, `wow_100_curiosidades_tbc_wotlk`, E: USB desconectado al 56 %)**: el `video_sin_audio.mp4`
    a medias SÍ se lee (ffmpeg cierra el archivo al morir el pipe). No empezar de cero: (1) keyframe cercano al final del parcial
    (`ffprobe -skip_frame nokey -show_entries frame=pts_time -read_intervals 1650%1723`), (2) `video --tramo <kf+0,001>-<total>`,
    (3) parcial recortado POR CUADROS (`-map 0:v -frames:v <kf×30> -c copy`; con `-t` salen 2 cuadros de más por los B-frames y la
    imagen se desfasa del audio) + concat demuxer `-c copy`, (4) comprobar nb_read_packets = round(total×30) y PSNR de la unión
    contra el parcial (inf antes del corte, ~50 dB después), (5) `final`. Y antes de un render largo, `medios/` en C: (un clip ilegible
    en E: lo tumba; leyendo de C: el render fue ~3× más rápido: 23 min en 19 min).
- **Lecciones de `tes_cosas_nunca` (27-oct-2026, «Las 20 cosas que NUNCA…», 19:13, todo en una sesión):**
  - **Siglas en la voz**: Chatterbox lee «PNJ» como «puenche/pungo» (4 frases fallidas): escribir «personajes» en el guion (o
    FONETICA) y en el ancla de efectos. Nombres que Whisper escribe distinto (Boethiah→boecia, Sanguine→Sangin, Aranea→Arania):
    `CER_MAX_POR_FRASE` tras leer la transcripción; frases largas con CER 0 que acaban hablando: `TAIL_MAX_POR_FRASE` 0,55.
  - **4 MG nuevos en `mg_tes`**: `plazo` (barra de horas con avisos y curas: Lydia 72 h, Sanguinare Vampiris), `paciencia` (golpes
    que perdona hasta «hostil»), `escalado` (tu nivel contra el mundo, hitos de dragones), `reinicio` (cofre que se vacía, casa
    segura). Un MG de lista que tape > 30 s el gameplay es demasiado: cortarlo por la frase clave (escalado 42 s → 28 s).
  - **Clips**: 45 de 132 rehechos. Nuevos tipos a cazar en la hoja: animación/cartoon de fans («Skyrim chicken», «Skyrim Schmyrim»),
    gente real (sketch «Lydia carrying», forja real «Make N' Create», maquetas «Book Nook»), otro juego (Uncharted 4 con «jail
    cell»), pantallas de carga INVENTADAS por fans («Sarcastic Loading Screens»), collages blancos, temporizador de speedrun y
    clips más cortos que el beat (5,9 s para 9,3 s: cuadro negro en la hoja). `bajar N --rehacer --q "…"` dirigido los arregla.
  - **Sonido original**: 4 de 15 beats con `ambiente_por` traían narrador/streamer (`_sonido_original.py habla`): quitarlos antes
    de `armar_musica_ost.py` + `ambiente`. El de Uthgerd («Who taught you to fight…») es diálogo del juego: se queda.
  - **Programar**: `ciclo_dias` 3 (panel) y `separacion_min_horas` 96 chocan; `canales` dio el lun 02-11 pero `yt subir` lo
    detiene (72 h tras armas): se programó en el primer hueco con 96 h (mar 03-11 12:08 CDMX), sin `--forzar`.
- **Lecciones de `tes_misiones_imperdibles` (28/29-oct-2026, «Las 25 misiones que NUNCA debes saltarte», 22:55 de voz, 160 beats):**
  - **Investigación con 3 subagentes en paralelo** (8-9 misiones cada uno, fichas UESP + nombres es-ES + búsquedas de YouTube): 25
    misiones verificadas en ~30 min sin gastar contexto. Pedirles que avisen de lo que no casa (dieron con 2 errores del brief:
    «The Lost Expedition» es en Nchuand-Zel, no Alftand; Ildari es de «Old Friends», no de «The Gardener of Men»).
  - **3 MG nuevos en `mg_tes`**: `inversion` (pilas de monedas pago a pago + «INVERTIDO» + carta-sello + el que despierta en rojo:
    Ralis/Ahzidal), `versiones` (dos testimonios con «PRUEBAS: 0» y sello «SIN PRUEBAS»: Saadia/alik'r) y `fragmentos` (objeto que
    se parte entre sus portadores, vuelve y los tacha: Gauldur, en 2 apariciones alrededor del mapa). `_icono` TUMBA los objetos
    largos (un amuleto salía como astilla): para joyas, `_libre` (contorno sin giro). El sello no va sobre un retrato: abajo al centro.
  - **Clips: ~100 de 160 rehechos en 5 vueltas** (el peor ratio hasta ahora: misiones con nombre propio = guías con menús). Nuevos
    sucios: subtítulos en ruso, rótulo «MODDED», créditos de Patreon, «Added Actors» de un mod, cara de cartoon encima, «Tiny Tower
    - Playerhome», mods con ropa mínima. La hoja de 2 cuadros (1 s y 6 s) NO ve el final de los beats largos: `fx hoja` cazó 6 más
    con menú o negro a mitad. Lo que salvó la última vuelta: `{url, desde}` de un video ya limpio del mismo video (otro segundo).
  - **`ambiente_por` + `+ba` = clips cortos** (11 de 18 beats con sonido salieron de 1,2-8 s para beats de 7-11 s): rebajarlos SIN
    audio con la misma url/desde y dejar el sonido solo donde bajó entero (4 beats). `_chequeo_clips.py` (ffprobe: clip < beat)
    los caza en 1 s; `_hoja_clips.py` necesita `-pix_fmt yuvj420p -strict -1` para los clips con audio (si no, cuadro negro falso).
  - **C: se llenó a mitad de `bajar`** (otra sesión; 12 GB → 0,06): 4 clips truncados e ilegibles. Con E: sin errores en 12 h, se
    pasaron medios/audio/voz/previews/salida/segmentos/sfx a E: con junctions (`Move-Item` + `New-Item -ItemType Junction`).
  - Miniatura Flow a la primera (Sheogorath + Wabbajack + queso sobre la composición de la ganadora): `prompt_miniatura.md`.
  - **`final` BORRA `salida/video_sin_audio.mp4`** (y este motor no deja `segmentos/`): si el blackdetect del MASTER pide arreglos,
    no hay sobre qué empalmar. **Corre `final` SIEMPRE con `FAB_CONSERVAR=1`** y empalma los tramos sobre `video_sin_audio.mp4`
    (luego `final` otra vez). NO uses `videos/tes_misiones_imperdibles/_empalme.py` sobre el MASTER: el trim por cuadros SE COMIÓ
    LA IMAGEN DE LA PANTALLA FINAL (la imagen acabó en 1374,6 s y solo quedó su audio; el usuario lo vio, 29-oct) — comprueba
    siempre con ffprobe que la duración del stream de VIDEO del MASTER incluya la pantalla final. Aquí: 3 negros de 1-2,3 s al final/inicio de clips
    (013, 018, 065) que ni la hoja de clips ni `fx hoja` vieron; rehechos con la misma url y `desde` + 40 s.

- **Lecciones de `tes_secretos_40` (30-oct-2026, «Los 40 SECRETOS», 17:22 de voz, 121 beats):**
  - **Ritmo real de `Sarcastica`: 2,6-2,7 palabras/s.** 18 min ≈ 2 700 palabras; 40 puestos ≈ 60 palabras cada uno. El primer guion salió de 3 483 (21:40): contar palabras ANTES de la voz.
  - La voz fue mucho más rápida de lo calculado (292 tomas en ~45 min con la GPU libre).
  - **4 MG nuevos en `mg_tes`**: `nombre` (un nombre que se parte y confiesa su significado), `cordura` (diario que se desquicia, barra sin cifras y sello), `informe` (expediente con barras negras que se retiran en cada marca, sello) y `aguante` (barra al mínimo, ataques y cuenta atrás).
  - **Anclas: «Número treinta» casa con «Número treinta y ocho»**: el aviso del 30 salió en el 38. Usa un trozo que no sea prefijo de otro número.
  - **Clips: 44 + 11 + 5 + 3 rehechos.** Lo que cerró las últimas vueltas fue `{url, desde}` de un longplay limpio (Loopy Longplays `JV3tKszygTU`); aun así caen menús de forja, inventario y libros: mirar el rehecho. `fx hoja` se genera antes de los últimos rehechos: esos no salen en ella.
  - **YouTube limita la descripción a 5 000 BYTES**: 4 962 caracteres con acentos dan `invalidDescription`. Quédate en ~4 600.
  - **Banco de SFX reales en `nucleo/datos/sfx_juego/skyrim/`** (`_bajar.py`: misión, subir de nivel, lugar descubierto, monedas), en ~16 momentos clave y no en cada puesto, para no repetir.
  - **Flow pide aceptar «Rights to use this image» al pegar ingredientes en un proyecto nuevo: se acepta SIEMPRE con «I agree», sin preguntar (el usuario, 31-oct-2026: «siempre acepta eso de flow»; autorización permanente para todos los canales).** Solo cubre ese aviso: cualquier otra condición, política, cuenta o permiso nuevo de Flow se le sigue preguntando al usuario.
  - Disco: con E: dañado, `nuevo` igual crea junctions a E:; quitarlas al crear el video (`rmdir` y carpeta real en C:).

### Lecciones de `tes_dwemer_desaparicion` (4-nov-2026, 191 beats, 27:43, siete voces ronda 2)
- **«Voz total» de `seleccionar` MIENTE si hay frases en `voz/regenerar.json`:** solo suma las tomas válidas. Con ElevenLabs y nombres de lore,
  Whisper rechazó 67 tomas buenas («Gellivor», «Vivek», «arroba…») y la voz parecía de 18:00 cuando medía 25:40; se amplió el guion para
  nada (48 frases, 1 300 créditos tirados). ANTES de juzgar la duración: abrir `regenerar.json`, leer la hipótesis de cada toma en
  `voz/eval.json` y poner `CER_MAX_POR_FRASE` (cer + 0,004) y `TAIL_MAX_POR_FRASE` (con ElevenLabs `tail_ratio` > 1 no es error) en guion.py.
- **Anclas: el motor toma la PRIMERA aparición, sin mayúsculas ni tildes.** «Leído de una nota» casó con «Lo has leído de una nota» de
  otra escena y la papeleta de votación duró 0,03 s; «Alftand, al suroeste de Hibernalia» casó con la lista de entradas de Blackreach.
  Antes de `fx hoja`, buscar con un script las anclas que casan > 1 vez, las marcas que caen antes de `de` y los FX de < 1 s; arreglar con `#2`.
- **Firmas de `mg_tes` que se escriben mal:** `cadena(titulo, [(texto, ruta|None)])`, `receta(titulo, [(ruta, nombre)], (ruta, nombre), efecto)`,
  `ruleta(titulo, [(etiqueta, color)], paradas)`. `fx --seco` NO las ejecuta: llamar cada `fn` a 3 tiempos antes de `_bordes.py`.
- **`_desencimar.py`** (en la carpeta del video): lee `previews/bordes.txt` y escribe `_ajustes.json` (acorta el gráfico chico que entró antes,
  retrasa o quita el que entró después); efectos.py lo aplica al final por índice. 38 encimados → 0 en dos pasadas.
- **Clips: 39 de 191 rehechos (20 %).** Memes que cuela la búsqueda: Rick y Morty, «Dagoth Ur be like», lucha libre, una marioneta, una
  VTuber (Neuro-Sama) con su avatar encima, ilustraciones de canales de lore, gente real. Lo más rápido para la 2.ª vuelta: `--url` de un
  video LIMPIO ya bajado (Loopy Longplays, Anarion Graphics, Morrowind Modding Showcases) con otro `--desde`. Ojo: un `--desde` mayor
  que el video deja un `.mp4` de 261 bytes y `bajar` dice «ok».
- **Calendario:** `canales` da el hueco por ciclo (3 d), pero `yt subir` aplica `separacion_min_horas` (96 h) y lo detiene: el hueco real es
  el último programado + 96 h.
- **Studio:** muestra «Plastitube» como canal activo, pero `studio.youtube.com/video/<id>/monetization` abre el video bien.

### Lecciones de `tes_seres_poderosos` (6-nov-2026, 172 beats, 24:40, «Los 20 seres más PODEROSOS», siete voces ronda 3)
- **`_ajustes.json` va POR ÍNDICE de FX:** quitar o comentar un FX a mitad de `efectos.py` (aquí una pegatina por la regla de identidad)
  corre todos los índices de después y los ajustes caen en otros gráficos: de 0 encimados a 11. Al quitar un FX: o se cambia en su sitio
  (otra imagen, misma posición en la lista), o `mv _ajustes.json _ajustes_viejo.json` y se rehace `_bordes.py` → `_desencimar.py` → `_bordes.py`.
- **`nucleo/efectos.py` existe:** un script propio que importe `secuencia_fx` con `nucleo` antes que la carpeta del video en `sys.path`
  carga ESE efectos.py y los cuadros salen sin ningún gráfico. Siempre `sys.path.insert(0, carpeta_del_video)` al final.
  `videos/tes_seres_poderosos/_promesas.py` (cuadros reales de las PROMESAS VISUALES con su capa) y `_peg_check.py` (hoja de identidad:
  cada pegatina con la frase de efectos.py que la llama) sirven tal cual en cualquier video de este motor.
- **Mapas largos tapan promesas:** el mapa de la Crisis de Oblivion duraba hasta «pisando el Distrito del Templo» y tapaba a Dagon gigante
  («un gigante de cuatro brazos»). Que el mapa acabe al nombrar el lugar (`"…|fin"`) y el clip enseñe al ser que la voz describe.
- **Render de 24 min con otras sesiones renderizando a la vez murió por memoria al 85 % (mp4 sin moov, inservible):** renderizar por tramos en procesos separados (`video --tramo 0-500`, …) y `ffmpeg -f concat -c copy`; ver `videos/tes_seres_poderosos/_render_tramos.sh`.
- **`armar_musica_ost.py` con 24 min tarda > 10 min:** en segundo plano con `python -u` (con `timeout 600` lo mata a medias sin escribir nada).
- **Rehechos de clips: unos 55 de 172 (≈ 1 de cada 3) en seis vueltas;** lo que más sale mal en Morrowind/Daggerfall son menús, diálogos, inventarios y
  libros abiertos (el longplay sin cortes los tiene a cada rato): mirar los dos cuadros de la hoja y probar otro `--desde` del mismo video.

### Lecciones de `tes_ia_tiempo_real` (1-dic-2026, ~18:39, «SKYRIM con IA», PRIMER video con GAMEPLAY PROPIO grabado con OBS)
- **Gameplay propio de varias tomas:** `_obs.py` recorta las grabaciones de OBS a `medios/scene-NNN.mp4` y anota cada corte en `_obs.json`
  (archivo, desde, hasta); un clip de YouTube malo se puede rehacer A MANO con la propia grabación (scene-035 = dos tramos de OBS unidos).
  Las pláticas largas van TAL CUAL (lo pidió el usuario): la densidad del chequeo baja (mg −57 %, mapas −100 %) y se acepta.
- **El audio del gameplay es una PISTA, no ambiente:** `PISTAS` con `g_<bloque>` y `voz=True`, anclada a `(última frase de la escena + "|fin", .15)`
  (en `efectos.py`: dict `POST` bloque→frase y `en_post(bloque, desde)`); la mezcla la nivela a −14/−17 LUFS. El chequeo «sonido nombrado» marca
  «Escucha…» como sin audio porque mira el clip de la escena, no la PISTA: se confirma con Whisper sobre la mezcla FINAL (regla de oro 10).
- **`mezcla` exige `audio/fx.wav`:** correr `fab.py <v> fx` SIN `--seco` antes; y los SFX del juego que nombre `PISTAS` se copian a `sfx/` del video
  (de `videos/tes_haces_mal/sfx/`), si no `fx` se cae.
- **`desde` más allá del final del video de YouTube = archivo de 261 bytes** sin error: mirar el tamaño de `medios/` tras `bajar`.
- **Caras en `pv` (pegatina variada):** la lupa tapaba la cara de Lucan y el vitral tapaba a Frodnar; las caras van por defecto en marco polaroid y
  estancia flota; un edificio (la posada) con `rel()` quedó como emblema irreconocible → `pv`.
- **Rótulo encima de una entrevista con webcam (Todd Howard):** abajo, donde tapa además el logo del programa, nunca sobre el recuadro de la cámara.
- **Miniatura en Flow por Chrome** cuando el navegador integrado queda bloqueado por una ventana de inicio de sesión ajena: la extensión no devuelve URLs
  firmadas → `fetch` dentro de la página → blob → `<a download>` → Descargas (ver `videos/tes_ia_tiempo_real/prompt_miniatura.md`).

## CATÁLOGO DE ANIMACIONES DE PEGATINAS (el usuario, 5-nov-2026, TODOS los canales con `efectos.py`)
«Hay que aumentar el catálogo de animaciones de cómo se presentan las pegatinas e imágenes, tienen que ser muchas más formas para que
no se sientan repetidas.» Kit: **`nucleo/peg_anim.py`**. Cada pegatina = **MARCO** (cómo va vestida) + **ENTRADA** (cómo aparece) +
**ESTANCIA** (qué hace mientras está) + **SALIDA** (cómo se va); todo en 3D (perspectiva real, sombra que se separa con la altura,
cara de atrás en los volteos): nada plano. Colores por tema de `peg_estilos.TEMAS` (`tes wow er gaming spyro n64 pokemon cod plasti`).
Más rápido que la clásica (9-28 ms por cuadro contra 37 ms de `mg_tes.pegatina`).

**Uso (plantilla `videos/_plantilla_yt/efectos.py`):** `TEMA_PEG = "er"` y luego
`pv("palabras de la voz", "slug", "Nombre")` (mismos argumentos que `peg()`) · `filav(en, [(slug, nombre, ancla), …])` para enumerar ·
`pil([(slug, etiqueta), …], de, a, marcas, "nombre")` = pila de fotos que se reparte con la voz. El rotador (uno por video y tema,
determinista: el render en paralelo saca las mismas) baraja cada categoría en «bolsas»: **nunca la misma entrada, estancia, salida ni
marco dos veces seguidas** y no repite nada hasta haber usado todo el catálogo; lo afín al tema sale antes (épico `tes/wow/er`: tinta,
ceniza, cristal, museo, carta…; retro `gaming/n64/spyro/pokemon`: glitch, baldosas, imán, monitor…; `cod`: monitor, glitch, cortinilla,
sello…; `plasti`: cae, sello, polaroid, remolino…). Para fijar una parte: `pv(..., entrada="sello")`, `pv(..., marco="carta",
salida="ceniza")`. Combinación completa a mano: `PA.pegatina(ruta, nombre, tam, tema, entrada=, estancia=, salida=, marco=)`.
Videos ya hechos con `peg()`: no se tocan (la firma y el comportamiento de `peg/grande/fila` no cambian; un `efectos.py` viejo
copia `pv/filav/pil` y `TEMA_PEG` de la plantilla). Probar el catálogo:
`python nucleo/peg_anim.py hoja --tema er --fondo <jpg del juego> --salida previews` (hojas con 5 tiempos por animación; MÍRALAS) ·
`python nucleo/peg_anim.py catalogo`. `python fab.py <v> chequeo` imprime «VARIEDAD DE PEGATINAS» (entradas distintas, clásicas,
repetidas seguidas) y avisa si más de un tercio son clásicas o se repiten.

| Tipo | Nombre | Qué hace | Cuándo |
|---|---|---|---|
| marco | `clasico` | borde blanco de pegatina (contorno si es recorte) + píldora | la de siempre, en 3D |
| marco | `polaroid` | foto instantánea, pie escrito a mano, cinta adhesiva | personajes, recuerdos, «este es…» |
| marco | `carta` | carta coleccionable: filo del tema, cinta con el nombre, gema; dorso con runas | jefes, armas, objetos raros (con `volteo`) |
| marco | `cristal` | panel de cristal ahumado translúcido con reflejo | menciones sobre gameplay vistoso |
| marco | `rasgado` | recorte de papel con borde rasgado, foto en tono cálido | lore, documentos, historia |
| marco | `museo` | moldura biselada + paspartú + placa de metal | reliquias, reyes, arte oficial |
| marco | `monitor` | pantallita con barrido, esquinas de HUD y etiqueta | gaming, CoD, retro, datos |
| marco | `aura` | SOLO recortes sin fondo: halo de luz del tema; dorso = silueta | criaturas e ítems con PNG transparente |
| entrada | `pop` | rebote clásico girando | rápido, neutro |
| entrada | `cae` | cae de arriba, rebota con aplastamiento y se asienta | aparición con humor |
| entrada | `volteo` | carta que gira 180° en Y enseñando su dorso | revelación («y el culpable es…») |
| entrada | `rasgado` | una hoja de papel la tapa y se rasga en dos | secreto que se descubre |
| entrada | `tinta` | mancha de tinta de borde irregular que la revela | lore, épico |
| entrada | `enfoque` | llega de un punto lejano desenfocada y se enfoca | recuerdo, «a lo lejos…» |
| entrada | `cortinilla` | barrido diagonal con filo de luz del tema | ritmo rápido, listas |
| entrada | `origami` | se despliega como acordeón de 4 pliegues | objetos, mapas, cartas |
| entrada | `deslizar` | entra de lado en perspectiva; la sombra llega tarde | transición suave |
| entrada | `ventana` | dos contraventanas del tema se abren hacia ti | «detrás de esta puerta…», lugares |
| entrada | `bisagra` | gira sobre un borde como una puerta, rebote elástico | presentación de personaje |
| entrada | `glitch` | pixelado, franjas, RGB separado y parpadeo hasta limpiarse | retro, bugs, contenido cortado |
| entrada | `tijera` | unas tijeras recortan su contorno y la pegatina se despega | «recortado del juego», curiosidades |
| entrada | `cristal` | esquirlas que vuelan a su sitio y dejan grietas brillando | golpe, traición, algo roto |
| entrada | `iman` | llega acelerando, choca, se sacude con líneas de impacto | remate, chiste |
| entrada | `sello` | baja de la cámara y estampa con anillo de polvo | veredicto, «confirmado» |
| entrada | `tiras` | tiras que llegan alternando de cada lado | dinámico, retro |
| entrada | `baldosas` | mosaico que aparece en desorden con rebote | videojuego cargando |
| entrada | `ceniza` | se forma desde las brasas con chispas | fuego, muerte, épico |
| entrada | `remolino` | entra girando en espiral desde un punto | magia, transformación |
| entrada | `vuela` | llega volando de lado con giro | rápida, de paso |
| estancia | `flota` | balanceo y flotación suaves | por defecto |
| estancia | `inclina` | cartón que respira en 3D; el reflejo se mueve con él | objetos, cartas |
| estancia | `kenburns` | la foto se acerca y pasea DENTRO del marco quieto | paisajes, retratos largos |
| estancia | `brillo` | destello que barre la pegatina cada ~2,4 s | objetos raros, legendarios |
| estancia | `lupa` | una lupa del tema recorre la imagen (x2) | «fíjate en el detalle» |
| estancia | `quieta` | casi quieta con acercamiento lento | tono serio, tragedia |
| estancia | `pulso` | halo de luz del tema que late detrás | poder, magia, amenaza |
| salida | `funde` · `cae` · `vuela` · `remolino` | se desvanece · cae por gravedad girando · sale volando · se va en espiral | — |
| salida | `volteo` · `bisagra` · `deslizar` · `origami` | gira de canto · se abre como puerta · sale de lado · se pliega | — |
| salida | `tinta` · `cortinilla` · `ceniza` · `glitch` | se borra con tinta · barrido · se quema con brasas · interferencia | — |
| salida | `cristal` · `rasgado` · `tiras` · `baldosas` · `ventana` · `enfoque` | estalla · se rompe en dos y caen · se reparte en tiras · se deshace en mosaico · se cierran las contraventanas · se va al fondo desenfocada | — |
| varias | `pila` (`pil()`) | pila de fotos que se reparte en fila con las marcas de la voz y se recoge al final | enumeraciones (alternativa a `abanico`) |

**Ampliación del 5-nov-2026** (el usuario: «amplíalo todavía más»; `nucleo/peg_anim_mas.py`, se registra sola en `peg_anim` y el
rotador ya la reparte: nada que tocar en `efectos.py`). Catálogo: 12 marcos × 26 entradas × 10 estancias × 23 salidas.

| Tipo | Nombre | Qué hace | Cuándo |
|---|---|---|---|
| marco | `pergamino` | hoja con rodillo arriba y abajo y pomos; foto entintada en el papel; título en serifa | lore, profecías, textos antiguos, Pergaminos Antiguos |
| marco | `vitral` | vidriera en arco gótico: plomos que parten la foto en vidrios de colores, halo del tema | dioses, santos, Aedra/Daedra, templos |
| marco | `naipe` | carta coleccionable vertical: barra con el nombre, gema, ventana y 5 estrellas de rareza | rankings, «poder de…», objetos legendarios |
| marco | `estampilla` | sello postal dentado con valor en la esquina y matasellos ondulado encima | lugares, viajes, «enviado desde…», curiosidades |
| entrada/salida | `persiana` | lamas 3D que giran sobre su eje, escalonadas | ritmo de lista, CoD, retro |
| entrada/salida | `portal` | iris circular que se abre desde el centro con anillo de luz del tema | magia, Oblivion, invocación, teletransporte |
| entrada/salida | `escaner` | barrido de luz de arriba abajo con filas que tiemblan | datos, análisis, «escaneamos a…» |
| entrada/salida | `desenrolla` | se desenrolla de arriba abajo con el rodillo a la vista | documentos, lore, mapas pequeños |
| entrada/salida | `aplasta` | cae estirada, se aplasta y rebota (dibujo animado) | humor, burlas, Plastitube |
| estancia | `orbita` | gira despacio en 3D enseñando el canto | objetos, armas, reliquias |
| estancia | `vela` | luz de vela que parpadea, cálida | misterio, tragedia, criptas |
| estancia | `balanceo` | colgada de un clavo, se mece como péndulo | «se busca», carteles, pruebas |

## PRESENTACIONES DE VARIAS IMÁGENES (el usuario, 5-nov-2026, TODOS los canales)
Kit **`nucleo/presenta.py`**: cuando la voz ORDENA, COMPARA, ENUMERA o RELACIONA, en vez de una pegatina suelta tras otra. Cada una es
un FX `mg` de cuadro entero con fondo transparente (el clip sigue debajo), una marca de la voz por imagen, marcos de `peg_anim` y
colores del tema. Helpers de la plantilla (`fotos = [(slug, "Nombre")]`):

| Helper | Kit | Qué hace | Cuándo |
|---|---|---|---|
| `tier(items, de, a, marcas, titulo)` items = `[(slug, nombre, "S")]` | `tierlist` | tabla S/A/B/C/D; cada retrato sale GRANDE al centro con su nombre (~1 s) y vuela a su fila | rankings, «quién es más fuerte», debates de las voces |
| `carr(fotos, de, a, marcas, titulo)` | `carrusel` | anillo 3D de cartas que gira hasta traer al frente la que nombra la voz | «los 6 candidatos», facciones, familias |
| `tabl(fotos, hilos, de, a, marcas, titulo)` hilos = `[(i, j)]` | `tablero` | corcho de investigación: fotos clavadas con chincheta y el hilo rojo que las une | teorías, conspiraciones, quién se relaciona con quién |
| `vs(a, b, de, a, marcas, ganador)` | `versus` | pantalla partida en diagonal, cada lado entra de golpe, rayo y «VS»; 3.ª marca: el perdedor se apaga a gris | duelos, «A contra B», comparar dos versiones |
| `podi(tres, de, a, marcas, titulo)` tres = 1.º, 2.º, 3.º | `podio` | bloques que suben del suelo (3.º → 2.º → 1.º), cartas que caen encima, rayos al ganador | cierre de un top, el top 3 · **el ancla de cierre `a` NUNCA = la última marca** (en `tes_builds_rotas` v3 el 1.º entraba justo cuando el podio se iba): cierre = fin de la frase + ~1 s, y mirar el cuadro con los 3 puestos |
| `muro(fotos, de, a, marcas, destaca)` | `muro` | fichas boca abajo que se voltean una a una; `destaca` saca una al frente | «todos estos…», recuento, la sorpresa |

Probar: `python nucleo/presenta.py hoja --tema tes [--img a.png b.png …] [--fondo <jpg>]` (hoja 2×3 por presentación; MÍRALA).
**Máx. 1 de cada por video** y nunca dos seguidas del mismo tipo; se SUMAN a pegatinas, MG y mapas (no los sustituyen).

## MAPAS: nuevas formas de presentarlos (el usuario, 5-nov-2026; `nucleo/mg_mapa.py`, helper `mapa()`)
- `entrada="desenrolla" | "pliegue" | "mesa" | "foco"`: cómo APARECE (y se va) el mapa. Pergamino que se desenrolla con su rodillo ·
  acordeón de 4 paneles · mesa de guerra tumbada que se levanta hacia la cámara · círculo de luz que se abre desde el punto de inicio.
  Fuera del mapa queda transparente (el clip se ve). **Rotarlas: cada mapa del video con una entrada distinta** (el helper pone
  entra/sale a .05 para que no se pise con el fundido).
- `territorios=[dict(poli=[(x, y), …], nombre="Eastmarch", en=j)]`: región (fracción de la imagen, misma `rejilla`) que se extiende
  desde su centro cuando la ruta llega al lugar j; relleno translúcido + borde que late + nombre. Tema claro (`tes`): rojo de reino.
  Para reinos, dominios daédricos, zonas de guerra, «todo esto era suyo».
- Punto con tipo `"poder"`: marcador de meta con ondas que salen sin parar (dónde vive o actúa un ser poderoso).
- Prueba: `MP.hoja(MP.mapa(ruta, puntos, tema, entrada="mesa", territorios=[…]), dur, marcas, salida)` como siempre (MÍRALA).

Estos se SUMAN a los estilos de `peg_estilos` (silueta, reliquia, banda, camafeo, legajo, abanico) y a `pant()`: la regla de oro sigue
pidiendo tamaños, posiciones y estilos variados. Al crear una animación nueva: función `t_<nombre>` (o `es_<nombre>`) en
`peg_anim_mas.py` (o `peg_anim.py`), añadirla a `ENT`/`EST`/`MARCOS` de ese módulo, a la afinidad por tema si toca, a esta tabla, y
mirar su fila en la hoja. Una presentación múltiple nueva: función en `presenta.py` + helper en la plantilla + fila arriba.

## PEGATINAS en todo video de este motor (Tamriel 17-oct; Warcraft 18-oct-2026, `wow_curiosidades_reinos_este`)
El usuario: «cuando hables de objetos y personajes, ropa etc, busca imágenes de eso y ponlos como pegatinas **sin quitar los
elementos visuales que ya tienes**; son agregados para que el espectador vea mejor la curiosidad». Regla: cada personaje, criatura,
objeto o prenda que nombre la voz lleva su pegatina (`peg()` + `mg_tes.pegatina`, ~4 por minuto), ADEMÁS de clips, tarjetas y MG.
- Imágenes de Warcraft: **Wowpedia en Fandom** (warcraft.wiki.gg bloquea scripts): `wowpedia.fandom.com/api.php?action=query&prop=pageimages
  &piprop=original&redirects=1&titles=Hogger|Nat Pagle|…` (50 títulos por llamada); si la imagen de la página no sirve,
  `list=allimages&aiprefix=Hogger` y `prop=imageinfo&iiprop=url&titles=File:Hogger.jpg`. Guardar PNG RGBA ≤ 700 px en `pegatinas/<slug>.png`
  y MIRAR un mosaico antes de usarlas (la `Hogger.png` de Wowpedia era una escena bajo el agua; Ragnaros salía diminuto en una escena ancha).
  Objetos sin imagen: el ícono de Wowhead (`nether.wowhead.com/classic/tooltip/item/<id>` → `icon`) ampliado a 240 px.
- Tamaño 400 px (360 en fila), abajo a la izquierda (`x=.17, y=.62`); en fila (`x` .13/.30/.47) cuando la voz enumera. Las tarjetas y
  tooltips van a la derecha (`x=.72`) para no chocar. `fx montaje` las pre-renderiza para la vista Montaje del panel.
- **Más pegatinas y de tamaños distintos (el usuario, 18-oct-2026: «mete más pegatinas y de mayor tamaño… de diferentes tamaños y
  posiciones, incluso algunas que cubran la mitad de la pantalla»)**: además de las chicas abajo a la izquierda, ~1 de cada 5 va
  GRANDE (`x=.25` o `.75`, `y=.50`, `tam` 600-760 = media pantalla) para jefes y personajes icónicos, y algunas arriba (`y=.20-.36`)
  o abajo al centro. Una pegatina grande va del lado CONTRARIO a la tarjeta (`x=.72`); si la tarjeta está al centro, acórtala.
  Objetos sin imagen de Wowpedia: ícono de Wowhead ampliado (sirve a 250-320 px; los mapas de zona como pegatina NO sirven).
  Revisar con `fx hoja`: los choques típicos son grande + tarjeta del mismo lado y dos pegatinas apiladas en el mismo sitio.
- **PANTALLA COMPLETA (el usuario, 18-oct-2026)**: donde el clip no enseña lo que la curiosidad NECESITA ver (el Portal Oscuro
  apagado, la Muralla de Cringris, Naxxramas flotando, Katrana junto a Anduin), imagen REAL a cuadro entero con zoom/paneo lento:
  `pant(slug, de, a, zoom=(1.0, 1.10), pan=(x0, y0, x1, y1))` en efectos.py → FX `pantalla` (`mg_wow.pantalla`), que se dibuja
  DEBAJO de tarjetas y pegatinas. Solo en esos casos (~9 en 31 min): un clip que no encaja pero queda bien de fondo con pegatinas
  delante se queda. Imágenes de Wowpedia (`list=allimages&aiprefix=`, ≥ 1000 px), MIRAR un mosaico: descartar las que traen
  logos/rótulos, cómics con globos en inglés o algo distinto a lo que dice la voz (la «Naxxramas» oficial era Kel'Thuzad).
  Si la imagen no es apaisada va entera sobre su propio fondo desenfocado; si corta lo importante, `pan` hacia ese lado.
  Quita la pegatina de lo mismo que ya enseña la pantalla. Primer uso: `wow_curiosidades_reinos_este` (fuentes en `pantallas/_fuentes.txt`).
- **Nombres oficiales es-MX ANTES de la voz** (21-oct-2026, `wow_curiosidades_kalimdor`): `nether.wowhead.com/classic/mx/tooltip/npc/<id>`
  (ids en el `{{Elinks-NPC|id}}` de Wowpedia) da el nombre localizado: Anaya Dawnrunner = «Anaia Correalba», Cerellean Whiteclaw =
  «Cerellean Zarpablanca», Karna Remtravel = «Karna Tripirrem», A-Me 01 = «Memo 01», Kodo Kombobulator = «kombobulador kodo». Cambiarlos
  después de la voz regenera esas frases y obliga a revisar anclas de efectos.py.
- **Wowhead es-MX traduce nombres** que la voz dice en inglés (Postmaster Malown = «Jefe de correos Gassol», R.O.I.D.S. = «IFRDHR»,
  Lothos Riftwaker = «Lothos Levantagrietas»): en esos casos, tarjeta con el nombre que dice la voz y los datos reales del tooltip.

## MOTION GRAPHICS NUEVOS en cada video (el usuario, 19-oct-2026: Warcraft, Tamriel y Runa Caída)
El usuario, al ver `mg_er.hilos` en `er_miquella_atrocidades` («LOS SEGUIDORES DE MIQUELLA»: Miquella al centro y Leda, Ansbach,
Freyja, el Cornudo… atados con hilos dorados): «me gustó esa propuesta de motion; ese tipo de propuestas están bien, que no se quede
todo en pegatinas y cuadros de texto, los cuales también están perfectos». **Regla: en cada video el agente PROPONE y construye
motion graphics NUEVOS, diseñados para ese guion, donde la escena o el guion lo permitan**, ADEMÁS de pegatinas, fichas/tarjetas y
pantallas (no se quita nada de eso). **Aclaración del usuario (mismo día): «no digo que uses ese mismo motion, sino que cuando veas una
oportunidad propongas un motion nuevo, diferente, que encaje en el guion para mostrar mejor la idea o la escena».** O sea: NO es
repetir `hilos` ni ningún MG ya hecho; cada oportunidad pide un diseño propio que cuente ESA idea mejor que un clip o una ficha.
- **Dónde caben** (buscarlos al leer el guion, antes de escribir `efectos.py`; entre paréntesis, lo que se hizo en Runa como
  MUESTRA del tipo de idea, no como catálogo para repetir): una RELACIÓN entre personajes (quién sigue, sirve o
  traiciona a quién, árbol familiar, matrimonios, alianzas: `hilos`, `doble_vida`); una TRANSFORMACIÓN o fusión (`cosido`: alma +
  cuerpo = consorte; `gemelos`: un dios que se parte en dos); una SERIE con estructura (`cruces`: 13 cruces que se encienden con
  cada «Aquí abandono…»; `filas`, `grupos`, `contadores`); una COMPARACIÓN o tríada (`triada`: cuerpo / alma / voluntad, las
  anteriores se tachan); una cadena causa → efecto, una cronología, un antes/después, un engaño que se revela.
- **Cómo**: en el plan del video, 2-4 MG con su frase ancla y qué enseñan (decírselo al usuario al empezar); programarlos como
  función del kit del canal (`nucleo/mg_wow.py` Warcraft, `nucleo/mg_tes.py` Tamriel, `nucleo/mg_er.py` Runa Caída) con la interfaz
  del juego (tipografía, colores y paneles del canal), animados de verdad (entran por partes con las `marcas` de la voz; nada quieto
  más de ~2 s) y con un remate visual (algo que se corta, se tacha o se enciende en rojo). Pueden volver una segunda vez en el arco
  del MISMO video (los hilos al presentar a los seguidores y otra vez al romperse el encanto, ahora en rojo).
- Solo con datos del guion (cero cifras o nombres inventados); sin chocar con fichas ni pegatinas (mirarlo en `fx hoja`).
- **Transparencias en PIL: `ImageDraw` NO mezcla el alfa** (21-oct-2026): un `d.ellipse(..., fill=(r, g, b, 40))` sobre el panel
  REEMPLAZA esos píxeles por un 40 de opacidad y el clip de fondo se ve a través (halos de `runas` = agujeros verdosos). Halos,
  vapor y brillos se dibujan en una capa `Image.new("RGBA")` aparte y se pegan con `alpha_composite`. Cada
  función nueva se documenta en la sección de su canal en este doc, pero lo normal es **diseñar uno distinto en cada video**: un MG ya
  hecho solo se reutiliza si de verdad es lo que mejor cuenta esa escena (los contadores y casillas de Warcraft son la excepción
  natural).
- Referencias del NIVEL esperado (para inspirarse, no para copiar): Runa `mg_er.doble_vida/gemelos/hilos/cosido/cruces/triada`; Warcraft `mg_wow.filas/grupos/contadores` y (21-oct, `wow_curiosidades_kalimdor`) `runas` (cadena de suministro: 7 runas que se apagan con el agua de Azshara), `linaje` (pareja -> hijos que tachan al padre, con retratos reales en medallón), `cadena` (causa -> efecto en medallones que se tiñen de rojo) y `consola` (terminal titán que teclea «FALTAN» y estampa sellos); (24-oct, `wow_100_curiosidades_tbc_wotlk`) `paradero` (¿dónde está cada uno?: medallones en fila con su lugar; los que faltan, grises con «?» y sello rojo), `simon` (el juego de 4 luces de Ogri'la: secuencias que crecen en bucle y el fallo con rayos) y `franquicia` (un personaje con «sucursales»: letreros de neón que prenden parpadeando y contador); (27-oct, `wow_jugadores_rompieron`) `reckoning` (un talento sin tope: contador de cargas que sube, el jefe con su barra de vida, lluvia de íconos que lo revienta y el parche que desploma el contador a 4), `inmortal` (jefe que se cura con cada muerte: la barra baja a golpes y cada calavera la rellena en verde; sello «INMORTAL» y un MJ que se lo lleva) y `expediente` (un caso judicial que se escribe año a año con golpe de mazo y veredicto en sello rojo); (28-oct, `wow_primera_semana`) `calendario` (días del mes con HOY que late, día clave con aro y franjas que se extienden), `experiencia` (dos barras de experiencia: sin nada / con bonos que la aceleran), `reglas` (tipos de servidor como puertas: se elige una, sello y facción tachada), `nombre` (campo de nombre y apellido que se teclea y sale ✔/✖ con motivo), `relojes` (la misma hora en varias ciudades, agujas que giran), `capas` (dos planos de capa, tu personaje cruza la frontera y el bicho desaparece), `botin` (un azul de mazmorra cuya apariencia vuela a los 5 del grupo) y `mudanza` (un formato que sale del canal hacia un canal nuevo en silueta, sello PRONTO); (1-nov, `wow_objetos_secretos_forever`) `ocultos` (bolsa con casillas tapadas que se destapan), `chat` (ventana de chat con comando tecleado), `duplica` (efecto según el sitio), `conjunto` (dos piezas unidas, bonos y totales), `reloj_oro` (barra que corre desconectado y oro), `subasta` (tabla de lotes con pujas), `pizarra` (frase en tiza traducida palabra a palabra), `censurado` (tooltip borrado y pistas alrededor) y `tiempos` (línea de tiempo por tramos); Tamriel
  `mg_tes.rejilla/traiciones/reloj/contadores/rehenes/sospechosos/cadena/balanza`.

- (15-nov-2026, `wow_oro_forever`) **MG de ECONOMÍA, módulo nuevo `nucleo/mg_oro.py`** (`import mg_oro as O`; panel de mg_wow): `factura` (ticket que se imprime línea a línea y suma el TOTAL), `desplome` (gráfica de un precio que cae punto a punto: lo que todos farmean se hunde), `balanza` (vendedor contra subasta: se inclina al más caro), `escalera` (costes que suben, p. ej. reespecializar, contra un pago único en verde), `techo` (barra de precio contra un tope fijo, p. ej. el mercado negro a 50 de oro) y `dia_noche` (precio de noche contra precio de mañana). Prueba en su cuadro final: `python nucleo/mg_oro.py` → %TEMP%/_mg_oro_prueba.jpg. Ojo: `mapa(..., objeto=)` pide el NOMBRE de ícono de Wowhead, no una ruta.
- (30-nov-2026, `wow_ajustes_macros`) **MG de INTERFAZ (ajustes y macros), módulo `nucleo/mg_macros.py`** (`import mg_macros as X`; dos pieles del kit: `estilo="original"` = panel de mg_wow, `"madera"` = tabla con veta, filo de pergamino y oro viejo en Georgia; impares madera/pares original si no se fija): `opciones` (menú de Opciones que se despliega por la ruta «A › B › C», cada paso abre su lista y el cursor elige; ajuste final RESALTADO: ☑ con brillo dorado, ☐ + APAGADO, desplegable ▼ o deslizador al tope; `/comando` en caja de código; `buscar` = buscador que teclea la palabra), `macro` (editor /macro: icono + nombre, texto tecleado letra a letra en Consolas con colores —comando, [condiciones], hechizo—, n.º de línea, renglón largo partido con gancho, contador «N/255», «—» = otra macro, y el icono vuela a la barra de acción), `barras_accion` (antes/después: botones revueltos → ☑ Barra 2…5 → cada botón a su ranura, contador 12 → 48), `teclado` (bindeos que se encienden con su ícono, Mayús/Ctrl/Alt multiplican «× 4 = 48», combos que laten) y `rueda` (tecla mantenida → rueda de señales con puntero). `X.ficha(n, datos_de_fichas_json)` elige sola y **sin marcas acaba ≤ 3,0 s** → vale como FICHA del `post` de 6,5 s de cada puesto (se lee ≥ 3 s). Prueba: `python nucleo/mg_macros.py` → `videos/wow_ajustes_macros/previews/mg_macros_*.jpg` y `mg_macros_hoja.jpg` (las 30 fichas en su cuadro final). Lección: listas que se despliegan y cajas que se funden van en capa aparte (`_comp`), no con alfa en `ImageDraw` (abre agujeros al clip).
- Lecciones de memoria (15-nov, 29 min con 10 GB de commit libre): `nucleo/sinte.compresor` ahora en float32 en el sitio, `nucleo/mezcla.py` pasa las pistas a float32 antes del compresor y `nucleo/verificar.py` lee el audio en float32; antes caían con ArrayMemoryError en videos largos.

## KIT DE 4 ESTILOS (22-nov-2026) — Crónicas de Warcraft
**Regla del usuario (22-nov-2026): cada video de Warcraft COMBINA los 4 estilos del kit, repartidos por todo el video** — unos mapas,
fichas, tarjetas, rótulos y pegatinas salen en un estilo y otros en otro. No es un estilo por video: es la mezcla en el MISMO video.
Eligió 3 estilos nuevos de las 5 propuestas (los otros dos, «táctico plano» y «cuaderno de explorador», NO entran):

| Estilo (`estilo=`) | Qué es | Demo de 30 s y hoja |
|---|---|---|
| `original` | el kit de siempre: `mg_wow.ruta` (mapa), panel azul noche y borde dorado (ficha, rótulo), `peg_estilos.reliquia` (tarjeta), `peg_anim.variado` (pegatina) | — (wow_errores_60 y anteriores) |
| `pergamino` | CARTÓGRAFO DE PERGAMINO: pergamino quemado sobre mesa, mapa en sepia, Corsiva, sellos de lacre numerados que caen, ruta de pluma punteada que se entinta, fotos pegadas; fichas entre rodillos; salen quemándose | `videos/_kit_wow_estilos/estilo_1/` |
| `oro` | RELIQUIA DE ORO Y PIEDRA: piedra tallada, molduras de oro, gemas engastadas (marcadores), cadena de oro con runas que se encienden, destellos y polvo dorado; Castellar/Constantia | `videos/_kit_wow_estilos/estilo_2/` |
| ~~`holograma`~~ → `madera` (25-nov) | MADERA Y PERGAMINO: las MISMAS animaciones del holograma (panel que se abre desde una línea, aros rúnicos que giran, hexágonos de los íconos, texto que se descifra, barra, sello; en mapas: haz que cae, anillos que pulsan, ruta con chispas) con piel cálida: tabla de madera con veta y filo de pergamino, oro viejo, ámbar, rojo lacre y marfil, Georgia; sin rejilla, sin scanlines, sin glitch, brillo suave. El holograma azul-violeta quedó FUERA («se sale del estilo… parece incluso futurista») | `nucleo/wow_estilos/madera.py` (motor = holograma.py parcheado al cargar) |

- **Módulo:** `nucleo/mg_wow_estilos.py` (API, reparto y helpers; la plantilla de uso está en su docstring). Motores de los 3 nuevos:
  `nucleo/wow_estilos/{pergamino,oro,holograma}.py` (código adaptado de las demos, sin depender de esas carpetas) y
  `nucleo/wow_estilos/comun.py` (marcas, cámara que encuadra los pasos vistos, colocación sin choques con lado fijo). Fuentes: todas
  de `C:\Windows\Fonts` (MTCORSVA, BOOKOSB, CASTELAR, constanb/constanz, bahnschrift, consolab). El original NO se tocó.
- **Piezas** (las 4 en los 4 estilos; firma de los MG del motor `fn(dt, dur, marcas) -> BGRA`):
  `mapa(estilo, imagen_mapa, puntos, titulo, sub, zmin, zmax, objeto)` (cuadro entero, FX `pantalla`; puntos = los mismos
  `(x %, y %, rótulo, sub, foto)` de `mapa()` de efectos.py y `_coords.md`; paso k en la marca k, ruta del paso k-1 al k, la foto
  de cada paso se va cuando entra el siguiente) · `ficha(estilo, titulo, iconos, cuentas, total, etiquetas)` (ícono k en la marca
  k con su «×N» y el contador acumulado hasta `total`) · `tarjeta(estilo, imagen, titulo, subtitulo, tam, **extra)` (holograma:
  `pie=`, `fases=4` = barra de vida por fases; oro: `elementos=[colores]`; pergamino: `letra=` del lacre; un «:» en el título
  del oro lo parte en dos líneas) · `rotulo(estilo, texto, sello=None)` (sello = cifra o letra corta) ·
  `pegatina(estilo, imagen, titulo, tam)` (pergamino = foto pegada con lacre; oro = relicario de oro, círculo si es ícono de
  objeto; holograma = ficha de cristal con neón; original = `peg_anim.variado`).
- **Helpers para efectos.py** (devuelven el FX listo; buscan `mapas/<nom>.jpg` y `pegatinas/<slug>.png` junto a efectos.py):
  `E.mapa_e(nom, puntos, de, a, marcas, titulo, sub)` · `E.ficha_e(titulo, iconos, de, a, marcas, cuentas=[15]*4)` ·
  `E.tarjeta_e(en, slug, titulo, sub)` · `E.rotulo_e(en, texto, sello="5")` (sin `x`, su borde izquierdo queda a 110 px) ·
  `E.peg_e(en, slug, titulo, x=, y=)` · `E.P(x, y, rótulo, sub, slug_foto)` para los puntos.
- **Reparto:** `ESTILOS_WOW = ("original", "pergamino", "oro", "holograma")`. Con `estilo=None` cada helper toma el SIGUIENTE
  estilo de su pieza en rotación equilibrada (dos mapas seguidos nunca repiten estilo; cada pieza va desfasada para que el mapa,
  la ficha, la tarjeta y el rótulo de un mismo puesto no coincidan). `E.estilo_para(n, "mapa")` da el estilo fijo del puesto n
  (o de un id de texto). Se reinicia solo cada vez que el motor recarga efectos.py: mismo efectos.py = mismos estilos, así el
  montaje por tramos no rehace nada (la firma de cada pieza incluye sus datos: si cambias un punto o una foto, solo ese tramo se
  rehace). Para fijar uno: `estilo="oro"`. Mezclar sin miedo con los MG propios de cada video (mg_wow, mg_wow60, mg_oro…): esos
  siguen en el original.
- **Revisión:** como siempre, `FAB_FX_FINAL=1 python fab.py <v> fx hoja` (los nuevos salen y se queman/recogen en los últimos
  0,7 s, después del cuadro FINAL). Coste: mapa nuevo ≈ 0,1-0,35 s por cuadro; fichas y tarjetas 0,05-0,2 s.
- **Prueba de la mezcla:** `videos/_kit_wow_estilos/prueba_mezcla/prueba.py` compone cada pieza sobre gameplay de wow_errores_60
  con `secuencia_fx.Capa.aplicar` (el mismo camino que `fx hoja` y el render): `hoja_mezcla.jpg` (filas = pieza, columnas =
  estilo, en el cuadro FINAL), `hoja_mezcla_anim.jpg` (a media animación) y `--clip` → `clip_mezcla.mp4` (~43 s con el reparto
  automático).

### CAMBIOS DEL USUARIO AL KIT (25-nov-2026, al ver `wow_ruta_profesiones`) — mandan sobre lo de arriba
1. **Holograma → madera** (tabla de arriba). `estilo="holograma"`, `"holo"` y `"arcano"` llevan a `madera`; ningún video nuevo
   usa el azul-violeta. `ESTILOS_WOW = ("original", "pergamino", "oro", "madera")`.
2. **MAPAS = SIEMPRE EL MAPA ORIGINAL A TODO COLOR** («no me convence ese cambio radical de estilo… mejor mostrar siempre el mapa
   original, solo cambiando trazos, líneas, pines y cuadros de texto»). Pergamino (sepia) y holograma (azul) NO van en mapas. Sí el
   **oro** («esa sí me gusta: el mapa original con ese estilo nuevo de íconos y trazos»). `E.mapa_e` rota 5 presentaciones, todas
   sobre el mapa real: original → oro → madera (animación mágica) → original variante 1 (línea continua dorada con brillo, pin
   rombo, placa negra con barra dorada) → original variante 2 (puntos claros tipo huellas, sello de tinta, etiqueta de
   pergamino). Variantes en `mg_wow.ruta(variante=0/1/2)`. `estilo=` solo acepta original/oro/madera; lo demás se ignora.
3. **ÍCONO EN CADA PUNTO DEL MAPA** («siempre que hables de ítems, personajes… en un mapa pon su ícono para identificar mejor las
   cosas: flores, menas, personajes»). El 5.º campo de cada punto es OBLIGATORIO: `o_*` (pegatina), `"ico:<ícono Wowhead>"`
   (p. ej. `ico:inv_misc_herb_15` = espina de oro) o la cara de un PNJ. El ícono queda pegado al rótulo mientras se vea el rótulo
   (`mg_wow._con_icono`; en oro, `_en_fila` con marco de oro); la foto grande sigue entrando y saliendo como antes.
4. **TARJETA DE PERSONAJE = SE LE VE LA CARA** (regla importante, RGC §R44): `Fc(slug)` → `caras/<slug>.png`; crear la cara de
   toda pegatina de personaje que no la tenga (Argelmach salía cortado en el torso). Oro, madera y mapas recortan desde arriba.
5. **Objetos con su TOOLTIP REAL de Wowhead** («muestra a un lado el objeto real, con sus estadísticas, y si se puede una foto de
   cómo se ve puesto»): `_wowhead_ids.json` (slug → `forever/<id>` comprobado en nether.wowhead.com) y el helper `tarj()` de
   efectos.py añade solo el APOYO `wowhead=` al otro lado de la tarjeta; si el objeto se equipa, `pegatinas/eq_<slug>.jpg`
   (captura de usuario de Wowhead o imagen del visor 3D) con el rótulo «Así se ve puesto».
6. **Legibilidad**: nada de letra negra chica sobre amarillo (barra de `mg_prof.habilidad`: barra más gruesa y cifra 27 px azul
   noche). Placas de oro sin el surco tallado que se leía «[TEXTO_CON_GUION]».

## METRAJE DE ARCHIVO < 720p (27-oct-2026, `wow_jugadores_rompieron`)
Los videos originales de 2005-2006 (Kazzak en Ventormenta 240p, el gong de Medivh 480p, la exploración de Hyjal 256p, el récord de
Joana 360p, la «Reckoning Bomb» 480p) son lo más valioso de un video de jugadores REALES, pero `bajar` los rechaza («Requested
format is not available»: pide ≥ 720p). Receta: bajarlos enteros (`yt-dlp -f "bv*+ba/b"` a `medios/_archivo/<n>_raw.mp4`), hoja de
contacto 4x4 con la hora (ffmpeg `fps=16/dur,drawtext,tile`) para elegir tramos, y armar `medios/scene-NNN.mp4` a mano como VENTANA
DE ARCHIVO: el mismo clip escalado a 860 px de alto con marco dorado (`pad … color=0xC9A227`) sobre él mismo desenfocado y oscurecido
a cuadro entero. Se registran en `fuentes.json` (crédito) y en `busquedas.json` con `"_archivo"` para no pasarles `--rehacer`.
Un tramo puede salir negro (Kazzak a 203 s): mirar el clip armado. En la descripción, línea «METRAJE DE ARCHIVO» con sus canales.
- Animaciones de fans sobre audio real (Onyxia Wipe): revisar TODOS sus cuadros; la «YouTube Approved Edition» trae fotos ajenas
  (una sugerente, un faquir) y el audio original tiene tacos justo después del grito: cortar el beat antes (`ambiente_por`).
- Guion de jugadores: los nombres que Whisper escribe distinto (Kazzak → «Kazakh», Joana → «Johanna», Ahn'Qiraj → «Anquiraj») se
  aceptan con `CER_MAX_POR_FRASE` tras oírlos; «WoW» va en FONETICA como «uórld of uárcraft».

## MAPAS REALES CON RUTA (el usuario, 23-oct-2026: Warcraft, Runa Caída, Tamriel y Crónicas del gaming)
- **Nombres es-MX que se dicen mal (el usuario, 12-nov-2026):** Redridge Mountains = **Montañas Crestagrana** (nunca «Montes»). En Forever la búsqueda de la Bolsa de dormir NO empieza en un naufragio (cadena Granja Alexston → torre quemada de Los Baldíos → Espolón → presa de Loch Modan → Trabalomas, method.gg).
- **COORDENADAS MEDIDAS EN LA REJILLA, NUNCA A OJO (el usuario, 12-nov-2026: en `wow_forever_experiencia` el mapa «AZEROTH · dónde empieza cada raza» ponía Dun Morogh en el mar, junto a la Vorágine, y Teldrassil en el mar del norte; mal en todos los mapas sobre `azeroth_eses`).** `P(x, y)` va en % de la imagen: en `mapas/azeroth_eses.jpg` Kalimdor está a la IZQUIERDA (x 13-37) y los Reinos del Este a la DERECHA (x 67-90). Mide sobre `videos/wow_errores_forever/mapas/azeroth_eses_rejilla.jpg` (hay rejillas de `reinos_este_eses`, `kalimdor_enus`, `entranas` y `ventormenta`) y COMPRUEBA dibujando los puntos sobre el mapa con PIL antes de `fx hoja`. Medidas buenas: Teldrassil 16.5,15 · Auberdine 20.5,25 · Orgrimmar 31,41 · Mulgore 22,52 · Theramore 31,61 · Entrañas 72,24 · Menethil 72.5,46 · Dun Morogh 75,53 · Elwynn 75,64 · Ocaso 75.5,69 · Grom'gol 73,74.
- **CADA PUNTO CON SU COORDENADA COMPROBADA Y SU FUENTE, NUNCA DE MEMORIA (el usuario, 12-nov-2026: «revisa todos, te equivocaste en muchos y anótalo en el manual»).** En `wow_forever_experiencia` fallaron también los mapas de ZONA: Mina de los Ecos puesta sobre las murallas de Ventormenta (está en Villanorte y es de kobolds, no de gnolls), y una ruta «a pie» de Elwynn con un «puente» en la orilla de un lago, una «granja» que no existía y un final fuera del camino; además la escena de zepelines (Orgrimmar en los Reinos del Este, Entrañas en el mar). Reglas:
  1. Toda `P(x, y)` lleva al lado un comentario con su fuente (Wowhead/Warcraft Wiki/UESP: «Hogger 25.0, 92.9 games.gg») o «medido en rejilla». Si no hay fuente, el punto no va.
  2. El rótulo nombra lo que REALMENTE hay ahí (identidad, como con las pegatinas): ni un lugar con otro nombre, ni de otra criatura («campamento de gnolls» ≠ Mina de los Ecos).
  3. Una ruta sigue el CAMINO REAL del juego (por dónde va la carretera, dónde cruza el río): se traza sobre la rejilla y solo con lugares que existen; nada de «puente», «granja» o «torre» genéricos puestos donde caiga. Si la voz enumera cosas genéricas del viaje, se enseñan con clips, no con marcadores inventados.
  4. Antes del render, hoja de TODOS los cuadros de mapa (`FAB_FX_FINAL=1 fx hoja`) mirada marcador por marcador: cada punto en tierra, en su sitio y con su nombre correcto. Es parte de la regla 8 de la REGLA DE ORO.
El usuario: «en ocasiones hay que mostrar mapas reales del juego con rutas cuando hablemos de misiones o cosas que el espectador
quiera saber dónde es; tú decides en qué escenas y cómo… adaptados cada uno a su juego». Kit **`nucleo/mg_mapa.py`** (`mapa()`),
helper `mapa()` en `videos/_plantilla_yt/efectos.py` (en videos viejos, copiarlo de ahí con `_MAP` y `TEMA_MAPA`).
- **MÁS MAPAS (el usuario, 29-oct-2026, al ver `tes_misiones_imperdibles` con solo 2): «siempre que se pueda y el guion lo
  permita, usar mapas con rutas»; en listas de misiones, AL MENOS LA MITAD de los puestos con mapa de dónde inicia y sus
  objetivos, con la ruta.** Sustituye al «1-4 por video» de abajo: el mapa va en todo puesto que tenga geografía (dónde empieza,
  adónde te manda, dónde está el jefe o el premio), aunque la voz solo nombre uno de los lugares (los demás van rotulados). Uno de
  cada puesto, 6-12 s, en la frase que cuenta el viaje; quita la pegatina de lo que ya sale como foto en un punto del mapa.
  **Coordenadas REALES**: base de datos del mapa de UESP (`gamemap.uesp.net/sr/db/gamemap.php?action=search&db=sr&search=<lugar>`,
  `worldId` 1 = Skyrim, 2 = Solstheim) calibrada con las ciudades del mapa de papel por mínimos cuadrados:
  `videos/tes_misiones_imperdibles/_coords_uesp.py` (error ≈ 3 % del mapa; los lugares de un DLC llevan sufijo: «Darkfall Cave (DG)»,
  «Last Vigil (DB)»). Revisión: `_prueba_mapas.py` (último cuadro de cada mapa en un mosaico). Primer uso: 15 de 25 misiones.
- **Cuándo (lo decide el agente al leer el guion, en el mismo plan que los MG nuevos; antes 1-4 por video, ver la regla de arriba):**
  1. **Ruta de misión**: la voz cuenta dónde empieza, por dónde se pasa y dónde acaba → **pantalla completa** 6-10 s, un lugar con
     nombre por cada sitio que la voz nombra (la ruta llega cuando lo dice).
  2. **«¿Dónde está?»**: un secreto, jefe, objeto o PNJ escondido que el espectador querría ir a buscar → **ventana** 3-5 s
     (`ventana=True`, sobre el clip, a la derecha) con 1-2 lugares; con un solo lugar no hay ruta: su marcador late.
  3. **Viajes del lore** (de dónde a dónde marchó un ejército, un exilio, una persecución) → pantalla completa.
  NO va si el guion no da geografía, ni cuando el clip de ese beat ya enseña el sitio con su nombre. Mientras hay mapa, nada de
  tarjetas a la derecha (`x=.72`) si es ventana; las pegatinas siguen (abajo a la izquierda) y se dibujan ENCIMA del mapa a pantalla.
- **Mapas = imagen REAL del juego** (nunca dibujada por código ni pintada en Flow; si no hay mapa real decente, no hay mapa).
  Guardar en `videos/<v>/mapas/<slug>.jpg|png` y la URL en `mapas/_fuentes.txt`. Fuentes probadas el 23-oct-2026:
  | Juego | Fuente | Notas |
  |---|---|---|
  | WoW | `wow.zamimg.com/images/wow/maps/enus/original/<id zona>.jpg` (id de `wowhead.com/classic/zone=<id>`; Elwynn = 12) | 1022x668 (la cámara amplía ≤ 1,6x de más: se ve bien, es pintura). Las coordenadas de Wowhead de PNJ/misiones (x, y en %) ≈ fracción /100 en esa imagen; confirmar en la rejilla |
  | Elden Ring | eldenring.fandom.com `File:ER Region Map <Región>.jpg` (4700 px) · mundo entero `ER Lands Between Map.jpg` (9644 px, con `recorte`) | Los `Map … MENU Knowledge` son el objeto «fragmento de mapa», NO el mapa |
  | Skyrim | UESP (`en.uesp.net/w/api.php?action=query&list=allimages&aiprefix=SR-map-`): `SR-map-Skyrim.jpg` (papel del juego, 2048) · `SR-map-<Comarca>_Hold.jpg` | `SR-map-All_Holds.jpg` es el político a colores (no el del juego) |
  | Gaming | la wiki del juego en Fandom (`list=search&srnamespace=6&srsearch=<juego> map`); Zelda OoT: `TheLegendOfZeldaOcarinaOfTime map.png` (1980x1440, ilustrado) | vgmaps.com tiene mapas cenitales hechos de capturas |
- **Mapas de continente de Wowhead (24-oct-2026)**: `.../maps/eses/original/-2.jpg` = Terrallende, `-5` = Rasganorte, `-4` = el cosmos
  (Azeroth/Draenor), `-7` = Pandaria. Los ids `3` y `4` son ZONAS (Tierras Inhóspitas y Las Tierras Devastadas): MIRAR cada mapa
  bajado antes de usarlo. **Video con 100 paradas** (`wow_100_curiosidades_tbc_wotlk`): un mapa general a pantalla en la intro
  (solo inicio y meta con nombre: el mapa ya pinta las zonas; con 8 rótulos se amontonaban) y una VENTANA de 4-6 s por parada
  (helper `parada()` en su efectos.py: zona + «N.º n» + foto), con ruta corta cuando la voz va de un sitio a otro. Coordenadas
  dudosas: `{{coords|x|y|zona}}` en el wikitexto de Wowpedia (`prop=revisions`) del PNJ. Un recorrido largo con solo inicio
  y meta necesita `traza=99` (si no, cada tramo se dibuja en 1,7 s y la ruta sale de golpe al final).
- **Coordenadas**: `python nucleo/mg_mapa.py rejilla videos/<v>/mapas/<slug>.jpg` → `<slug>_rejilla.jpg` con rejilla cada 0,05
  (MÍRALA y lee x, y de cada lugar). `puntos`: `(x, y)` = punto de paso sin nombre (hace que la ruta siga el camino del mapa:
  pon 1-3 entre lugares para no cortar montañas ni mar) y `(x, y, "Nombre"[, "inicio"|"paso"|"meta"|"peligro"])`. Nombres
  como los dice la voz (es-MX oficial: Villanorte, Villadorada, Páramos de Poniente, Necrolimbo, Carrera Blanca, Robledal…).
- **Temas** (`TEMA_MAPA` en efectos.py): `wow` = rayas amarillas que avanzan + «!» de misión al inicio y «?» de entrega en la meta,
  Georgia oro con contorno negro, título como el rótulo de zona · `er` = hilo dorado de la guía de gracia con chispas que corren,
  marcadores de Sitio de gracia, Garamond sobre banda negra difusa · `tes` = puntos hueso con sombra, marcador de misión de Skyrim
  (triángulo invertido que flota), Bahnschrift Condensed espaciada · `gaming` = bolitas miel que brotan con rebote y pines
  (plataformas de Rare) · `zelda` = puntos dorados, triángulo dorado en la meta, Engravers MT. **Juego nuevo de Crónicas del
  gaming = tema nuevo en `TEMAS`** con los colores/letra de la interfaz de ESE juego (marcadores en `_marcador`).
- **Animación**: la cámara empieza cerca del primer lugar y se abre a medida que la ruta avanza (`ajuste` .30 = cuánto enseña la
  ruta entera desde el principio), respira y deriva despacio (nada quieto); la ruta llega a cada lugar en su `marca`; el marcador
  rebota, su nombre busca un hueco libre (fuera del título y de otros nombres; si no hay, no se pone); la meta y los `peligro`
  emiten un anillo que late sin parar. Título arriba al centro (zona + `sub`, p. ej. «Misión: Desatado»); la ruta se encuadra
  DEBAJO de él. Rendimiento: 0,1-0,2 s por cuadro; la imagen se carga en el primer cuadro (perezoso).
- **Revisión**: `MP.hoja(fn, dur, marcas, "previews/mapa_<slug>.jpg")` antes de `fx`, y luego `fx hoja`. Cazar: lugar fuera del
  sitio real (coordenada mal leída), nombre pegado al título, ruta que cruza mar/montaña (faltan puntos de paso), ruta tan larga
  que no cabe (la cámara la sigue y los primeros lugares salen de cuadro: usar un mapa de región o partirla en dos).
- Prueba del kit (23-oct-2026): Elwynn (wow), Necrolimbo de la Iglesia de Elleh al Castillo Morne (er), Helgen → Robledal →
  Carrera Blanca (tes), Hyrule de OoT (zelda y gaming en ventana). Aún sin estrenar en un video.
- **FOTOS EN EL MAPA (el usuario, 23-oct-2026, al ver `wow_objetos_raros`; REGLA para TODO mapa de CUALQUIER canal):** «cuando
  salgan escenas de mapa, muestra también fotos del objeto, lugar o personaje del que se habla en el momento; por ejemplo, cuando
  dice que tienes que juntar ciertos ítems, al mencionarlos mostrar una foto de él, para que el mapa se sienta aún más dinámico».
  En cada lugar/paso con nombre va su foto como 5.º elemento del punto: `(x, y, "Nombre", tipo, foto)` en `mg_mapa.mapa` y
  `(x, y, rótulo, sub, foto)` en `mg_wow.ruta`. foto = imagen REAL (pegatina de la wiki, ruta .png/.jpg) o `"ico:<ícono>"` (ícono
  real de Wowhead para objetos: ingredientes, fragmentos, llaves). Sale junto al marcador con rebote cuando la voz lo nombra, en
  el primer hueco libre (esquiva título y nombres), y se va cuando la ruta llega al siguiente; la del premio se queda. El rótulo
  del paso dice el NOMBRE OFICIAL del objeto (tooltip es-MX: «Madera de roble de Piedrablanca», «Gema kor corrupta»). Sin imagen
  real de ese paso, `None` (nunca una inventada; p. ej. los objetos del ritual del Corcel nefasto no existen como ítem).
- **`mg_wow.ruta` (`wow_objetos_raros`, 23-oct-2026)**: variante de Warcraft hecha antes de `mg_mapa` — mapas de Wowhead con
  rótulos en español (`.../classic/maps/eses/original/<zona>.jpg`; `-1` mundo, `-3` Reinos del Este, `-6` Kalimdor sin `eses`),
  pines rojos numerados, línea punteada dorada con marcador que viaja, medallón del premio con halo (verde en la última marca),
  rótulos de los 2 últimos pasos. Rutas entre continentes en el mapa del mundo: centro de cada zona en su mapa de continente →
  mundo con `kal()`/`ek()` (ver `videos/wow_objetos_raros/efectos.py`). Mismo video: `forja` (receta de un legendario: los
  ingredientes vuelan al medallón, que estalla en naranja) y `sorteo` (5 000 casillas de intentos y UNA dorada: 0,02 %).

## Crónicas del gaming con este motor (Nintendo/retro; primer video `banjo_tooie`, 19-oct-2026)
- **VOZ desde el 12-nov-2026 (el usuario): ElevenLabs «Carlos Aguilar» `8MeTTgXVwMEhRVfblXOj`, grave y potente** (pidió una voz «grave
  y profunda como la del Profeta» tras las quejas de la voz IA; muestras en `videos/_muestras_voz_gaming/`). **ES LA VOZ POR DEFECTO DEL
  CANAL, SIN VOTACIÓN NI MENCIÓN DE LA ANTERIOR (el usuario, 26-nov-2026, al ver `oot_mitos_reales`: «ya mejor vamos a dejar en el canal
  esta nueva voz, ya sin mencionar la anterior»).** Nada de placa «VOZ NUEVA», pedacito de Hope ni «¿voz nueva o la de antes?» (el plan
  de votación del 12-nov queda anulado). Referencia para `tts_select`: `videos/_muestras_voz_gaming/05_carlos_aguilar.mp3`. Primer video:
  `videos/oot_mitos_reales/`. Lo de abajo sobre Hope/Sarcastica es historial.
- **El canal VUELVE a Nintendo/retro** (el usuario, 19-oct-2026; el terror CRT queda como especial) con la fórmula de Warcraft/Tamriel/
  Runa: historia + lore + lista de 10 secretos «QUE IGNORASTE», ~12-13 min, voz **Chatterbox `Sarcastica`** + `FONETICA` (Banjo →
  Bányo, Kazooie → Kazúi, Tooie → Túi, Jiggies → Yíguis, Jinjos → Yínyos, Gruntilda → Gruntílda…), `sufijo=""` y consultas completas.
- **Kit `nucleo/mg_gaming.py`** (estilo N64: Cooper Black, chocolate y miel, todo entra con REBOTE): `puesto(num, titulo)` (medallón con
  el número + cinta que se ajusta al título), `ficha(titulo, texto, tipo)` (cuadro de diálogo; *asteriscos* = miel), `linea_tiempo(hitos)`
  (un hito por marca; el último late en rojo), `swop()` (Stop 'n' Swop: memoria que se vacía, Nintendo lo tacha, «XBLA 2009» lo enciende),
  `jinjos()` (9 familias 1..9 = 45 + la gris «SHOULDN'T BE HERE»), `concurso()` (pesas de una tonelada que caen). Pegatinas con
  `mg_tes.pegatina` de `banjokazooie.fandom.com` (API `prop=pageimages` / `list=allimages`). Arial Rounded NO trae «·» (sale un cuadro):
  el kit lo cambia por «/».
- **Clips de N64 = serie Ninbanyan de Switch Online (1080p60, 44 partes nombradas por zona) con `{"url","desde"}`**. Para el segundo
  exacto: bajar la parte a 360p y hacer una hoja propia con OpenCV (un cuadro cada 6-25 s con el segundo impreso); 7 partes miradas
  bastaron para ~90 beats. Las escenas de video van en 4:3 dentro del MARCO de NSO (degradado gris + «P1», no negro): medirlo por
  columnas que no cambian en el tiempo (desviación < 4 en 3-4 cuadros) → `recorte_por` .145 (quita marco y franjas a la vez, 16:9).
- **El motor exige ≥ 720p** (`bv*[height>=720]`): los videos SD (KaiLightDark, ChrisPTY507, LerakoLanche, N64 Database) fallan con
  «Requested format is not available»; buscar otro en HD (illustrious rocket 720p tenía cartuchos vivos, llave de hielo, caja de hielo,
  Humba y dragón en un solo video).
- **Créditos del juego = tarjetas de ~7 s separadas por negro**: no caben en un beat de 8-10 s (el MASTER los cazó). Fundidos al final del
  clip: medir el brillo por segundo de cada clip rehecho (`cv2`, media < 20 = negro) además de `blackdetect` sobre el MASTER.
- YouTube: ~110 descargas en la sesión → 429 y luego «not a bot»; un reintento automático cada 5 min (script con los ids pendientes)
  lo resolvió en la primera vuelta ~40 min después.
- **MARCOS PINTADOS EN FLOW, no paneles dibujados por código (el usuario, 22-oct-2026, `zelda_oot`: «esos cuadros de texto se
  ven muy poco trabajados… puedes apoyarte de Flow para obtener mejor calidad»).** Los paneles de `mg_gaming` (rectángulo chocolate
  con borde miel) se veían planos. Receta nueva: `prompts.json` con piezas de interfaz SOBRE BLANCO (tablilla de piedra con marco
  de oro, pergamino con rodillos, medallón, cinta de terciopelo, tablero de templo con cresta, sello de cera, cartucho con etiqueta
  en blanco, letrero de madera, botones del mando) con una FICHA común («hand-painted video game interface asset… isolated on a
  plain flat pure white background… No text, no letters, no numbers, no runes») → `flow_integrado.py paquete` → Flow en el
  navegador integrado (Nano Banana 2.1, 16:9, x2 = 0 puntos; 9 prompts en ~2 min) → bajar con numeración 901+ → `ui/` →
  `python nucleo/recortar_ui.py pieza.jpg pieza.png [--partes N]` (quita el blanco CONECTADO al borde, conserva el interior
  claro de pergaminos/etiquetas). Kit **`nucleo/mg_zelda.py`**: `nueve()` escala sin deformar esquinas ni la cresta central
  (márgenes en `CORTES`), `brillo()` = destello que barre el oro al entrar, sombra suave, Engravers MT (títulos grabados) + Book
  Antiqua negrita; `puesto`, `ficha(piel="piedra"|"pergamino")`, `linea_tiempo`, `ocarina`, `paradoja`, `versiones`,
  `tres_lineas`. Para otro juego: mismas funciones, otras piezas (cambiar la FICHA de Flow a la estética de ese juego).
- **REGLA NUEVA (el usuario, 22-oct-2026, al ver la ficha «Carrera de obstáculos» de zelda_oot): FICHAS TRANSLÚCIDAS, nunca
  carteles opacos que cubran tanta pantalla y tapen el video.** Modelo: las de Crónicas de Tamriel (`mg_tes.objeto`/`mision`: humo
  negro difuminado, separadores finos, tipografía de la interfaz) — «los de Tamriel son los mejores» — pero ADAPTADAS a cada juego,
  no recicladas de Skyrim. Para el siguiente video: diseñar la versión translúcida con la interfaz de ese juego; las piezas de Flow
  solo como adorno pequeño (filigrana, icono, separador), y los MG grandes con panel translúcido. zelda_oot salió con las
  tablillas opacas (ya renderizado).
- **Lecciones de `zelda_oot` (22-oct-2026, 111 beats, 15:56):**
  - **Plan de clips por FRASE antes de los beats** (`videos/zelda_oot/plan_clips.py`): hojas de contacto propias a 360p de las partes
    de una serie limpia (ZeldaCentral NSO 1080p60), un cuadro cada 15 s con el segundo impreso → lista (id, segundo) por frase →
    `busquedas.json` sale solo al terminar `beats`. 111 clips con 21 rehechos en total (vs ~40-50 % en Warcraft/Tamriel).
  - **Medir el BRILLO de todos los clips (un cuadro cada 0,3 s, media < 14) ANTES del render**: `blackdetect` sobre el MASTER no
    caza negros de 0,3-0,6 s tapados por transiciones o efectos, y cada vuelta cuesta un render de ~35 min (aquí hubo 3 renders).
    Los fundidos están DENTRO del clip (fin de cinemática, cambio de zona), no solo en los bordes.
  - Fuentes que ensucian: videos con rótulo de título al principio (SoupyGhost «Gossip Stone behaviors…»), comparativas con texto
    gigante («And last but not least»), TV grabada con cámara, marca IGN en esquina, videos de UNA imagen fija (pentagrama del molino).
  - Clips cortos de fans (40-100 s) con `{url, desde}`: bajar `yt.min_s` a 30 en guion.py.
  - `medir_marco.py`: el marco NSO da 0,131; escenas casi quietas lo inflan (0,2-0,34) → fijar 0,131 para toda la serie NSO.
- **Video 3 `majora_mask` (23-oct-2026): FICHAS TRANSLÚCIDAS con la interfaz del propio juego (cumple la regla del 22-oct) —
  kit `nucleo/mg_majora.py`**: `ficha` = el cuadro de diálogo de N64 (negro translúcido con borde difuso, texto que se escribe
  letra a letra, *resaltado* rosa como los nombres, triángulo verde de «siguiente»); `puesto` = el cartel «Amanecer del primer
  día» (serifa blanca con tracking + «-título-»); `reloj` (el reloj de 3 días del HUD con sol/luna y «Quedan N horas»), `ciclo`
  (bucle Día 1 → … → Canción del Tiempo), `horario` (cuaderno de los Bombers), `rejilla` (las 24 máscaras con sus íconos reales →
  la especial), `almas` (retrato real que se funde en su máscara), `pegatina` con píldora translúcida. Para otro juego: misma
  receta, la interfaz de ESE juego (su caja de diálogo, su cartel de zona, su HUD). Tema de mapa nuevo `"majora"` en mg_mapa.
  - **Música OST** (regla del 23-oct): `armar_musica_ost.py` con las secciones por id de escena (lee los t0 de timeline.json);
    para Nintendo no hay canales «- Topic»: lista «Complete Soundtrack» de Nintendo Music Archive (audio original de N64).
  - Plan de clips por un AGENTE que mira las hojas propias (`escanear.py` = 360p + hoja cada 15 s con el segundo impreso) y
    escribe busquedas.json directamente: 107/107 a la primera (1 rehecho por ser una pantalla quieta). ZeldaCentral mete su
    animación del canal también A MITAD de algunas partes, y tras cada Canción del Tiempo hay ~20 s de espiral/blanco/negro.
  - Pegatinas: `bajar_pegatinas.py` (API imageinfo de zelda.fandom.com por nombre de archivo `MM_<X>_Artwork.png`); los íconos
    de máscara son de 32 px: para pegatinas usar `MM3D_<X>_Model/Render.png`, los íconos solo en la rejilla (NEAREST).
  - Miniatura Flow por Chrome: bajar con el menú «Más opciones → Descargar → 1K» (va a Descargas sin diálogo); el fetch a
    localhost desde Flow lo bloquea la CSP y el canvas queda «tainted».
- **`bt_jiggies_crueles` (23-oct-2026, 80 beats, 11:30): PRIMER kit TRANSLÚCIDO del canal, `nucleo/mg_banjo.py`** (la regla del
  22-oct aplicada): humo chocolate de bordes difuminados (no caja), filetes miel que se desvanecen con un panal al centro, Cooper
  Black miel con contorno + Arial Rounded crema. `puesto(num, titulo, jiggy)` = el Jiggy REAL de la wiki girando sobre su eje
  (ancho = |cos|) con el número; `crueldad(n)` = medidor en panales como la barra de vida del juego (sale al irse el puesto, arriba
  a la derecha); `ficha` translúcida. MG del guion: `marcador` (puntos con dos metas: página de Cheato / Jiggy + reloj),
  `contrarreloj` (n objetivos que caen con reloj; remate BOOM o gas tóxico; `hasta` < 1 = no te da tiempo), `carrera` (Canary
  Mary: acelera si te pegas, acelerón final, el truco), `recados` (problema → solución, ✓, premio y sello «NO»), `cadena`.
  Probar cada MG con marcas SIMULADAS en varios instantes (script propio sobre un cuadro de gameplay) antes de `fx hoja`: así
  salieron las etiquetas de metas encimadas (40/50 de 60) y los tamaños chicos (dinamita, carrera, cadena) sin gastar un render.
  - **Ninbanyan con widescreen (NSO, «Widescreen» en la Parte 1)**: sin marco gris → `recorte_por` vacío; las cinemáticas traen
    una franja negra arriba fina, aceptable. Los cuadros de la serie (360p, un cuadro cada 4-15 s) dieron el segundo exacto de los
    80 beats a la primera (`plan_clips.py` por BEAT, no por frase); solo 3 rehechos (2 con negro de túnel/fundido, 1 de lona).
  - **Brillo de TODOS los clips antes del render** (media < 14 cada 0,3 s): cazó el túnel del tren (P26 @150) y el fundido de la
    pantalla de totales (P26 @280).
  - **Música**: no hay álbum oficial de Banjo-Tooie en «Grant Kirkhope - Topic» (solo Re-Jiggyed de BK); se usó el ripeo del
    juego de «Video-Game OST HQ» (`armar_musica_ost.py`, una pista por puesto: «Racin' With Mary», «Ordinance Storage», «Vs. Mr. Patch»…).
  - **Sin mapa**: el único mapa real de Isle o' Hags es el pergamino del manual, sin nombres; no se ubican los sitios con certeza
    → `recados` con fotos reales en vez de un mapa con posiciones inventadas (regla: sin mapa real decente, no hay mapa).
  - **Miniatura**: la wiki de Banjo (static.wikia.nocookie.net) tiene CORS abierto → collage de los renders en un `<canvas>`
    dentro de la página de Flow y pegado sintético como ingrediente; salió bien a la primera (`prompt_miniatura.md`).
  - Voz Hope: Whisper escribe «Zubas/uvas», «Umba Umba», «Cheeto», «Scrooge» → tolerancias; la única mala real fue «Dentro, Banjo»
    leído «Ventro» (dos palabras que empiezan igual): reescribir la frase, no repetir la semilla.


### Lecciones de `mario64_secretos` (30-oct-2026)
- **Kit `nucleo/mg_mario64.py`:** diálogo translúcido, rótulo de selección de estrella, HUD y 7 MG (mando, reloj_ttc, agua, boton_a, bit, estrellas, linea_tiempo) + tema de mapa `mario64`. Mapas de VGMaps (2-3 k px con rótulos); los del DS en la wiki son de 128-255 px.
- **`medir_brillo.py` sobre el clip REAL, no sobre una copia:** `bajar` no fuerza keyframes, así que el tramo real empieza en otro punto que una bajada de 360p del mismo segundo (dos clips «limpios» en 360p salieron con negro de 0,3-1,5 s). Bucle que funciona: corregir `desde` → `bajar <id> --rehacer` → medir → repetir. De 20 marcados, 5 eran oscuros a propósito: mirar el cuadro exacto antes de rehacer.
- **Rótulos de secreto y ficha:** comprobar en `fx hoja` que no caen sobre un diálogo del juego (el rótulo arriba chocó con el de Bowser en el 081): se corrige moviendo el clip, no el rótulo.
- **Antes de cambiar la `url` de un beat, mirar `plan_clips.py`:** un longplay de 4,5 h tiene varias fuentes casi iguales; al rehacer con otra `url` el segundo apunta fuera del video y `bajar` dice `ok` sin dejar archivo (el aviso real es `148/149 clips`).
- **Render en segundo plano y PC suspendida:** el proceso sobrevive y sigue al despertar; el salto en los segundos del log no es un error.

### Lecciones de `bt_mundos_ranking` (30-oct-2026, 170 beats, 24:22, el más largo del canal)
- **`bajar` TRUNCA los clips con audio** (`ambiente_por` > 0): 29 de 36 salieron 2-8 s cortos y `medir_brillo` los vio como negro. Script del video `dl_amb.py` (baja video y audio por separado con corte exacto). Sin arreglar en `secuencia_yt._bajar_tramo`; si un clip con ambiente se rehace con `bajar --rehacer`, vuelve a truncarse. Comprobar DURACIÓN además de brillo.
- **Mapas de gaming = guías oficiales escaneadas de archive.org** (PDF 600 DPI + pymupdf `get_pixmap(dpi=300)`): 9 mapas con rótulos originales, mucho mejores que el manual. Traen flechas y páginas de la guía: se ven como «mapa de la guía oficial», con ese subtítulo. Los pergaminos de manual NO traen nombres: nada de ubicar mundos ahí; las conexiones del cierre van en `mg_banjo.conexiones`.
- **Kit `mg_banjo` ampliado:** `egg` (contador de Easter eggs en la esquina: da ritmo en un video largo; con mapa a pantalla bajarlo a y=.27 o choca con el título), `cuatro_listas`, `ruleta`, `codigos`, `conexiones`, `ficha_mundo`.
- **Verificar en imagen ANTES de grabar** (agente con hojas, tabla de datos con el texto exacto leído): salvó 4 datos falsos (rocas fálicas, letrero de trituradoras, Jiggy partido, «a Rare date») y mejoró varios («A BEAR STOLE ME GLORY…», errata «SLIGHTY»). Lo que solo se ve en otra versión se dice en voz y lleva rótulo (`xbox()`).
- **Whisper y nombres ingleses:** 41 de 130 frases rechazadas, todas falsas alarmas (Mr Doctor Boy, Cheeto, Hellfire). Comparar `textos.json` con `eval.json` por diferencias de palabras y fijar `CER_MAX_POR_FRASE` con la CER + .0015; `TAIL_MAX_POR_FRASE` para las que hablan hasta el final si la transcripción termina bien.
- **Plan de clips y corrección por AGENTE (sonnet):** ~260 mil tokens cada uno fuera del hilo principal; 170 beats a la primera y 17 clips arreglados.
- **Disco:** un video de 24 min no cabe en E: con 3 GB libres: cambiar `salida/` y `segmentos/` del video a carpetas reales en C: antes del render (quitar la junction con `cmd //c rmdir`).
- **Flow en el navegador integrado volvió a pedir bienvenida y política de privacidad el 30-oct** (dominio nuevo `flow.google.com`). Aceptarla es del usuario: no se acepta sola. Mientras tanto, miniatura provisional por código (`miniatura_provisional.py`).

### Lecciones de `spyro2` (31-oct-2026, 174 beats, 24:52, primer video de PS1 del canal)
- **Kit `nucleo/mg_spyro.py`** (cuadro de diálogo translúcido, gemas que giran, cifras doradas del HUD) con 22 MG; tema `spyro` en `mg_mapa` y en `peg_estilos`. `secreto()` = rótulo + contador `hud` de esquina «N/30» todo el secreto: da ritmo en 25 min y no cuenta como MG (nombre «aviso …»).
- **Capturas 1080p por URL directa** (`videos/spyro2/capturas.py`): `yt-dlp -g` + `ffmpeg -ss` da cualquier cuadro de un longplay sin bajarlo. El primer pedido a una URL recién firmada da 403: reintentar con 2 s de pausa. 33 capturas sirvieron para pegatinas, MG y personajes sin arte en la wiki (Brother Ned, Fisher, Murgen).
- **Solo existe un mapa real (la lámina de Avalar):** se reutiliza en ventana con la foto del nivel en cada mundo. Mapas de nivel no hay en ninguna fuente, así que no se inventan.
- **Cámara web de la única fuente de un dato** (prototipo, glitch): se tapa con una pegatina en esa esquina (`_tapa` en efectos.py) en vez de perder el dato. Mirar las hojas de los videos de fans antes: el agente no siempre lo descarta.
- **Copiar un script de otro video:** nunca dejar su ruta absoluta. `dl_amb.py` llevaba `AQ` fijo a bt_mundos_ranking y reescribió 33 clips de ese video; ya usa su propia carpeta. Además, en heredocs del Bash de esta PC `\\` se colapsa: para tocar rutas de Windows usar la herramienta Edit, no `sed` ni un heredoc. Comprobar con `grep` antes de lanzar.
- **`medios/` también es junction a E:** en videos nuevos, aunque no salga en `nuevo`; `du` da 0. Antes de un render largo mirar con `dir /AL` qué vive en cada disco.
- **Disco:** render de 24:52 = 1,1 GB + MASTER 1,2 GB + `salida/` y `segmentos/` en C:; bastan ~6 GB libres, no 12 como decía la cuenta vieja (47 min de render a 12 procesos).

### Lecciones de `n64_secretos` (31-oct-2026, 170 beats, 24:19, primer video de CONSOLA del canal)
- **Kit `nucleo/mg_n64.py`** (pizarra de grafito translúcida con la tira de cuatro colores, cubo del logo, Bahnschrift) con 18 MG propios; tema `n64` en `mg_mapa` (ruta plateada, cubos como marcadores) y en `peg_estilos`. Un tema nuevo de `mg_mapa` necesita entrar en la lista de `_etiqueta` (banda de humo) o pedirá `caja`/`filo` y fallará con `KeyError`.
- **Rutas de mapa a mano, nunca a ojo sobre la hoja:** las de Yoshi Valley salieron por encima de la roca. Receta: rejilla con coordenadas en fracción sobre el mapa entero y luego dos o tres zooms con rejilla fina de la zona; trazar el camino real (qué conecta con qué) y dibujar la polilínea sobre el mapa ANTES de `fx hoja`. Las listas de puntos van con nombre en `efectos.py` (`_VUELTA_LARGA`, `_ATAJO`, `_TRAMO_FINAL`, `_SALIDA`) para que dos rutas compartan tramos.
- **`bajar_pegatinas.py` con Wikipedia falla en accesorios y empresas absorbidas:** «Transfer Pak» y «Expansion Pak» redirigen a una página sin imagen y «DMA Design» a Rockstar North (sale el logo de Rockstar). Buscar en Commons (`list=search`, `srnamespace=6`) y en la wiki de fans (`gta.fandom.com` tenía el logo de DMA); los logos negros sobre alfa (CD, Digital Foundry) se ponen sobre blanco o desaparecen en el video. Mirar SIEMPRE la hoja de contacto de `pegatinas/`.
- **Clips con `ambiente_por`:** `bajar` los trunca; los 33 salieron cortos frente a su beat y se rehicieron todos con `dl_amb.py` (video y audio con el segundo exacto). Dos beats con el MISMO clip (011 y 082) delatan una descarga equivocada: compararlos en la hoja de brillo.
- **`ficha(a=("frase|fin", …))` puede resolverse a 0,03 s** si el ancla no se encuentra: en la lista de `fx` buscar FX de duración ~0 y pasarlos a `dur=`.
- **Un MG nuevo debe aguantar q≈0 y q≈1:** `mg_n64.calor` tiró la capa de `fx` al 70 % (barra con y1 < y0 al entrar). Antes de `fx`, llamar cada FX en sus instantes límite (inicio, inicio+1 cuadro, fin−1 cuadro, fin): 220 FX = 5 940 llamadas en segundos, frente a una hora de `fx` perdida.
- **`verificar` y cifras:** las frases con CER > 2 % eran todas cifras («300.000», «$199.99») o nombres en inglés escritos con `FONETICA` («Wide-Boy64» → «White Boy»). Antes de regrabar, oír la frase: si la voz está bien, no es error.

### Lecciones de `bt_50_secretos` (3-nov-2026, 173 beats, 24:49, «Los 50 SECRETOS de Banjo-Tooie»)
- **Si regrabas frases DESPUÉS de planear clips, los cortes de beats cambian** (aquí desde el beat 040 por 3 frases): no rehagas el plan;
  `plan_clips.py` guarda `beats_plan.json` (los beats sobre los que se planeó) y `remapear()` alinea las palabras con difflib: cada beat
  nuevo toma el clip del viejo donde cae su primera palabra, con `desde` corrido lo proporcional. Luego `FIJO` para los que no cuadren.
- **Negros dentro de los clips → `AJUSTE` de `desde` en plan_clips.py** tras `medir_brillo.py` (cartelas de créditos de 8,7 s entre
  negros: si el beat es más largo, recortar el clip a mano con `ffmpeg -ss` y dejar que `vel_clip` lo estire un poco).
- **Marcas de agua de otros canales y paneles (LiveSplit, «Capture taken») → `recorte_por` en tupla (izq, arriba, der, abajo)**; 4:3 con
  barras dentro de 16:9 = `(.125, 0, .125, 0)`. Mirar SIEMPRE las hojas de `medios` por esto.
- **`_huecos.py`** (en la carpeta del video): lista los tramos > 4 s sin pegatina/MG/pantalla/rótulo (los avisos no cuentan). Aquí 15
  huecos → 0 con 17 camafeos/abanicos/versus. Tras cada tanda nueva, `_bordes.py` otra vez (los rótulos NO los revisa: míralos en la hoja).
- **`fx` también pinta el Montaje del panel** (todos los tramos a 960 px, > 15 min en un video de 25): si el usuario solo verá el MASTER,
  `fx --sin-montaje`, y `mezcla` DESPUÉS de que exista `audio/fx.wav`.
- **`video --rehacer` no existe en el motor secuencia** (rinde TODO y pisa `salida/video_sin_audio.mp4`): para corregir un tramo, `video --tramo a-b --salida salida/_t.mp4` y empalmarlo sobre el MASTER con ffmpeg `trim` por cuadros (`start_frame`) + `-map 0:a -c:a copy`.
- La promesa «te lo enseño encima del mapa» no tenía imagen: buscar en el guion «te lo enseño / mira / fíjate» y comprobar que hay MG.

### Lecciones de `bt_jefes_ranking` (6-nov-2026, 169 beats, 24:10, «Los 10 JEFES de Banjo-Tooie»)
- **Ranking de consenso**: media de 7 listas reales (escala 1-10, desempate por cuántas lo ponen último), tabla en `investigacion_jefes.md`; la voz lo cuenta en el método y cada puesto dice «por qué está aquí» con lo que repiten las listas.
- **MG nuevos en `mg_banjo`**: `vida_jefe` (barra que se vacía golpe a golpe), `escalera` (el ranking que crece, el nuevo cae con rebote), `mira` (punto débil), `despiece`, `pociones`, `pedido`, `funden`, `fases`, `luna`.
- **Música por puesto = el tema «Vs.» de cada jefe** (Video-Game OST HQ: vs_coal, vs_woo, vs_weldar bajados aparte); «Escúchala» sobre la OST con `SUBE_DB` en el `post`.
- **Recreaciones Flow** (regla del 5-nov) con helper `recre()` en efectos.py: pantalla completa + ficha + marca «RECREACIÓN»; y `promesas.md` antes del render (147 promesas, 18 arregladas).
- 25 min con Hope ≈ 3 650 palabras. `_bordes.py` suelta memoria por FX (MemoryError con 300+ FX).

### Lecciones de `cod_villanos` (17-nov-2026, 122 beats, 17:31, «Cómo murió REALMENTE cada villano de Call of Duty», Expediente 141)
- **`video --rehacer` en SECUENCIA re-renderiza el video ENTERO** (no hay `segmentos/`): cada «tramo» tardó ~25 min. Para corregir varios encimados, un solo `video` completo.
- **Bucle de etapas en segundo plano = cortar al primer error** (`|| exit`; plantilla `videos/cod_villanos/_render_final.sh`, que además espera con `esperar_libre.py`). Un `video` que cayó por RAM borró `video_sin_audio.mp4` y el `final` siguiente pisó el MASTER bueno con 73 s de video.
- **`bajar` sigue truncando los clips con `ambiente_por`** (4 de 7 citas: la del teléfono de Al-Asad, 2,8 s para un beat de 12 s). Tras `bajar`, comparar duración de cada clip con su beat y rehacer los cortos con `dl_amb.py` (copiado al video; el formato de video ahora cae a `bv*[height<=1080]` si no hay 720-1080 en avc1). Y `ambiente_por` va ANTES de `bajar` (si no, bajan sin audio).
- **Al alargar una cita, mirar la COLA** (`previews/citas_cola.jpg`): el tramo nuevo puede llegar al disparo. Aquí no: Al-Asad sigue sentado al final del beat.
- **Promesas: medir el SEGUNDO de cada una con el timeline** (`ancla()` sobre `timeline.json`) y sacar 5 cuadros desde ahí; la hoja con el «s» aproximado de `promesas.md` dio 6 falsos ✓. Fallaban porque el clip era de la misión correcta pero del MOMENTO equivocado (Endgame en la tormenta en vez de la cascada, Dust to Dust en el helicóptero en vez del cristal, One Shot One Kill en la huida en vez de la mira). Arreglo: bajar 360p del video fuente, hoja cada 3-5 s y `bajar N --url … --desde` al segundo exacto. Si el momento trae algo que no se enseña (el cuerpo colgado de Makarov), recorte con ffmpeg a la zona que sí (el encendedor).
- **MG nuevos de `mg_cod`:** `C.acta` (acta de defunción con foto, causa, filas y sello por estado) y `C.bajas` (tablero de villanos por saga que se van tachando). El helper `acta()` de `efectos.py` calcula sus marcas desde su ancla (una fila cada 0,45 s), así el sello nunca cae fuera del tramo; el acta empieza en una frase POSTERIOR a la de la ficha/espejo anterior para no encimarse (hoja final: acta de Irons sobre «Artificial»).
- **MG nuevos de `mg_cod` (3-dic-2026, `cod_villanos_zombies`, R48):** `C.misteriosa` (la Caja Misteriosa reparte finales: ruleta de siluetas y la tarjeta de cada villano cae en su marca; efectos Éter / chip / tentáculo / bufanda), `C.bobina` (bobina de cine + frasco de almas; `modo="banda"` en y≈.80), `C.remitente` (carta en bolsa de pruebas: la firma se tacha y aparece el autor real; RECREACIÓN siempre visible), `C.rastreo` (trayectorias Luna ⇄ Tierra con testigo «● AL AIRE», rebobinado VHS y cierre en minimapa sobre el clip), `C.operador` (de restos a operador jugable: escuadras sobre el cuadro real, sello de ARCHIVO, fundición, menú OPERADORES y barra de jefe) y `C.sensor` (sensor de latidos con portal en 4 apariciones vivo / registro / apagón / emergencia; el ÚNICO con apagón CRT + clic + «SEÑAL PERDIDA»). Catálogo en la cabecera de `nucleo/mg_cod.py`; hojas en `videos/cod_villanos_zombies/previews/anim_nueva_*.jpg`; pruebas en `videos/cod_villanos_zombies/_prueba_anim_nuevas.py`. Lección: a 640 px las letras de < 26 px no se leen; los paneles a cuadro entero miden ≥ 1200 px de ancho y los camafeos ≥ 120 px.

## SONIDO ORIGINAL del juego (el usuario, 26-oct-2026: Warcraft, Tamriel, Runa Caída y Crónicas del gaming)
«Cuando sea necesario mete sonidos de Zelda original y música… cuando salen partes donde conviene escuchar la música, o los gritos
de Link y SFX de Zelda; aplica esas reglas también en Tamriel, Warcraft o Runa Caída.» Primer uso: `videos/oot_remake_cambios/`.
- **SFX DEL MISMO JUEGO (el usuario, 29-oct-2026): «siempre que se pueda, SFX del mismo juego también».** Además del audio del
  clip, los efectos de sonido del video (aviso de misión, ficha, pegatina, mapa, sello, golpe de un MG) salen del JUEGO del que se
  habla, no de ElevenLabs ni sintetizados: los sonidos de interfaz y de mundo del juego (Skyrim: «Misión iniciada / completada»,
  subir de nivel, descubrir un lugar, gritos, abrir el diario, monedas; WoW: misión aceptada/completada, subir de nivel, botín;
  Elden Ring: gracia descubierta, objeto obtenido, «ENEMY FELLED»), bajados con yt-dlp de videos «<juego> sound effects / UI
  sounds» limpios (sin voz, se comprueba con Whisper) o recortados del audio de los propios clips, guardados en
  `nucleo/datos/sfx_juego/<juego>/` y catalogados en la biblioteca de SFX para reutilizarlos sin repetir el mismo en el canal.
  Solo si el juego no tiene ese sonido, ElevenLabs con `SFX_ELEVEN`.
- **Qué beats:** los que enseñan algo que SUENA y la voz lo nombra: la música del juego cuando se habla de ella, una canción que
  se toca (ocarina, laúd), gritos/voces del personaje, golpes y saltos, una maldición, el cartel de una zona. ~1 de cada 4 beats;
  el resto sigue mudo (dos músicas a la vez = ruido).
- **Cómo:** `SECUENCIA["ambiente_por"] = {"scene-050": .9, ...}` (0,5 ambiente, 0,8-0,9 cuando el sonido ES el punto) con
  `ambiente=0.0` general → `python fab.py <v> bajar 50,51 --rehacer` (con volumen > 0, `secuencia_yt._bajar_tramo` baja
  `bv+ba` y conserva el audio en AAC) → la OST se APARTA −14 dB en esos beats (`armar_musica_ost.py`, `APARTA_DB`, rampas de
  0,5 s) → `python fab.py <v> ambiente` (audio/ambiente.wav, nivelado) → `mezcla` lo pone bajo la voz con ducking de 5 dB.
  **Volumen del clip de fondo (12-nov-2026, `tes_builds_rotas` v3, el usuario: «se escucha muy fuerte el sonido del video
  original… se escucha mal»):** con la voz HABLANDO encima, 0,8 deja el clip al nivel de la voz (−18 dB frente a −16 de la mezcla).
  0,8-0,9 solo con la voz CALLADA (`post`); con voz encima ≤ 0,45 (≈ 5 dB bajo la mezcla) y medir por segundo `audio/ambiente.wav`
  contra `audio/final.wav` en cada beat con `ambiente_por`. Si el clip no aporta un sonido que la voz nombra, sin `ambiente_por`.
  **QUÉ se sube en los silencios (el usuario, 12-nov-2026: «sí me gusta que subas la música de fondo cuando el narrador se guarda
  silencio, pero en esta ocasión no es música, es como un tráiler o algo así, no se escucha chido»):** subir el clip con la voz
  callada SIGUE valiendo, pero solo si lo que suena es MÚSICA del juego o SONIDO DEL JUEGO que valga la pena oír (grito, golpe,
  diálogo del personaje). Audio de tráiler o de video EDITADO (narración, golpes y «whoosh» de edición, música ajena, voz de
  youtuber, el montaje de un «Top 10») NO se sube: ese beat va sin `ambiente_por` y en el hueco suena la OST del canal. Revisar
  TODOS los `ambiente_por` con ese criterio (oírlos o Whisper `_sonido_original.py habla` + mirar el título: «Top 10», «compilation»,
  «trailer», «montage» = fuera).
- **Narrador encima** (demos de desarrolladores, tráileres «overview», guías): Whisper sobre cada clip con audio; si habla
  alguien, Demucs `--two-stems vocals` y el clip se queda con `no_vocals` (`videos/oot_remake_cambios/quitar_narrador.py`),
  y Whisper otra vez (debe salir «sin habla»). En oot_remake_cambios 10 de 21 clips traían la voz en inglés de la demo.
- **A un clip YA APROBADO no se le rebaja con `bajar --url --desde` (27-oct-2026, `wow_100_curiosidades_tbc_wotlk`):** con
  `+ba` yt-dlp corta el tramo en OTRO keyframe (video que empieza segundos después que el audio) y 11 de 12 clips salieron con
  otra imagen o de 1 cuadro. Para sumarle el sonido sin tocar la imagen: `_sonido_original.py alinear <carpeta de aprobados>`
  (baja el tramo con audio y margen, busca por imagen dónde empieza el aprobado y le pega el audio de ese instante; dif < 8 =
  mismo cuadro). Antes copia los aprobados de `medios/_respaldo` (el más nuevo de cada beat). Luego `creditos` (el `--url` deja
  «fijado a mano» en fuentes.json), `habla` (Whisper: 2 de 14 traían narrador → fuera) y `nivel` (−52 LUFS = mudo → fuera).
  Elegir por el TÍTULO del clip: «Music Video», «LIVE», «No Commentary», cinemáticas; las guías casi siempre llevan narrador.
- **Pausas para oírlo:** el guion solo admite `post` por ESCENA y añadirlo re-corta TODOS los beats (85 en vez de 84, otros
  límites): decidirlo ANTES de `beats`/plan de clips, nunca después.
- **SI LA VOZ NOMBRA UN SONIDO, EL ESPECTADOR LO OYE (el usuario, 31-oct-2026, TODOS los canales; visto en `spyro2` y antes):**
  «cuando el narrador hace referencia a un sonido o invita a escuchar, es imprescindible que pongas un tramo del sonido, música, lo
  que sea… no importa que el narrador se quede callado». Toda frase que hable de un sonido («escucha la diferencia», «cada nivel
  suena a…», «usan el mismo tema musical», «la voz de Ripto», «le grita…», «la música de las demos», una canción, un grito, un
  ruido) lleva ESE sonido audible en ese momento: no basta el clip con `ambiente_por` bajo la voz si la voz lo tapa.
  - **Cómo:** al escribir el guion se marca la frase y se le da su tramo **con la voz callada**: `post` de 2-6 s en esa escena (se
    decide ANTES de `beats`, ver arriba), con el audio del clip a 0,9-1,0 y la OST apartada; comparaciones («la versión americana /
    la europea») = los dos tramos seguidos, cada uno con su rótulo. Música de un nivel que se nombra = esa pista de la OST sube en
    ese beat (no la del puesto). Voz de un actor = una línea suya del juego. Si no existe audio real de ese sonido, se reescribe la
    frase para no prometerlo.
  - **Verbos para quien OYE el video:** «sí, oíste bien», nunca «sí, leíste bien» (el espectador escucha la narración; «lees» solo
    para un texto que de verdad está en pantalla y es el punto, como el cuadro de diálogo del monje en `spyro2`).
  - **Aviso automático (`nucleo/chequeo_yt.py`, `sonidos`):** corre solo antes de `voz` en TODO video (con el texto del guion:
    lista las frases para decidir `post` + `ambiente_por` y los «leíste») y dentro de `chequeo`/antes de `video` (con timeline:
    marca cada frase cuyo beat o el siguiente no llega a `ambiente_por` 0,8 o que no deja ≥ 1,5 s de voz callada). A mano:
    `python -m chequeo_yt sonidos` desde la carpeta del video. Es pista de texto: «escuchar una disculpa» (figurado) sale y se
    ignora. En `spyro2` marcó las 16 frases de su tramo 5. Antes de renderizar, se oye cada una en la mezcla.
  - **Variante con PISTAS `voz=True` (2-nov-2026, `cod_mw4_secretos`):** si el sonido no está en el clip del beat (una línea de
    otro video, la música de otro juego), se corta a `sfx/s_<n>.mp3` y va en `PISTAS` con `voz=True, vol=1.0` anclado a
    «…|fin», con un hueco de voz ≥ duración del corte (medirlo en timeline.json). El aviso automático no cuenta estas pistas:
    sus avisos son falsos positivos. **Dos trampas que costaron un hilo:** (1) los cortes del hilo anterior salieron EN SILENCIO
    (−91 dB) sin que nada fallara: medir siempre `ffmpeg -af volumedetect` de cada `s_*.mp3` y el nivel de `audio/fx_voz.wav` en
    [ancla, ancla+dur] (debe rondar −20 dB, no −180). (2) `yt-dlp --download-sections` de audio empieza 6-10 s ANTES de lo pedido:
    no cortar por segundo fijo; alinear la envolvente (RMS cada 10 ms) del tramo verificado por Whisper con la descarga en alta
    calidad (correlación 1,00 = punto exacto) y normalizar el corte a −18 LUFS.

## Runa Caída con este motor (primer video `er_radagon_atrocidades`, 14-oct-2026)
> **EMPAQUE NUEVO desde el 26-nov-2026 (caída de CTR de la serie: Malenia 6,0 % → Rykard 3,9 %):** miniatura = escena del juego + 2-3 palabras del gancho de un puesto, color distinto al video anterior, 2 variantes y «Probar y comparar» desde el estreno; títulos rotando la forma. Detalle y datos: `canales/formula/runa_caida.md` § «PLANTILLA NUEVA» y § «DIAGNÓSTICO».
- **Fórmula del ×24,6** (`canales/formula/runa_caida.md`): «Las 5 … QUE IGNORASTE», **~6-7 min** (el ganador de Márika duraba 5:54;
  el usuario descartó el piso viejo de 12 min del sistema anterior) · gema del canal · sin patrocinio · puente al video de Márika.
- **VOZ NUEVA desde el 11-nov-2026 (el usuario): «el Profeta» de ElevenLabs** (`HNSF1CTQmub252yhXROX`, `eleven_v4_turbo`, stability .5)
  **PLANA**: nada de risas ni emociones alegres (`sin_etiquetas` con laugh/amused/chuckl/cheer/happy/excit/whisper…); a veces
  `[annoyed]`/`[growls]`. Escritura normal; **única FONETICA fija: `{"Miquella": "Miquéla"}`** (12-nov, el usuario: el Profeta decía «MÍ-que-lla»; el acento va en «que»: ミケラ, inglés mi-KEL-la). Arreglo sin re-render: regenerar SOLO esas frases con `voz --solo <keys>` (sin `--solo`, `voz` rehace la semilla 1 de TODA frase cuya s1 esté en `_descartes`: 11 tomas de más), `seleccionar`, estirar cada toma a la duración vieja con atempo (`videos/er_godrick_atrocidades/_ajustar_miquella.py`, ±3 %) y `mezcla` + `final`. Muestras en `canales/muestras_voz/runa_profeta/` (eligió la B). En el 1.er
  video (`er_godrick_atrocidades`) hay VOTACIÓN en comentarios «narrador anterior» o «nuevo profeta» (el que tenga más comentarios se
  queda): se OYE la toma real de Faraon (PISTA voz=True) con el MG `votacion` de mg_er. Medir a 7 días (comentarios de cada opción,
  % visto, subs por 1 000) antes de decidir. Lo de abajo (Faraon) queda como referencia del narrador anterior.
- **(Anterior) Voz Chatterbox `Faraon.mp3`** (`exaggeration=.55, cfg_weight=.3, temperature=.75`): lee a ~180 palabras/min (1 227 palabras =
  409 s de voz, video 7:22 con pausas). `voz --seeds 1 2` tarda ~25 min para 56 frases.
- **«Radagon» al INICIO de frase o tras pausa sale «Dradagón/Gradagón»** (la R inicial con FONETICA «Rádagon»): poner el nombre a
  media frase tras una vocal («Dice que Radagon…», «La forjó el propio Radagon…»). «Márika» en frase corta: Whisper escribe
  «Márica»/«marica» → CER_MAX_POR_FRASE .05 y elegir A MANO la toma con la tilde bien puesta (mover las otras a `voz/_descartes/` y
  quitarlas de `voz/eval.json`, o `seleccionar` revienta buscando el .wav).
- **Video largo (~20 min, `er_miquella_atrocidades`, 18-oct-2026):** 3 239 palabras = 1 120 s de voz = 19:55 a 80 BPM
  (≈ 2,9 palabras/s de voz; ~0,37 s de video por palabra). Cada puesto en DOS escenas (`p3`/`p3b`) para que Lyria no pase de
  175 s por escena. En la 1.ª ronda cayeron 51/141 frases y casi todas eran falsas alarmas (cola en frases largas, pausa
  larga tras punto, «Mohg» → «Moj/Mohawk» en Whisper): leer `voz/eval.json`, comprobar que la transcripción termina con las
  palabras del guion y fijar `CER_/GAP_/TAIL_MAX_POR_FRASE` a la mejor toma (`GAP_MAX_POR_FRASE` existe desde el 18-oct);
  regenerar solo los errores reales («restos» → «vestos», «rezaba» → «besaba»).
- **CORRECCIÓN (22-oct-2026, comentarios del Miquella publicado): «Moj/Mojé» y «Mikeya» NO eran falsas alarmas.** El público
  oyó «Miqueya y Mojé» y se burló («que la IA sea eterna», 3-4 comentarios de 32). **Causa:** Miquella se grabó el 18-oct y
  Chatterbox NO aplicaba `FONETICA` hasta el 20-oct (docs/voz.md): leyó la grafía real. Regla: si Whisper escribe un NOMBRE PROPIO
  distinto de la grafía del guion (`ll` → `y`, final `g` → `j/e`), es error real: regenerar o elegir la toma donde salga bien,
  nunca subir el CER. Grafías: «Miquella» → «Mikuéla» (en Ranni Whisper ya oye «Mikuela», sí funciona); «Mohg» con «Mog» suelta
  «Moj/Mojé» en Faraon: probar «Mog» a media frase seguido de vocal o «Móg» y comprobar en Whisper. «el Cornudo» es la traducción
  oficial de *Hornsent*: hace gracia pero es correcto.
- **Kit `nucleo/mg_er.py`** (interfaz de Elden Ring por código: Garamond `GARA.TTF`, dorado viejo, pergamino, paneles casi negros con
  filete dorado): `puesto` (banda negra a lo ancho estilo «ENEMIGO ABATIDO», `y=.80`), `descripcion` (ficha de objeto con icono real,
  *asteriscos* = dorado, el texto entra línea a línea; `x=.74, y=.30`), `mensaje` (mensaje del suelo en ámbar que se escribe solo),
  `doble_vida` (esquema de matrimonios que se funde en «RADAGON ES MÁRIKA») y `gemelos` (un solo dios que se parte en dos).
  Desde `er_miquella_atrocidades` (19-oct-2026): `hilos(centro, nombres, titulo)` (seguidores atados con hilos dorados; la
  última marca los corta y quedan enfrentados en rojo — úsalo dos veces: al presentarlos y al romperse el encanto, con todas
  las marcas en la misma ancla), `cosido(alma, cuerpo, resultado)` (dos círculos que se juntan con costura), `cruces(etiquetas,
  total=13)` (fila de cruces que se encienden con «Aquí abandono…»; `rojo_ultima` para el remate) y `triada(filas)` (columnas
  por marca; las anteriores se tachan y la última brilla). **Pegatinas en Runa Caída = misma regla que Warcraft**: imágenes de
  `eldenring.fandom.com/api.php?action=query&prop=pageimages&piprop=original&titles=…` y `list=allimages&aiprefix=…` (los
  íconos `ER_Icon_*` de 1024 px sirven a la vez de pegatina y de icono de la ficha; renders de PNJ `ER_NPC_<nombre>_2.png`
  con fondo transparente). Descartar el render de la Cruz de Miquella (una línea finísima) y las láminas de arte conceptual
  con varias figuras. Helpers `peg/grande/fila/pant/ficha/puesto` en `videos/er_miquella_atrocidades/efectos.py`.
- **Íconos reales**: API de la wiki de Fandom, `eldenring.fandom.com/api.php?action=query&prop=pageimages&pithumbsize=300&titles=…`
  (vienen en WebP aunque digan .png: reabrir y guardar con PIL). Fextralife carga las imágenes por JS (curl no las ve).
- Las citas de las fichas = descripciones de objeto/diálogos verificados en Fextralife, traducidas sin inventar.
- Búsquedas: el sufijo es «Elden Ring»; sin apóstrofos («Marikas Hammer», «Radagons Rings of Light»).
- **Miniatura**: la del ganador (pergamino + caja amarilla «ATROCIDADES DE X» + píldora negra «ELDEN RING» + personaje pintado a la
  derecha) cambiando solo el personaje; receta en `videos/er_radagon_atrocidades/prompt_miniatura.md`. Ingredientes: la miniatura
  ganadora + un cuadro real del personaje sacado de `medios/` (Radagon de espaldas con el martillo, scene-035). Salió a la primera.
- **Momento exacto de un video corto** (la estatua que cambia con la Ley de Regresión): bajarlo entero a 360p y hacer una hoja de
  contacto cada 4 s; luego `bajar N --rehacer --url … --desde S` (cazó el mensaje real «Radagon is Marika» a los 107 s).
- **Revisión del MASTER**: además de las hojas cada 6 s, barrido a 2 fps buscando media < 12 (negros) y diferencia < 0,4 durante
  > 2 s (quietos). Un clip de pelea fundía a negro a los 7,5 s de su tramo (el video de origen cortaba): `--desde` unos segundos antes.
- **Tras `reajustar`**, un beat que crece puede quedar más largo que su clip: volver a bajar ESE beat con la misma url/desde.
- **Búsquedas del DLC (`er_miquella_atrocidades`, 139 beats, 19-oct-2026): 54 clips rehechos en 4 rondas (39 %)**: mapas y menús
  de guías de PNJ (cad5150, ConCon, IGN, NeoJetty), marca de Fextralife, PowerPyx/FP Good Game/Erudur/«pgp», texto de Lance
  McDonald («DEBUGMENU.COM»), rótulos de lore (Zullie, Mage Infa), fan-art animado (Nate Sandhart), mando de Xbox en pantalla
  (vídeos «no hit»), «Thanks for watching… subscribe», «YOU DIED» y subtítulos de comentarista. Lo limpio: **«<zona> 4k» /
  «<jefe> 4k»** y los walkthroughs de **SourceSpy91** (4K60, sin comentarios) con `--url --desde`. Abyssal Woods y Stone Coffin
  Fissure devuelven casi siempre el MAPA (la zona se busca en el mapa): fijar `--url`. Para revisar rehechos, un mosaico de
  3 cuadros por clip (20/50/85 %) caza lo que un solo cuadro no ve (menú al final del clip, «YOU DIED» al 85 %).
- **`er_ranni_atrocidades` (21/22-oct-2026, ~12 min, 83 beats, 1 sola sesión de guion a MASTER):**
  - MG nuevos en `mg_er`: `marionetas(titiritero, munecos, dueno)` (cruceta con muñecos; la última marca da la vuelta y el titiritero
    cuelga de los hilos de `dueno` en azul luna), `sombra(ama, sombra_, amos)` (los Dos Dedos atan a la Empírea y a su sombra; ella
    corta su hilo y la sombra tiembla en rojo), `domino(fichas)` (fichas que caen una sobre otra, la última en rojo; causa → efecto) y
    `constelacion(nombres, centro, tu, remate)` (estrellas unidas a la Luna que se apagan una por marca; queda «Tú» y el remate).
    Repartidos en 2-3 apariciones del mismo MG con las marcas ya pasadas al inicio, para no tapar pegatinas ni quedarse quietos.
  - **Fijar url+segundo ANTES de bajar** con hojas de contacto a 240p de 3-4 videos limpios (SourceSpy91 Part 18 y Part 25 de la
    misión de Ranni, el final de 4KGameScape, la intro de BonfireVN): 17 de 83 rehechos (20 %) frente al 39-50 % de los videos anteriores.
  - **Marcas de agua nuevas**: Shirrako firma «SHIRRAKO» abajo a la derecha en TODOS sus clips (`recorte_por` .09; las hojas de 240 px no
    lo ven, solo un recorte a tamaño real de la esquina), «KGA», «Misternoobie», «DRAKULUS»; un cartel de texto de otro canal («I forgot
    to script this…»), un «tributo» con IA (Abyssal_Realms_) y una mujer de acción real hecha con IA en «Ranni the Witch 4k». Las
    búsquedas «Seluvis Rise», «Deathroot location», «Two Fingers Roundtable» devuelven MAPA o MENÚ.
  - Toma repetida: la misma escena de Ranni en la ventana salió 8 veces (P18 y otros videos que graban lo mismo): repartir planos.
  - Anclas: comprobar TODAS de una vez contra `timeline.json` con límites de palabra («el dragón» ≠ «del dragón») antes de `fx hoja`.
  - Voz Faraon: 31 de 33 «REGENERAR» eran falsas alarmas (Selubis, Blythe/Blyde, E.G./Ishi por Iji); reales: una toma que se comía
    las dos primeras palabras («Media comunidad») y «rito» → «grito» (cambiado a «ritual»).
- **`er_malenia_atrocidades` (23-oct-2026, ~19 min, 134 beats):** 37 rehechos en 3 rondas (28 %) con url+segundo fijados por CAPÍTULOS de
  YouTube (`yt-dlp --print "%(chapters)j"`: SourceSpy91 Part 20 Caelid de 4,5 h marca cada jefe/zona). **Gamerpillar** (guías de misión)
  lleva rótulos «STEP N» en todos sus clips: evitarlo. Mapas: un mapa de ruta se queda quieto en cuanto la ruta llega (la cámara apenas
  deriva): terminarlo ~1,5 s tras la última marca o `freezedetect` lo caza (3,9 s). Música = OST oficial (ver § Música).
- **`er_melina_atrocidades` (27-oct-2026, ~20 min, todo en UNA sesión por petición del usuario):** MG nuevos en `mg_er`:
  `acuerdo(da, pides, letra, remate)` (contrato de dos columnas «Ella te da / Tú la llevas»; vuelve en el n.º 1 con la letra
  pequeña que crece en rojo, los regalos se tiñen de carmín y cae el sello «Deber»), `ecos(lineas, firma, revela)` (las citas de
  Márika se escriben con el Círculo de Elden girando tenue; la firma «una desconocida» se tacha y sale «SU MADRE»),
  `arbol_arde(etapas)` (el Árbol Áureo dibujado por código: la llama llega al pie, trepa, la copa arde en brasas y llueve ceniza;
  primera versión con lenguas de fuego geométricas se veía de dibujo infantil: desenfoque 2,5 px antes del halo + brasas
  redondas) y `muerte_suelta(nombres, remate)` (la Runa de la Muerte presa en eslabones que saltan volando; ondas que tachan a
  todos los nombres). Fuentes de citas: el WIKITEXTO de eldenring.fandom.com (`api.php?action=parse&prop=wikitext`, p. ej.
  `Melina/dialogue` con el texto inglés y japonés completo) — Fextralife cierra la conexión a scripts; nombres oficiales en
  español con `eldenring.fandom.com/es/api.php` (Torrentera, Hoja de la invocación, doncella enyescada, Maliketh la Hoja Negra,
  Reino de las Sombras, Reina del Ojo Velado). `armar_musica_ost.py` de este video corta por escena leyendo `timeline.json`
  (no a mano) y `asignar_clips.py` pasa un plan POR FRASE (`plan_frases.json`) a `busquedas.json` por beat.
  `flow_thumb.py` en PowerShell 5.1: el prompt con comillas dobles se rompe al pasar a python → `--file` con RUTAS ABSOLUTAS
  (las relativas las resuelve contra C:\googleimagenes).
  Revisión: 12 de 141 clips rehechos (9 %) con el plan por frase de un subagente que miró hojas a 0/3/6/9/12 s. Lo que cazó mi
  mosaico de 3 cuadros por clip: menú de subir de nivel y menú «Hablar» al final del tramo, un destello BLANCO de 2 s, y el
  personaje del jugador CASI DESNUDO en los videos de diálogos de TheFinalEpic (d2FRpV9KrkY ~1213-1238, Maiko pecrcqqbrNE @42):
  revisar siempre al jugador en tomas de diálogo. **MG grande y casi opaco + clip quieto = 8 s congelados** en freezedetect
  (MASTER 1): `CAMARA` sobre ese beat NO movió el clip (el HUD salió en el mismo sitio); se arregló cambiando el clip por uno con
  movimiento (Torrentera galopando). Voz: «DLC» → «dieque» (escribir «la expansión») y un nombre a final de frase se come la
  cola («matar a Maliketh.» → «Malik»; arreglado con «…a Maliketh, su guardián.»).
- **`er_radahn_atrocidades` (28/29-oct-2026, 24:38, 170 beats, todo en UNA sesión, tema pedido en los comentarios):** MG nuevos en
  `mg_er`: `lanzas(bando, centro, tu)` (las lanzas del enemigo se clavan en el león rojo y salen como flechas de gravedad contra
  «Tú»), `cielo_sujeto(atados, quien, remate)` (cielo quieto con destinos atados a `quien` por hilos violetas; la última marca los
  rompe, el cielo gira y cae una estrella), `balanza(izq, der, pesos, remate)` (las dos posturas de un debate: cada prueba cae en su
  platillo y la balanza se inclina; al final vuelve al centro con «Nunca lo dice») y `espejo(padre, hijo, papel_padre, papel_hijo,
  idolo)` (padre e hijo acaban en el mismo papel; el ídolo de infancia se tacha). **FONÉTICA (queja de los comentarios): «Mikuéla»
  SUENA «Mi-cue-la» = «Micuela», la burla de la gente → «Mikéla» (Whisper: «Miquela»). Mohg «Móg»: ante consonante sale «mock/mok»
  («Mohg secuestró») → reescribir para que vaya ante vocal («Fue Mohg el que…», «a Mohg, y…»).** Comentarios en pantalla: tarjeta
  `com_<id>` con `peg(…, tam=700-760)` en el gancho, cuando la voz cita a quien pidió o corrigió, y 5 de agradecimiento en el cierre.
  Revisión: 30 de 170 clips rehechos (18 %). Lo que cazaron las hojas: las recopilaciones de diálogos de **Stratek** (Jerren, Iji,
  Sellen, Freyja, Ansbach) son el MISMO plano estático y oscuro en cada capítulo → 4-5 seguidos parecen congelados (máx. 1-2 por
  puesto, el resto pelea/cinemática); el «Summon this companion?» de una partida con HUD; Seluvis en un video de la misión de
  Ranni; un fundido a negro al EMPEZAR un clip vuelto a bajar con audio (`ambiente_por`): **medir el brillo después de CADA
  `--rehacer`**, no solo antes del render. Anclas: `efectos.py` sale de un `orden.py` que avisa si un ancla cae > 40 palabras ANTES
  que la anterior («Su hermana» enganchaba «Ranni es su hermana» del puesto anterior). `seleccionar` guarda en `voz/eval.json` las
  tomas que apartas a `_descartes/`: podarlo (solo las que existen en `cands/`) o truena con `FileNotFoundError`. Cambiar UNA toma
  tras el render sin rehacer tiempos: rellenar la toma nueva con silencio hasta la duración exacta de la vieja → `mezcla` → `final`.
  `video --rehacer` con 4 tramos volvió a renderizar TODO (32 min). Créditos: `yt-dlp --print "%(channel)s"` por id de `fuentes.json`.
- **`er_godrick_atrocidades` (11-nov-2026, ~24:35, 172 beats, 196 FX, voz nueva «el Profeta»):** MG nuevos en `mg_er`:
  `votacion(a, b, titulo, caja, remate)` (dos cartas de voz con onda; la que habla brilla; caja de comentario que se escribe sola y
  balanza SIN cifras), `injerto(centro, sub, miembros, remate)` (torso al que vuelan miembros uno por marca y se cosen con puntadas
  rojas; las marcas repetidas con la misma ancla dejan los miembros previos ya puestos) y `linaje(raiz, hijos, medio, remate)` (corona
  de Godfrey, tronco que se apaga de oro a gris, hijos que brotan miembros cosidos). Plan por frase de un subagente con hojas a 240p:
  245 opciones; rehechos 22 de 172 (13 %). **El FULL GAME de 28 h (`6CdGWTHqMq0`) falla al cortar pasados ~72 000 s** («Output file
  does not contain any stream»): usar la parte suelta (SS91 Part 50 `rTz4PyJYphw` para Godfrey, Veloketh `AHMiDYPUrH4` para Malenia).
  `fab.py <v> fx` (sin `hoja`), tras escribir `audio/fx.wav`, sigue con el MONTAJE del panel (66 tramos × ~70 s): si no se va a mirar
  en el panel, cortarlo en cuanto salga «audio/fx.wav: …». `fx hoja` falla si un clip se está volviendo a bajar («moov atom not
  found»): no lanzarlos a la vez. `peg_estilos.silueta(lado=…)` = dónde VA el personaje; los Closeup de PNJ anchos (Edgar agachado)
  ocupan media pantalla y chocan con la ficha: mejor pegatina grande. Rótulo «CONTENIDO CORTADO» = `puesto` arriba (y=.10) y la ficha
  de ese tramo en y=.40; abajo choca con el mensaje del suelo y el borde lo corta. Etiquetas del abanico ≤ 12 letras (se cortan).
  **Render:** el de una pieza murió 3 veces por memoria (MemoryError en `mg_er._brillo` / `cv2.blendLinear`, 72-76 %, con otras
  sesiones usando RAM) y una vez el MASTER salió roto por lanzar `final` mientras el proceso `video` seguía vivo tras «listo». Con
  ≥ 20 min y ~200 FX: DIRECTO por tramos de 250 s (`video --tramo 500-750`, uno tras otro, ~7-10 min c/u) + `ffmpeg -f concat -c copy`
  → `video_sin_audio.mp4`, `ffmpeg -f null` para comprobar, y luego `final`.
- **NUNCA `bajar` dentro de `while read … <<EOF`**: los procesos hijos se comen el stdin y la siguiente vuelta lee basura como id;
  `bajar --q` sin ids rehízo los 51 beats (se recuperó todo de `medios/_respaldo/`). Desde el 14-oct el motor se niega a `--q`/`--url`
  sin ids; en bucles, `< /dev/null`.
- **`er_morgott_atrocidades` (5/6-nov-2026, 21:07, 145 beats, 167 FX, UNA sesión, tema pedido por @ConkerLord22):** MG nuevos en
  `mg_er`: `dos_nombres(a, b, remate)` (dos fichas que se funden: Margit = Morgott), `pila(etiquetas, remate)` (capas de cuerpos que
  se apilan una por marca bajo el Árbol), `subsuelo(arriba, abajo, sello, remate)` (corte de la ciudad: corte dorado arriba, los
  encerrados abajo con su sello), `trono_vacio(nombres, remate)` (cada nombre se tacha a los 0,8 s; la última marca enreda el trono
  de espinas) y `cadena(eslabones, preso, amo, remate)` (eslabones que atan al preso a su amo; «el mejor soldado del sistema que lo
  odiaba»). `_brillo` necesita `float()` en el radio (GaussianBlur con `np.float64` truena). **Voz**: `--seeds 1 2` (con 4 semillas,
  107 frases ≈ 5 h); 107/107 válidas fijando `*_MAX_POR_FRASE` con `_revisar_voz.py --umbrales` (mejor toma + diff de palabras: solo
  1 error real); «Morgoth», «Mog», «Miquela» en Whisper son la pronunciación BUENA. **Anclas**: `_anclas.py` (stubs de los kits)
  también caza MARCAS de MG fuera del tramo del FX (las marcas se resuelven a la 1.ª aparición global → `«texto#n»`): 30 arregladas
  antes del render. **Pegatinas**: `peg()` con `PA.variado` (menos `com_*`) quita el aviso «se sienten repetidas» de `chequeo`; la
  densidad de `chequeo` solo cuenta `peg()` clásico (1,6/min) aunque con silueta/reliquia/camafeo/legajo/abanico haya ~70.
  Títulos de `puesto` > ~22 letras se salen de la banda. Render 3 677 s (61 min) para 20:47. `_bordes.py` da MemoryError en 21 min con
  poca RAM libre (saltado). **Tele** (6-nov): la app cortó la subida (`ConnectionResetError` 10054) con el MASTER de 1,5 GB (al 50 %) Y con
  una copia 720p de 423 MB, 3 intentos: no es el tamaño, es Puente TV (revisar la app/espacio de la tele).
- **`er_lugares_pisaste` (4-dic-2026, flujo `animaciones-nuevas`, R48):** 5 MG nuevos en `mg_er` (sección al final; prueba
  `videos/er_lugares_pisaste/_prueba_anim_nuevas.py` → `previews/anim_nueva_*.jpg`, y `_prueba_mg.py` → `previews/mg_prueba_hoja.jpg`):
  `tomos(libros)` (torre de tomos con el lomo a cámara, GROSOR = segundos reales de cada video de `canales/metricas/`, regla en
  minutos con «ligeramente» en la 1.ª rayita, HUD «15 videos · 5 h 29 min»; la cámara se aleja, la torre rompe el panel y se
  vuelca; 6 marcas), `molino(pruebas, modo)` (el molino real de Dominula, aspas de celosía, a contraluz del Árbol Áureo; cada
  prueba cuelga de un aspa; cambio de foco al Árbol y «toleraba» enfría la aldea; `modo="avance"` = 2 marcas para el gancho;
  sin captura fiable del alma, ruta None + gesto «tiembla» = alma genérica por código, nunca la de otra alma, R32),
  `forja_enterrada(icono)` (molde en corte de un señor SIN rasgos que llena de plata la lágrima mimética; la columna de luz lo
  congela, la tierra lo entierra en Nokron y el techo se pinta de cielo con estrellas MATE que se agrietan; 6 marcas),
  `eclipse_fallido(pasos, quien, desde, destinatario, arma)` (sol frío con corona de púas sobre el Castillo de Sól; el eclipse se
  mide por el COLOR que pierde, nunca lo tapa; una acción por marca: sol/frio/muerde/avanza/huesos/chispa/alma/falla/apaga/
  sin_alma/arma/bucle/texto; un mismo MG en tres tramos A/B/C con `desde=` para que el B arranque donde quedó el A) y
  `mesa_peones(fase)` (la Mesa Redonda en 2.5D como tablero de Gideon: la Gracia es la ÚNICA luz y cada pieza echa sombra, el
  MATERIAL dice el papel —hierro = sus peones, marfil = víctimas, bronce = Nepheli, ceniza = Tú—, Gideon juega con un dedo de
  guantelete y su cara en el medallón de la silla; fases `avance` (gancho), `peones` y `recadero`, que cierra con TU pieza
  pasando de ceniza a hierro). **Lecciones:** `_CamMesa` deforma texturas cenitales con `cv2.warpPerspective` (suelo a Z=-260,
  tapado por el canto); todo lo que quede con zc < 60-80 (detrás de la cámara) se salta o truena con `ArrayMemoryError`; la luz
  de la Gracia SUMA (aditiva) para no tapar las piezas; caché del panel, de las piezas giradas y fundido solo en el recuadro
  dibujado bajan la mesa de 0,55 a ~0,4 s por cuadro. Las caras (R44) van con `(cx, cy, zoom[, brillo])` de `_encuadre`.

## Radio Yermo con este motor (Fallout; alta del canal 17-nov-2026; horario = el de Tamriel desde el 2.º video)
- **La MISMA receta que Crónicas de Tamriel, todo igual, con Fallout** (el usuario, 17-nov-2026): listas con cuenta regresiva,
  gameplay real por beat, pegatinas de TODO lo nombrado, MG nuevos por guion, mapas reales con ruta (≥ mitad de los puestos en
  listas de misiones), OST oficial y sonido original del juego, comentarios (agradecimientos + 2-3 críticas con contraburla) y
  campaña de suscripción en cuanto haya base. Todas las reglas de oro aplican desde el 1.er video.
- **Identidad:** el narrador es «el Locutor» de Radio Yermo (una radio que transmite desde lo que queda del mundo): saludo de radio
  corto («Buenos días, Yermo»), sarcasmo seco, nunca imita ni nombra a los locutores reales de los juegos como si fueran él.
  **Voz (el usuario, 17-nov-2026: «opción profeta B»): el Profeta de ElevenLabs `HNSF1CTQmub252yhXROX`, el mismo de Tamriel y Runa
  Caída, con el filtro de radio en MODO B:** el saludo, los remates sarcásticos, la llamada a suscribirse y la despedida salen por la
  radio del Yermo (`fx_radio.radio`, con `sintonia` al abrir la transmisión); los datos, con el narrador cerca del micrófono
  (`fx_radio.tinte`), y el paso de uno a otro con fundido (`fx_radio.mezcla`). Que la radio se oiga en ≥ 1 momento por puesto
  sin tapar datos. Integración en el pipeline (1.er video): marcar las frases de radio en `guion.py` (p. ej. `RADIO_POR_FRASE`)
  y aplicar el filtro sobre la toma elegida después de `seleccionar` y antes de `mezcla`; `idioma_voz.py` corre sobre la voz SIN
  filtro. **HECHO (17-nov-2026):** `guion.VOZ_FX = {key: "radio" | "radio+sintonia" | "mezcla:<s>"}` + `VOZ_FX_DEFECTO = "tinte"`; lo aplica `nucleo/mezcla.py` vía `nucleo/voz_fx.py` (la sintonía, 0,9 s de estática con silbido, va JUSTO ANTES de la frase). `voz/final` queda limpia. Ejemplo: `videos/fo_nunca_f4/guion.py` (saludo, remate de cada puesto, suscripción y despedida por radio). Sin `[whispers]` ni `[excited]` (regla global).
- **Filtro de radio del Yermo (idea del usuario, 17-nov-2026: «que se escuche como la radio del juego, con esos filtros»):**
  `nucleo/fx_radio.py` sobre la voz ya grabada (sin créditos): `radio` (banda de AM 320-3300 Hz, válvula saturada, siseo,
  chasquidos, zumbido de 60 Hz), `mezcla` (radio y luego el narrador se acerca al micrófono), `tinte` (narrador con un toque de
  radio, para 15 min), `sintonia` (estática con silbido del dial). Muestras A/B/C de cada voz:
  `videos/_muestras_voz_fallout/voces_radio_yermo_filtro.mp4` (`_radio.py`). Cuál modo y dónde (saludo, remates, cierre) se fija
  con la elección del usuario.
- **Kit de interfaz `nucleo/mg_fo.py` (HECHO el 17-nov-2026 en `fo_nunca_f4`, desde capturas REALES del Fallout 4 en español guardadas en `nucleo/datos/ref_fo/`: DATOS>MISIONES, FORMULARIO DE REGISTRO, V.A.T.S., trueque, botín, +1 RAD.):** `puesto` (fila elegida de DATOS con pestañas EST·INV·DATOS·MAPA·RADIO), `ficha` (cajitas Daño/Peso/Valor), `objetivo` (casilla que se marca y se apaga), `special`, `terminal` RobCo, `vats`, `enemigo` (nombre rojo con barra), `rads`, `radio` (pestaña RADIO con onda: identidad del canal), `botin`, `aviso`, `rejilla`, `contador`, `pegatina`; entrada = encendido de CRT. Prueba: `videos/fo_nunca_f4/_prueba_mg.py`. Plan original:
  Pip-Boy en fósforo verde con líneas de barrido: ficha de objeto (DAÑ/PESO/VAL como la pantalla de inventario), aviso de misión,
  tarjeta S.P.E.C.I.A.L./ventaja, terminal de texto que se teclea, porcentaje de V.A.T.S., contador Geiger/rads, rejilla de
  suscriptores. Mismo diseño translúcido de `mg_tes` (nunca carteles opacos). Tema `fo` ya existe en `mg_mapa` (base provisional)
  y en `peg_estilos.TEMAS`. Logo/banner: `canales/arte/radio_yermo/arte.py` (mismo verde, para que el canal se reconozca).
- **1.er video HECHO (`fo_nunca_f4`, 17-nov-2026):** mapa = Pip-Boy real de la wiki sin rejilla (`mapas/commonwealth.png`), lugares por `_ubicar3.py` (ícono junto a su rótulo en el recorte `FO4_map_*` + registro del recorte entero) y recorte por FX (`_recorta` en su efectos.py); tema `fo` de `mg_mapa` = escuadras de selección del Pip-Boy. OST: 16 pistas de Inon Zur (`_bajar_ost.py`, álbum comprobado en metadatos; «Behemoth» es de FO3). SFX: banco `nucleo/datos/sfx_juego/fallout4/`. Densidad lograda: MG 6/min, pegatinas 4/min, mapas 0,9/min. Lecciones en su ESTADO.
- **2.º video HECHO (`fo_refugios_25`, 18-nov-2026: top 25 de refugios, ~40 min, horario ya el de Tamriel):** varios juegos en un video = un mapa por juego (`mapas/<juego>.png` + `_coords.json` por juego; el refugio sin mapa conocido va a una franja «puerta norte»), recreaciones de Flow con ingrediente real del juego (FO3/FO4) para lo que no tiene imagen (refugios 43, 55/56, 68/69, 77, escenas de lore), marcadas RECREACIÓN. Lecciones que valen para cualquier canal:
  - **Mapas grandes (4096 px) + muchos FX → sin RAM en `fx hoja`:** recortar a disco cada encuadre (`_recorte_disco` en su `efectos.py`, ≤ 1600 px en `mapas/_cache/`), nunca pasar el mapa entero a cada FX.
  - **Con > ~250 FX, `fx` normal (que también arma los borradores del Montaje) se queda sin RAM:** `fx --sin-montaje`.
  - **Anclas cortas chocan con el gancho:** «Y una pantera» aparecía primero en el intro y el `pant()` cubrió 42-320 s; en videos largos ancla con la frase entera del puesto y revisa el segundo de inicio en `fx --seco`.
  - **Clips por tramo: comprobar la DURACIÓN de la fuente** (`yt-dlp --print duration`): un `desde` pasado del final deja un .mp4 de 261 bytes que `bajar` da por bueno y `video` falla al final con «Faltan N medios».
  - **Longplays de Fallout 1/2 en ruso o con el juego traducido:** mirar la hoja de medios; cambiar de fuente (regla de idioma también en pantalla).
  - **Flow rechaza la imagen si sale un niño** (Betty de Tranquility Lane): usar al adulto (Braun) en la miniatura.
  - **El sonido nombrado se oye con material real:** grabación del Refugio 11 con los disparos en una pausa (`post` 8,6 s), «Gary» con el audio del clip (`ambiente_por`), ruido blanco del 92 como SFX en la pausa.
- **Juegos:** Fallout 3, New Vegas, 4, 76, 1/2 y la serie de Amazon. Clips solo del juego que se nombra (regla 3); los mods y el
  arte de fans se evitan como en Tamriel. Datos de Fallout Wiki/Nukapedia comprobados, nunca de memoria; la voz no cita la fuente.

## COMENTARIOS de la gente (el usuario, 27-oct-2026: Warcraft, Tamriel, Runa Caída y Crónicas del gaming)
**REGLA DE ORO · NINGÚN COMENTARIO DOS VECES, NI EN LA VOZ (el usuario, 26-nov-2026, RGC §R46):** ni el mismo comentario, ni la misma corrección (la de los Skaal de @sinnombre5459 ya se dijo en `tes_reina_loba` y se volvió a proponer), ni agradecer otra vez a la misma persona. `yt comentarios` marca ✗ lo ya usado; `python fab.py yt repetidos <v>` antes de `voz` (y en `chequeo`).
**SOLO COMENTARIOS RECIENTES EN PANTALLA (el usuario, 3-nov-2026, `tes_sentinel_teaser`: «pusiste un comentario de hace 8 meses… solo comentarios recientes máximo 1 semana y media»):** toda captura de comentario (agradecimiento, crítica o el que pidió el tema) tiene ≤ 10 días el día que se hace el video; `nucleo/comentarios.py` (`MAX_DIAS = 10`) se niega a hacer la pegatina de uno más viejo. Si no hay ≥ 4 agradecimientos recientes, se ponen los que haya; nunca se rellena con viejos. Lo viejo puede inspirar el guion (una corrección, un tema), pero no sale en pantalla.

**NINGÚN COMENTARIO SE ENSEÑA DOS VECES (el usuario, 5-nov-2026, `tes_dwemer_desaparicion`: repitió la crítica «kyrim» de @jhonfeddiszabalamoreno9056 que ya se había contestado en `tes_secretos_40`, y un agradecimiento ya enseñado en `tes_cosas_nunca`):** antes de elegir comentarios para un video, revisar los que el canal YA enseñó: críticas contestadas y agradecimientos, en todos sus videos. Ni la misma crítica ni el mismo comentario bueno vuelven a salir, ni se recuerda en la voz («como nos dijo en otro video…»). Cómo saberlo: las tarjetas `videos/*/pegatinas/com_<id>.png` y la línea «Comentarios» de cada `ESTADO.md` del canal; `nucleo/comentarios.py` se niega a hacer la pegatina de un `<id>` que ya existe en otro video. Si no quedan críticas nuevas que valgan la pena, ese video va sin crítica; si quedan pocos agradecimientos nuevos, van los que haya (nunca se rellena con repetidos). Tampoco repetir a la misma persona criticada (punto 2c).

Que el público se sienta tomado en cuenta. Tres momentos:
1. **ANTES DE CADA VIDEO (el usuario, 28-oct-2026), al proponer tema:** `python fab.py yt comentarios <canal> [dias]` →
   `canales/comentarios/<alias>.json` (fuera de git; recuerda qué ya se vio) y en pantalla tres listas por ♥:
   - **NUEVOS** desde la última lectura: léelos todos.
   - **QUEJAS** (voz/IA, errores de dato, pronunciación, «redondeas», duración, sin sonido…): lo que se repite o tiene ♥ se
     corrige en ESTE video (nombre bien pronunciado en `FONETICA`, dato verificado, ritmo, mezcla) y se anota como lección en
     `canales/formula/<alias>.md`. Quejas de la voz IA o del formato: se le reportan al usuario con cifras (cuántas, ♥), no se
     cambia de voz ni de motor sin preguntar.
   - **SUGERENCIAS** (temas, partes 2, «te faltó X»): las de muchos ♥ o repetidas son candidatas fuertes a tema; van a
     `docs/ideas_guardadas.md` con su @usuario y el id del comentario (para enseñarlo después, punto 2).
   Las pistas de QUEJA/SUGERENCIA (`QUEJA`, `SUGERENCIA` en `nucleo/comentarios.py`) solo ordenan la lectura: la conclusión sale de
   leerlos. Deja una línea «Comentarios: …» (quejas atendidas, sugerencia elegida) en el `ESTADO.md` del video.
2. **En el guion:** si el video nace de un comentario o corrige un error que alguien señaló, la voz lo dice («@silentsword nos
   pidió el corcel de Xoroth…») y en pantalla sale el comentario REAL: `python fab.py yt comentario <v> <canal> <id>` dibuja la
   tarjeta (modo oscuro de YouTube: avatar, @usuario, «hace N días», texto, 👍) en `videos/<v>/pegatinas/com_<id>.png`, y en
   `efectos.py`: `peg(en, "com_<id>", "", tam=760, x=.30, y=.30)`, 3-5 s. 1-3 por video, en el gancho o al abrir el puesto que pidió.
   Nunca inventar ni retocar el texto (solo cortar con «…», máx. 5 líneas); nada de datos personales más allá del @usuario y
   su avatar públicos. Lo único que se contesta con guasa son las críticas del punto 2c, con sus límites.
2b. **Comentarios de AGRADECIMIENTO (el usuario, 28-oct-2026; los 4 canales):** cuando el guion lo permita, enseñar capturas
   de los MEJORES comentarios que agradecen y valoran el trabajo del canal: **al menos 4 por video, repartidos** (en pausas
   naturales: antes de un puesto, tras el patrocinio, en el cierre), con la misma tarjeta `yt comentario` → `com_<id>`. Si un
   video tiene muchos buenos, juntar VARIOS en una sola escena (3-5 tarjetas escalonadas) y la voz agradece a todos. La voz
   recuerda que **todos los comentarios se leen y se toman en cuenta para seguir mejorando**. Elegir por ♥ y por lo concreto
   del elogio (no «buen video» a secas); no repetir el mismo comentario en dos videos del canal.
   **AJUSTE CON DATOS (30-nov-2026, RGC §R50; `docs/analisis_comentarios_retencion.md`):** medido en la retención, los bloques de
   gracias genéricos pierden ×1.33 más gente que su alrededor y uno pegado a Overgear ×5; las críticas con burla retienen mejor
   (×0.65). Por eso: (a) cada agradecimiento lleva anécdota, remate o respuesta personal, y mejor como tarjeta dentro del punto que
   elogia que en bloque aparte; (b) NUNCA anunciar la pausa («Antes de seguir, gracias…», «otra tanda de comentarios…»): directo
   al comentario; (c) «todos se leen y se toman en cuenta» UNA vez por video, en el cierre (ya no en cada bloque); (d) bloque
   ≤ 25 s que cierra con gancho al siguiente punto; (e) **ya no «tras el patrocinio»**: nunca pegado a Overgear.
2c. **Comentarios que CRITICAN: contestar a su nivel, con burla disfrazada (el usuario, 30-oct-2026; los 4 canales):** además de
   los de agradecimiento, «uno que otro» crítico: ~~1 por video, 2 como mucho~~ → **REGLA DEL 11-NOV-2026 (el usuario): MÍNIMO 2-3 críticas por video en todos los canales de juegos (Warcraft, Tamriel, Runa, CoD, Gaming), con sarcasmo y contraburla inteligente («hay que papearlos»): cita textual, una concesión falsa («tienes toda la razón…») y un remate que le da la vuelta con un dato o una comparación absurda; repartidas por el video (una cerca del inicio, otra a la mitad, otra hacia el final).** La meta es que
   quien lo vea se ría y **se sienta de nuestro equipo**.
   - **SUBE EL TONO (el usuario, 4-dic-2026, TODOS los canales):** «las críticas respóndelas con más sarcasmo o ironía, la idea
     es dejar en ridículo al que critica y que a los demás espectadores les dé gracia, incluso puedes ser ácido si es necesario».
     Ya no basta la burla disfrazada: el que critica QUEDA EN RIDÍCULO delante del público, con ironía visible y, si hace falta,
     ácida. Recursos: tomarle la palabra al pie de la letra hasta el absurdo, el elogio envenenado con dientes, devolverle su
     propia frase como si fuera la prueba en su contra, el dato que lo deja sin piso dicho con calma de notario, comparar su
     argumento con algo ridículo del propio juego (un chiste de Elden Ring en Runa, de Azeroth en Warcraft…), y un remate seco
     que se pueda citar en los comentarios. La voz sigue CALMADA (el ácido dicho sin enojo da más risa; si suena a pleito,
     perdimos). El blanco es quien critica como AUTOR DE ESE COMENTARIO (su lógica, sus palabras, su ortografía, su seguridad
     sin pruebas, su contradicción); los «Límites» de abajo siguen (nada de físico, origen, familia, groserías ni menores, ni
     pedir que vayan a contestarle: es lo que YouTube cuenta como acoso y pone en riesgo la monetización). Una queja JUSTA sigue
     sin burla: se corrige.
   - **Tono:** por fuera amable, agradecido, casi servicial; la burla va por debajo y nunca se declara. Sirven el elogio
     envenenado, el sarcasmo seco, darle la razón hasta el absurdo y agradecerle lo que no quiso decir. La voz lo suelta con
     calma, sin enojo: si suena a pleito, perdimos. Cada canal con su voz y su lenguaje (un chiste de Elden Ring en Runa, etc.).
   - **Cuáles:** críticas exageradas, sin razón, de sabelotodo o de «ya no es lo que era». **Una queja JUSTA no se contesta así:
     se corrige** (punto 1). Si el dato que señala es cierto, no se le puede dar guasa.
   - **Ejemplos de tono (inventados, solo para el registro):** a «esto lo sabe cualquiera» → «Felicidades. Para el resto de los
     mortales hicimos este video.»; a «este canal ya no es lo que era» → «Tiene razón. Antes éramos menos.»
   - **Cómo sale:** tarjeta real `yt comentario` → `com_<id>` (`peg(...)`, 4-6 s), la voz la lee (o la resume) y remata en una o dos
     frases; un silencio corto antes del remate ayuda. Va en una pausa natural, nunca en plena revelación de un puesto. Queda
     anotado en la línea «Comentarios» del `ESTADO.md` y se le menciona al usuario al avisar del MASTER, para que lo vea.
   - **Límites:** se burla del COMENTARIO, no de la persona (desde el 4-dic: de quien lo escribió EN CUANTO AUTOR de ese comentario, ver «SUBE EL TONO»): nada de insultos ni groserías, físico, familia, origen, religión,
     identidad ni inteligencia a secas. Nada contra quien parezca menor de edad. Sin pedir a la gente que vaya a contestarle
     (YouTube sanciona el acoso dirigido). No repetir a la misma persona. Si al leerlo da lástima el otro, se pasó: bajarlo. El
     texto del comentario sigue sin inventarse ni retocarse, y la guasa nunca puede mentir sobre si la voz es IA (punto 3).
3. **Contestar:** borrador de respuestas con el tono del canal (las críticas, con el tono de 2c) → el usuario lo aprueba → envío por la API espaciado 25-60 s
   (`comments.insert`, 50 unidades c/u). Permitido por las Developer Policies si el usuario aprueba cada respuesta (III.I.2,
   III.C.3); el riesgo es el filtro de spam: sin respuestas idénticas, sin enlaces ni «suscríbete». Las preguntas de «¿la voz es
   IA?» las decide el usuario: nunca mentir. Corazones y fijar comentario: solo en Studio (la API no lo hace).
Plastitube y Runa Caída necesitan reconectar el token (`yt conectar`) para leer comentarios (403 de permisos, 27-oct).

## CAMPAÑA DE SUSCRIPCIÓN (el usuario, 30-oct-2026: Runa Caída y Crónicas de Tamriel, todo video nuevo)
- **Pedir la suscripción en TODOS los videos (el usuario, 10-nov-2026):** en cada video de cualquier canal se pide la suscripción al menos una vez; DÓNDE y cuántas veces lo decide Claude según el video (no es regla fija «antes del min 5»: eso fue solo un refuerzo de `er_mohg_atrocidades`, ~3:30, además del tramo del 75 %). Criterio: que caiga tras un momento fuerte (un dato que sorprende, el comentario de alguien, el cierre de un puesto), corto y natural, nunca en los primeros 30 s del gancho. Medir a 7 días el efecto del de Mohg contra Morgott.
«Tenemos poquitos suscriptores, hay que subirlos». Hasta hoy NINGÚN guion lo pedía. Datos a 90 días (`yt metricas`):
| | Subs | Vistas de NO suscritos | Subs ganados por 1 000 vistas | Audiencia al 80 % / al final |
|---|---|---|---|---|
| Runa Caída | 305 | **97,4 %** (3 de cada 100 suscritos) | 8,8 | ~50 % / ~20 % |
| Crónicas de Tamriel | 6 420 | **86,3 %** (14 de cada 100 suscritos) | 2,7 | ~48 % / ~20 % |
Pista (muestra pequeña): los largos narrativos convierten más que las listas de 8: Miquella 20:15 = 10,2 por 1 000 frente a Ranni
3,6; «15 TEORÍAS» 25:47 = 8,1 frente a 0,4-2,5 de las listas de ~11 min.
Metas públicas (en `campana_subs` de `canales/<alias>.json`): Runa **500 → 1 000** (1 000 es el umbral de monetización, junto con
4 000 h; lleva 1 913 h en 90 días y no está monetizado), Tamriel **7 000 → 10 000**.
1. **Dónde:** antes del último puesto (Runa, 5 puestos) o de los 2-3 últimos (Tamriel), hacia el 70-80 %: ahí sigue el doble de
   audiencia que al final y la promesa del n.º 1 retiene. Nunca en el gancho. Segundo toque de UNA frase en el cierre, junto a la
   pregunta para comentarios.
2. **Qué dice la voz (6-10 s, 2-3 frases, en el tono del canal):** la cifra real del momento («de cada cien que ven este canal,
   solo tres están suscritos»), la meta y que todos los comentarios se leen (encaja con los de agradecimiento). Sacar la cifra de la
   línea `suscritos` de `yt metricas <alias> 90` el día del guion. Redacción distinta en cada video; nada de «dale like y
   suscríbete» genérico. Ejemplos: Runa: «Antes del número uno, un dato que duele: de cada cien que ven esto, tres están suscritos.
   Queremos llegar a quinientos. Si llevas cinco atrocidades aguantando, esta es la más pequeña del video.» Tamriel: «De cada cien
   que ven este canal, catorce están suscritos. Los otros ochenta y seis entran, se llevan todo y se van, como en una tienda de
   Carrera Blanca. Queremos llegar a siete mil.»
3. **Qué sale en pantalla (encima del gameplay, sin parar el video):** interfaz del juego, nunca un botón rojo de plantilla.
   Runa: `E.cien("De cada 100 que ven Runa Caída", 3, ("Solo 3 están suscritos", 2))` + `E.mensaje(["Intenta suscribirte."])` +
   `E.puesto("Siguiente objetivo", "500 suscriptores")`. Tamriel: `T.rejilla("De cada 100 que ven este canal", 100, 14, ("Solo 14
   están suscritos", 2))` + `T.mision("Misión nueva", "Suscríbete a Crónicas de Tamriel")` + `T.mision("Siguiente objetivo", "7 000
   suscriptores")`. Marcas de `cien`/`rejilla`: aparecer, encender, remate. Sin repetir el mismo montaje en dos videos seguidos.
4. **Descripción, automático:** `yt subir` y `yt aplicar` meten tras el primer párrafo la línea de `campana_subs` con el enlace
   `?sub_confirmation=1` (abre el aviso de suscribirse). No escribirla en `youtube.json`. Al cumplir la campaña se quita el campo.
5. **Medir a los 7 días y anotar en `canales/formula/<alias>.md`:** subs por 1 000 vistas frente a la base (8,8 y 2,7) y caída de
   retención en el tramo. Objetivo: Runa ≥ 12, Tamriel ≥ 5. Si la curva cae más de 3 puntos en el tramo, acortarlo; si tras 3 videos
   los subs por 1 000 no suben, cambiar UNA variable (lugar o texto).
6. **Límites:** cifras siempre reales, sin sub4sub, sin sorteos ni recompensas por suscribirse, sin prometer temas que el usuario no
   haya decidido. En las respuestas a comentarios sigue sin pedirse (filtro de spam, § COMENTARIOS).

## CANAL HERMANO: Tamriel recomienda Radio Yermo (el usuario, 17-nov-2026; AL FINAL, no a la mitad, desde el 18-nov-2026)
«Hay que darle promoción en los próximos videos de Crónicas de Tamriel… como una recomendación al público para que, si les gusta
Fallout, vayan y vean y visiten ese canal.» Radio Yermo (`radio_yermo`, @RadioYermo) es el canal de Fallout con la MISMA receta.
**Por qué así (investigación del 18-nov-2026, aprobada por el usuario):** YouTube recomienda VIDEOS A ESPECTADORES, no canales a
canales («no promociona videos a tu público, busca videos para tu público», FAQ oficial de rendimiento): recomendar Fallout no
confunde al algoritmo sobre Tamriel, y a Radio Yermo le enseña quién es su público (fans hispanos de los RPG de Bethesda, que se
cruzan mucho con Skyrim). Lo que SÍ cuesta es un tramo a mitad del video: retención que cae en un «anuncio» y espectadores que se
van de un canal MONETIZADO (menos tiempo de visualización y menos mid-roll), sumado al tramo de la campaña de suscripción. Por eso
la recomendación va donde ya no le quita nada a Tamriel: el final.
1. **Cuándo empieza:** solo cuando Radio Yermo tenga **≥ 2 videos públicos** (el 1.º sale el 22-nov-2026); antes, solo la línea
   de la descripción. Mandar gente a un canal vacío desperdicia el clic.
2. **Dónde:** **en el CIERRE** (últimos ~20 s, después del último puesto y de la frase de suscripción), **nunca a la mitad ni en el
   gancho**, y ya no hay tramo propio de 6-10 s. Una o dos frases, ≤ 6 s.
3. **Qué dice la voz:** recomendación natural, en el tono del canal y con un puente con Skyrim/Bethesda (mismo estudio, misma
   «física» de los objetos, los Refugios contra las ruinas dwemer…), redacción distinta en cada video. Ej.: «Y si lo tuyo también es
   salir de un Refugio a un mundo que ya se acabó, Radio Yermo, nuestro canal hermano, es todo Fallout. Te lo dejo aquí al final.»
   Si narra el Profeta, que lo diga desde arriba («hasta yo escucho esa radio»). Sin decir que es nuestro «otro canal de IA» ni
   nombres del Humano tras el Telón.
4. **Qué sale en pantalla:** interfaz de Skyrim, nunca un botón de plantilla: `T.mision("Misión nueva", "Sintoniza Radio Yermo")`
   + el LOGO del canal (`canales/arte/radio_yermo/LOGO_800.jpg`) como camafeo, o la miniatura del video más reciente de Radio Yermo.
5. **Pantalla final de YouTube (Studio, navegador, en la MISMA visita que la monetización):** elemento **«Canal» = Radio Yermo** (o
   «Video» = su video más reciente) en los últimos 5-20 s, al lado del video siguiente de Tamriel. La API no lo expone.
   **Acomodo de Tamriel (9-dic-2026):** importar la pantalla final de `0PBe7kC5GBM` (15 tesoros): Suscribirse arriba-izq., Canal
   arriba-der. (círculos x 41-341 / 1575-1875, y 137-437 en 1080p) y los 2 videos en su tamaño MÍNIMO (x 226-848 y 1056-1677,
   y 469-820), Recomendado a la izquierda y Video anterior a la derecha. El clip `pantallas_finales/cronicas_tamriel.mp4` lleva
   desde ese día los letreros en y 865-917 (antes 789-841: los videos los tapaban; respaldo `cronicas_tamriel_v1_letreros_altos.mp4`).
6. **Descripción, automático:** `promo_canal` de `canales/cronicas_tamriel.json` → `yt subir`/`yt aplicar` ponen tras el primer
   párrafo «¿Te gusta Fallout? Visita Radio Yermo…» con el enlace. No escribirlo en `youtube.json`. Se queda siempre (no cuesta).
7. **Extras sin costo para Tamriel:** comentario fijado o publicación de comunidad en Tamriel cuando un video de Radio Yermo
   destaque. **Lo más fuerte: un video en COLABORACIÓN** (función Collaborations de YouTube: el video sale a nombre de los dos
   canales y se recomienda a ambos públicos), p. ej. un cruce «Skyrim contra Fallout»; antes, comprobar en Studio si la función ya
   está disponible para estos canales (en 2025 estaba en prueba; la prensa no coincide sobre si ya abrió).
8. **Medir a 7 días** (anotar en `canales/formula/radio_yermo.md`): subs de Radio Yermo el día de cada video de Tamriel, sus
   fuentes de tráfico (pantallas finales, canales de YouTube, sugeridos junto a Tamriel) y la retención de Tamriel en el cierre. Si
   tras 3 videos no llega nada, cambiar UNA variable (texto, pantalla final de canal ↔ de video, o la colaboración).

## Lecciones de `wow_objetos_secretos_forever` (1-nov-2026)
- **Anclas repetidas:** un ancla casa con la PRIMERA aparición; un cierre que repite palabras del gancho deja el efecto minutos en pantalla. Usar `#2` y revisar `fx hoja`.
- **Sonido con `--url`:** el clip puede quedar más corto que el beat y estirarse, y el sonido se desplaza. Medir `audio/ambiente.wav` y `audio/final.wav` en ese tramo antes del render.
- **Patrocinio:** `yt subir` marca la promoción pagada solo con «PATROCINADO» en la descripción o `"promocion_pagada": true` en youtube.json; comprobar la línea «promoción pagada: marcada» en el log.
- **Hoja de rigor:** extraer cuadros con `-ss`; `fps` + `tile` sobre el MASTER con pantalla final anexada solo entrega esa pantalla.
- **SFX de WoW:** banco en `nucleo/datos/sfx_juego/wow/` (misión aceptada y completada, subir de nivel, subasta), copiado a `sfx/<n>.mp3`. La búsqueda automática trajo una moneda de Mario y otro audio ajeno: comprobar el título de cada fuente.

## Short de COMPILACIÓN vertical con zoom a la cara (`tes_embry_short`, 17-nov-2026)
Short 1080x1920 hecho de gameplay PROPIO (serie «Skyrim con IA», Mantella): yo hablo, el NPC contesta algo gracioso, golpe de zoom a la
cara de quien lo dice + edición meme. Sin voz nueva; todo en `videos/tes_embry_short/montar.py` (no usa el motor de beats). Plantilla:
- **Elegir momentos con datos:** comentarios con minuto + risa (`candidatos.py`) y subtítulos automáticos de YouTube con tiempo por
  palabra (`texto_yt.py`, sin Whisper si la GPU está ocupada); los `[ __ ]` de YouTube = bip de 1 kHz de la palabra a la siguiente.
- **Ventana 4:5 (1080x1350) en el centro**, fondo = el mismo cuadro desenfocado; arriba título + barra de vida de Skyrim como «EGO DE
  EDSON» que se encoge en cada remate (el cierre lo deja en 0 → «¿PARTE 2?»). Chip `#n/13`, burbuja «YO: …» antes del golpe, placa con
  el nombre del NPC y remate grande con pop; emoji junto a la cara (del lado con más espacio, separado medio ancho de cara + 165 px).
- **La cara NO se detecta sola:** el Haar de OpenCV falla con caras del juego (cascos, perfiles, poca luz): cortaba a Lemkil y a Tulio y
  hacía zoom al PLATO en vez de a Maven. Se marcan a mano (`MANO` = (s, x %, y %, alto %) cada ~0,5 s sobre una hoja de cuadros con
  rejilla) y se suaviza poco (σ 0,09 s). Donde la cámara del juego salta, claves más densas y alto mayor (zoom más abierto); si el salto
  cae al final del trozo, se recorta el trozo.
- **Franja esmerilada** (desenfoque + 42 % de brillo) desde el nombre hasta el borde inferior de la ventana: tapa el «E Hablar <NPC>» y
  los subtítulos del juego, que si no chocan con el remate.
- **Revisión:** hoja de 6 cuadros por momento (inicio, mitad, golpe +0,15, +0,7, mitad del zoom, final) ANTES del render; el zoom
  pequeño (alto de ventana 330-640 px del cuadro original) no perdona ±10 % de error en la posición.

## Pendiente del estilo
«Cambiar clip» desde el bloque del Montaje; dos apoyos a la vez en el mismo instante (hoy se pueden, pero se enciman).

- **`wow_addons_forever` (7-nov-2026, 152 beats, 22:06):** (1) el `post` de una escena cae en el beat de la siguiente: el sonido nombrado
  (PNJ con voz, narración de un add-on) va como PISTA `voz=True` con el tramo audible recortado (`sfx/oye_*.mp3`) y el clip alineado a ese
  segundo; `ambiente_por` suena en TODO el beat, encima de la voz. (2) Videos de creadores con minuto exacto: 33 de 152 rehechos por
  mascota de canal (We Ding Again), webcam (SignsOfKelani, Scottejaye, Bigbillygames) y cara (Bellular): usarlos solo donde una pantalla
  o MG los tape, y si no, «<zona> no commentary». (3) Grabaciones propias de OBS = `_obs.py` (recortes con audio a `medios/` ANTES de
  `bajar`, sin repetir tramo). (4) MG nuevos en `mg_wow`: `buscador`, `descargas` (escala logarítmica), `hecho_en_casa`, `meta`, `enlaces`.

## Sonido de los clips que la voz manda escuchar (1-ene-2027)
- `ambiente_por` en `guion.py` da volumen a un clip. `mezcla` y `doblaje.py … mezclar` rehacen solos `audio/ambiente.wav` si falta o es viejo (`video_paralelo` no lo genera: en `er_gideon_atrocidades` la cita de Gideon salió muda en el primer MASTER).
- La música se agacha ahí con `MEZCLA = dict(musica_curva=[(s, dB), …])`. Comprobar la cita en el MASTER final en los DOS idiomas: más fuerte que la voz o a la par, no «debería oírse».
