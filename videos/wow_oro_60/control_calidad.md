# Control de calidad · wow_oro_60 (rehecho 8-dic-2026)

Pedido del usuario (8-dic): «quiero asegurar la calidad y las nuevas reglas» · «no te apresures, no bajes calidad para entregar rápido».
Cada regla tiene CÓMO se comprueba y CUÁNDO. Se palomea [x] con la prueba (archivo, salida del comando o hoja mandada por Rayo).
Nada se da por bueno de memoria (§R04-9).

## A. Guion (paso 3, antes de `voz`)
- [x] Nombres oficiales es-MX (investigación v2 §5): Sastrería, Barra de veraplata, Paño rúnico, Tela vil, Mena de torio, Fragmento luminoso grande, Flor de plaga, Salviargenta de montaña, Escama de escórpido gruesa, Cuero de sable de hielo, E'ko de los Machacahielo, Fustamusgo, Mojo potente, Dragontina negra, Dragauro negro, Marra de Zul'Farrak, Cristal Arcano, Vista Eterna → grep contra la lista de nombres prohibidos («costura», «plata verdadera», «no-muerte», «brillante», «sable de escarcha», «Orbe Justo»).
- [x] Atemporal: ni «nueve», ni «diciembre», ni «esta semana», ni «hoy abren» → grep.
- [x] «WoW Forever», nunca «Classic» → grep.
- [x] La voz no cita fuentes (§R22): sin «según», sin nombres de creadores (TempOH, Frostakat, Atixus, Cengo, Ryan Geldun, Conquest Capped…) → grep.
- [x] Sin exploits ni de broma (saltar de capa, Blackmaw Hold); el tributo de La Masacre Norte NO es farmeo; sin «la mejor clase»; el tope de 5 entradas/h sin decir si es por personaje o por cuenta.
- [x] Una sola voz, el Profeta (`_REMY = set()`); etiquetas solo `[deadpan]` / `[short pause]`.
- [x] Sin chistes tontos; remates con dato.
- [x] Comentarios (§R18, §R46, §R50): ≥ 4 agradecimientos con remate, 2-3 críticas que ridiculizan la LÓGICA, ninguno usado antes (`fab.py yt repetidos wow_oro_60`), ≤ 10 días, tarjeta dentro del punto, sin «antes de seguir», ≤ 25 s, ninguno junto a Overgear, «todos se leen» solo en el cierre.
- [x] Overgear tras el 1.er punto fuerte (min ~4-5): enlace /9, CRONICAS10, nada contra comprar oro, texto atemporal.
- [x] Pedir suscripción; cuenta de palabras ~4 000 (≈ 24 min).
- [x] `python nucleo/idioma_voz.py wow_oro_60` tras `seleccionar` (§R21). 9-dic: p5_1 sonaba a inglés → reescrita y regenerada; OK todas en es.
- [x] Botín de cada farmeo cotejado con su tabla real (9-dic): los Sables de hielo NO sueltan Cuero encantado (se fabrica con Encantamiento) → p15 reescrita con Cuero Sable de Hielo / Pellejo basto / E'ko Sable de Hielo (tabla 7431); voz regenerada solo en p15_1/p15_2.

## B. Tomas Atlas (paso 5) — R58 / R59 / R60 / U13-U21
- [ ] Docstring de `atlas/tomas.py` con el reparto en segundos por modo de cada bloque: ≈ 60 % mapa 2D con placas/ventanas · ≈ 20 % minis 3D actuando · ≤ 7 % mundo 3D (1-2 veces cada 5 min) · ≈ 5 % mesa (U21).
- [ ] Leyenda de colores fija para todo el video y respetada: ORO = farmeo vigente · GRIS = ya no paga · ROJO = peligro/élites · VERDE = recolección (U21).
- [ ] Barra de capítulos fija arriba a la derecha + pestaña del capítulo + cintilla de fuente, cada actualización con animación distinta (U21).
- [ ] Cada frase, una animación nueva que la ACTÚE; nada repetido (efectos, recorridos de cámara, forma de textos y tarjetas, transiciones) → `python nucleo/atlas3d/repetidos.py videos/wow_oro_60` con 0 ERROR (R58/U19).
- [ ] Mapas en orientación original, giro ≤ ±35°, sin espejo → `chequeo.py` (R59/U20).
- [ ] Un elemento nuevo cada 2-3 s (cada 1-2 s en el primer minuto) → `chequeo.py` huecos con 0 ERROR (U21).
- [x] NUEVO en `chequeo.py` (8-dic, hecho): (13) mini-personaje quieto > 3 s = ERROR, bucle > 8 s = AVISO · (14) toma con 3D sin `ambientacion` o con `sombra: false` = ERROR · (15) reparto U21 del video (minis < 12 % o > 40 % = AVISO). Probado contra las tomas viejas: 13 minis posando + 11 tomas sin SSAO (justo lo que viste).
- [ ] ≥ 1 elemento propio ★ por toma sacado de la frase (U6/§R51); ≥ 3 animaciones nuevas en el video, anotadas en `ESTADO.md` § «Animaciones nuevas» (§R48).
- [ ] Clips reales del juego intercalados, ≤ 20 s sin clip (U13); clips vetados fuera (018 004 052 037 076 079 074 033 053 088 089 091 063 064 099 104 116 110 121).
- [ ] Mapas = mapa M original con sus letras; fondo = mapa M del continente plano (U14/U15); zona en foco con 3-8 elementos del juego (U16); árboles y utilería de `biblioteca.py`.
- [ ] Tarjeta de personaje con la CARA (§R44).
- [ ] **Cruce de los 60 mensajes del usuario (9-dic, «no perdiste mis mensajes?»), lo que faltaba:**
  - [ ] ≥ 50 % del video en tomas Atlas (5-dic): suma de segundos de tomas ≥ ½ de la duración tras `tiempo` (el 60 % de mapa 2D con placas cuenta como Atlas).
  - [ ] GANCHO = escaparate del kit (8-dic 21:17): los primeros segundos son la MEJOR toma Atlas del video (pelea de farmeo con relieve o inmersión), no un clip ni el kit viejo; después se mezcla.
  - [ ] Fondo y letrero de la MISMA zona (9-dic 02:50: «dice Silithus pero el fondo muestra Vallefresno»): el título, la losa y el mapa M de fondo nombran el mismo lugar; se mira en la hoja.
  - [ ] Posiciones con coordenadas de Wowhead sobre el mapa M (9-dic 03:07, Cuna del Invierno: Frondavil al O/SO, Fauces de Madera en el borde O): cada punto anotado con su x,y en `tomas.py` y comprobado en la hoja.
  - [ ] Modelo 3D antes que foto 2D (9-dic 02:52-02:55): si el bicho o el lugar existe en la biblioteca o en wow.export, va el modelo (escorpiones EN los puntos rojos, devilsaurio 3D, el volcán/montaña 3D del juego); foto 2D solo si no hay modelo.
  - [ ] La cámara MIRA a lo que la voz presenta (9-dic 02:59, Feralas): al nombrar una zona, la cámara llega a ella, nunca gira al lado contrario (`ch_encuadre` sin AVISO en ese tramo + hoja).
  - [ ] Nada fuera de cuadro (9-dic 02:56, 03:13): `ch_fuera_de_cuadro` con 0 ERROR (tarjetas, textos, efectos).
  - [ ] Iconos apilados sin parpadeo (8-dic 19:11): láminas con `ESCALON_LAMINA` (atlas.js); se mira de cerca en la hoja.
  - [ ] Acciones de los minis sin bucles feos (8-dic 21:09, el saqueo del orco): `bucle=False`, Start→Loop→End (R57).
- [ ] UNA toma de prueba con el visto bueno del usuario antes de las demás (§R54); su hoja y su video por Rayo.
- [ ] Toda toma: `python nucleo/atlas3d/chequeo.py videos/wow_oro_60/atlas/tomas` con 0 ERROR + hoja de cuadros mirada por mí Y mandada por Rayo antes de renderizar.

## C. Antes del render del MASTER
- [ ] Clips SOLO del juego original/Forever: nada de Burning Crusade, WotLK ni retail (6-dic: «pusiste escenas de una mazmorra de Burning Crusade»); hoja de clips mirada. 9-dic: candado `evitar_videos` (32 ids) + `evitar_palabras` con expansiones y servidores privados; cada tramo FIJO comprobado por título/versión con yt-dlp.
- [ ] Promesas visuales: lo que dice la voz se ve en ese momento (`promesas.md` + `previews/promesas_NN.jpg`) (§R33).
- [ ] `FAB_FX_FINAL=1 fab.py wow_oro_60 fx hoja`: cada animación en su cuadro final, mandada por Rayo.
- [ ] `fab.py wow_oro_60 chequeo` (detectores de negro/congelado/franjas + hoja).

## D. MASTER
- [ ] `fab.py wow_oro_60 verificar` + hoja de detectores mirada.
- [ ] Sonidos y citas que nombra la voz se oyen en la mezcla FINAL (Whisper + `previews/citas_audio.mp3`) (§R17, §R04-10).
- [ ] Revisión final del hilo en esfuerzo extra; MASTER por Rayo.
- [ ] Subir privado + programar en el hueco válido (§R43), monetización completa (§R07), panel y BITÁCORA al día.
