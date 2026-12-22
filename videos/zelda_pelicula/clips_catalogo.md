# Catálogo de clips reales por frase — zelda_pelicula (19-dic-2026, guion BASE)

Fuentes, ids y recortes: `fuentes_clips.py` (FUENTES_ID, RECORTE, RECORTE_ESPECIAL). Plan por frase: `plan_clips.py` (POR_FRASE).
Segundos MIRADOS en hojas propias (cuadros por seek del stream de 360p; hojas de 640x360 con el segundo impreso; fuera del repo,
en `%TEMP%/claude/zelda_scan/`, hojas `V_*.jpg` = los 3 cuadros de cada clip). Cada clip elegido se revisó en 3 cuadros (+0,5 s,
+4,3 s, +8,1 s); los recortes de IMAGI, IGN, NES y TOTK se comprobaron sobre esos cuadros ya recortados (`_recortes.jpg`).
Un clip = ~8,6 s desde el segundo dado. Claves de frase desde 0 (`frases()`); el 22-dic se AÑADEN claves (intro, d1..dN y los
veredictos al final de cada fans_*), las de abajo no cambian.
Tipo: **E** = se ve exactamente lo que nombra la frase · **A** = APOYO (no existe video de eso: actores, Wes Ball, Imamura, fechas,
taquilla, Sony, Netflix, Iwata; va con pegatina/MG encima; el clip es de Zelda y no contradice a la voz) · **S** = sin clip ·
**R** = recreación de fans. En este video no hay S ni R. Nada repetido de navi_secretos ni oot_* (§R28; cruzado con sus busquedas).

## Fuentes
| alias | id | res. | qué es | aviso general |
|---|---|---|---|---|
| LPA | _KO2a83jfas | 1080 | LongplayArchive, OoT N64 completo | caja 0,06 arr./abj.; NUNCA 85-110, 1924-1935, 33620-33632, 33676+ |
| CINE | L45cq1H2d1s | 2160 | Gamer's Little Playground, REMAKE de OoT, todas las cinemáticas | limpio; textos del juego en inglés |
| MMA | tvmMygmDSX4 | 1080 | LongplayArchive, Majora's Mask N64 | mismo marco que LPA |
| **BOTW** | UH2mAfvC2HI | 1080 | Gamer's Little Playground, Breath of the Wild, todas las cinemáticas (con tramos jugados y su HUD) | limpio; sin capítulos |
| **TOTK** | BlMBfwDUcPM | 2160 | Gamer's Little Playground, Tears of the Kingdom, todas las cinemáticas | flechita «▷» del juego abajo a la der. → recorte 0,04 |
| **NES** | uw-dDRszydY | 720 | LongplayArchive, The Legend of Zelda (NES, 1986) | 4:3; HUD arriba → caja (0, 0,24, 0, 0); el título (s 1) sin recorte |
| **TOON** | OE4VkfYaP1w | 1080 | GamePlayersUniverse, caricatura de 1989, ep. 1 «The Ringer» (episodio original) | 4:3 limpio; NUNCA 0-60 (Super Mario Super Show con actores) |
| **IMAGI** | tTmK1pu4ZjU | 720 | Larry Bundy Jr, el piloto CGI de Imagi (quemados del estudio «Wed 28-Mar-2007») | marca «YouTube.com/Larry» → caja (0,19, 0,122, 0,11, 0,183) |
| **IGN** | HBCzkz3gHb8 | 720 | IGN (canal oficial), el tráiler de imagen real del 1-abr-2008 | buzón + mosca de IGN → caja (0, 0,12, 0,125, 0,108); NUNCA 0-10 («IGN.COM PRESENTS») |
| **BEEDLE** (22-dic) | kWNv4lWM2A0 | ¿? | ZeldaCentral, BotW Switch 2 Edition, walkthrough parte 9 «Beedle & Blood Moon», sin comentarios | limpio: HUD del juego, sin cara ni marca del canal; pantallas de carga con el logo del juego (487, 1451, 1600-1610). Altura sin comprobar (el 22-dic solo respondía android_vr, que lista 360p) |

## Por frase
| Frase | Empieza | T | Elegido (FUENTE s — qué se ve) · alternativas | Ojo / recorte |
|---|---|---|---|---|
| fans_voz·0 | El miedo número uno | E | **BOTW 74** Link despierta en el Santuario de la Vida, abre los ojos y no dice nada («Open your eyes» del juego) | — |
| fans_voz·1 | En casi cuarenta años | E | **BOTW 326** Link callado ante el anciano; en 330 las OPCIONES de respuesta del juego («eres tú quien habla») | 334 primer plano del anciano |
| fans_voz·2 | Y no lo dice cualquiera | A | **MMA 2200** Skull Kid en la torre del reloj con los fuegos artificiales (Majora's Mask; Imamura = pegatina) | — |
| fans_voz·3 | Wes Ball, el director | A | **TOTK 140** Zelda le habla a Link en la cueva, él solo escucha (Wes Ball = pegatina) | texto del juego |
| fans_juego·0 | La segunda gran pregunta | A | **TOTK 410** los murales de la historia bajo el castillo | texto del juego |
| fans_juego·1 | Miyamoto dijo que es | A | **NES 1** pantalla de título «THE LEGEND OF ZELDA ©1986 NINTENDO» (40 años de saga) | 9 cambia el color de fondo; RECORTE_ESPECIAL 0 |
| fans_juego·2 | Pero en noviembre de 2025 | A | **BOTW 12815** Medoh vuela sobre el desierto y la roca (rodaje = foto encima) | — |
| fans_juego·3 | Zelda con ropa azul | E | **BOTW 5390** Zelda con su ropa AZUL de aventurera y la tableta, Link detrás (5390-5398) · 2.º beat (Link de verde + silla): **CINE 9495** Link adulto de verde sobre Epona | la silla con la Trifuerza grabada NO está en ningún juego encontrado → foto del rodaje encima; 9503 rótulo «Kakariko Village» del juego |
| fans_juego·4 | Dos días después | A | **BOTW 13170** aldea Rito y Link con Teba (fotos de Nintendo = pegatina) | texto del juego |
| fans_ganon·0 | La tercera: el villano | E | **TOTK 26580** Ganondorf despierta, ojos encendidos (26580-26588) | texto del juego en 26584 |
| fans_ganon·1 | Nintendo no ha dicho | E | **TOTK 26660** primer plano de Ganondorf y el rótulo del juego «DEMON KING GANONDORF» (26664); 26668 de cuerpo entero | actor = pegatina |
| fans_ganon·2 | Y la pista más grande | E | **CINE 2908** la Trifuerza dorada entra a pantalla (2912-2916), relato de Zelda en el jardín | 2908 destello blanco |
| fans_ganon·3 | Y en cualquier Zelda | E | **CINE 17708** Ganondorf en su órgano; en 17716 la Trifuerza del Poder brilla en su mano | — |
| fans_musica·0 | La cuarta pregunta | A | **LPA 9055** Link toca la ocarina ante la Puerta del Tiempo (pentagrama del juego) | 9063 la puerta |
| fans_musica·1 | Esta melodía | E | **NES 118** el mundo exterior de Zelda NES, donde suena el tema de Koji Kondo | caja sin HUD |
| fans_musica·2 | Y Nintendo no ha dicho | A | **NES 140** sigue el mundo exterior (Octoroks, arbustos) | — |
| quienes·0 | Ahora, la pareja | E | **BOTW 5590** Zelda con la rana en las manos y Link a su lado (5598) · 2.º beat: **BOTW 5611** Link y Zelda en otro recuerdo | 5604 fundido blanco: si la frase se parte, POR_BEAT |
| quienes·1 | Zelda es Bo Bragason | A | **BOTW 5480** Zelda de azul, de cerca, con la tableta (Bo Bragason = foto encima) | — |
| quienes·2 | Y Link es Benjamin | A | **TOTK 330** Link y Zelda con antorchas, Link en primer plano (Ainsworth = foto) | — |
| quienes·3 | Tenía ocho años | E | **BOTW 288** Link en el borde de la meseta y entra el logo «ZELDA BREATH OF THE WILD» (293) · BOTW 278 (sale corriendo) | — |
| quienes·4 | Cuando se anunciaron | A | **TOTK 185** Link de espaldas y luego Link y Zelda en la cueva | — |
| equipo·0 | Detrás de cámaras | A | **CINE 2280** Ciudadela del remake: Link con el guardia | — |
| equipo·1 | La dirige Wes Ball | A | **TOTK 2040** Link en las islas del cielo (lo «Miyazaki» del juego) | — |
| equipo·2 | La producen Miyamoto | A | **BOTW 5655** Zelda de azul, cabizbaja; 5663 bosque | logos de Sony/Nintendo = MG |
| equipo·3 | Se filmó en Nueva Zelanda | A | **LPA 3125** Link niño sale al Campo de Hyrule (3129 rótulo «Hyrule Field» del juego) | 3125 buzón de cinemática |
| fechas·0 | Y la fecha ya bailó | A | **MMA 2316** el reloj del HUD de Majora «04:57» en la torre | 2316 fundido; 2324 «You got the Ocarina of Time back!» |
| fechas·1 | Primero era el 26 | A | **CINE 2550** Link y Malon con Navi en la Ciudadela | fechas = MG |
| fechas·2 | Se estrena el 30 de abril | A | **LPA 9145** Link NIÑO saca la Espada Maestra (Día del Niño); 9153 la Trifuerza | — |
| fechas·3 | Y la vara está altísima | A | **TOTK 17215** Link con la Espada Maestra entre pétalos de luz | NADA de Mario en pantalla (§R04-3): taquilla = MG |
| fechas·4 | Pero esas eran animadas | A | **BOTW 14695** Zelda al sol, de perfil (14695-14703) | — |
| intentos·0 | Y no es el primer intento | A | **BOTW 2795** tapiz de la Calamidad con su texto | — |
| intentos·1 | En 1989 Link tuvo | E | **TOON 677** caricatura de 1989 ORIGINAL: Zelda y Link discuten y él suelta «Well, excuse me, princess!» (683,2-685,2) · TOON 102 (104,6 «oh, excuse me, princess») | 4:3, el 16:9 recorta arriba/abajo |
| intentos·2 | En 2007, un estudio | E | **IMAGI 55** piloto CGI de Imagi: Zelda (55), Ganon/monstruos (59), Zelda y Link (63) | caja: fuera «YouTube.com/Larry» y quemados |
| intentos·3 | En 2008, un tráiler | E | **IGN 104** tráiler de broma de IGN: Link de imagen real (104, 108) y Zelda (112) | caja: fuera mosca de IGN |
| intentos·4 | Y en 2015 se habló | A | **BOTW 15340** el Gran Árbol Deku en el Bosque Kolog (Netflix/Iwata = pegatina) | texto del juego |
| intentos·5 | Así que este Direct | A | **TOTK 4013** Link en caída libre desde el cielo (en movimiento); 4021 HUD del juego | 4010 era el mapa: por eso 4013 |
| cierre·0 | Ahora te toca a ti | A | **TOTK 1240** isla del cielo, Link | texto del juego |
| cierre·1 | Y si quieres saber | E | **CINE 8320** Link niño con la Espada Maestra y Navi brillando a su lado (8320, 8328) | — |

Recuento: 38 frases con clip; **14 E** (se ve lo que se nombra; 3 de ellas con material ORIGINAL no jugable: caricatura, piloto
de Imagi, tráiler de IGN) · **24 A** (apoyo de Zelda con MG/pegatina encima: actores, Wes Ball, Imamura, rodaje, fechas, Mario,
Sony, Netflix, Iwata) · 0 S · 0 R.
No encontrado: la **silla de montar con la Trifuerza grabada** (no existe en ningún juego mirado; la silla de Epona del remake no
la lleva) → foto del rodaje encima del 2.º beat de fans_juego·3. El tráiler de IGN y el piloto de Imagi solo existen en buzón y con
mosca/marca encima: van con caja (comprobada). La caricatura de WildBrain (dueña oficial) no abre desde aquí: se usa el episodio
completo de GamePlayersUniverse (limpio).

## Por frase — frases nuevas del 22-dic (intro, d1-d3 y veredictos)
Mirados en el **storyboard sb0** de YouTube (320x180, un cuadro cada ~10 s), NO en cuadros sueltos del stream: el 22-dic YouTube
pedía «confirma que no eres un bot» a esta IP en los clientes web/tv/ios y el único que respondía (android_vr) daba 403 al bajar
el video, así que el chequeo de 3 cuadros (+0,5/+4,3/+8,1) se hizo con los 3 cuadros del storyboard que rodean la ventana
(el de ≤ s, ~s+10 y ~s+20). Un corte o fundido de < 10 s DENTRO de la ventana no se ve así: revisar en `previews/medios_*.jpg`
tras `medios`. Hojas: `%TEMP%/claude/zelda_scan2/V_22dic_1..3.jpg` (elegidos) y `C_*.jpg` (candidatos).

| Frase | Empieza | T | Elegido (FUENTE s — qué se ve) · alternativas | Ojo / recorte |
|---|---|---|---|---|
| intro·0 | Un castillo blanco en medio del valle | E | **BOTW 560** el castillo de Hyrule en medio del valle desde la Torre de la Meseta (559, 569 con la malicia) — el gancho | texto del juego (Zelda: «You have been asleep for the past 100 years»); 579 la Calamidad rodea el castillo (sigue sirviendo) |
| intro·1 | Nintendo por fin enseñó | A | **TOTK 3036** Link en el borde de la isla del cielo y se lanza hacia Hyrule (3038, 3048) | 3028 rótulo de misión «To the Kingdom of Hyrule» (juego); Miyamoto = pegatina |
| intro·2 | Te digo qué sacaron | A | **TOTK 4128** Link a caballo en el Puesto de Vigilancia (4128, 4138) | HUD del juego |
| d1·0 | Lo más importante no salió | A | **CINE 16815** Sheik se vuelve Zelda adulta (16810 el vestido, 16820 su cara) | Miyamoto = pegatina |
| d1·1 | La Trifuerza representa tres virtudes | E | **CINE 16700** la Trifuerza dorada en el cielo y Sheik: «the balance that weighs three aspects of the spirit: power, wisdom, and courage» (16710) | si se alarga: sigue la Trifuerza hasta 16740 |
| d1·2 | Según Miyamoto, la película cuenta | E | **CINE 16748** «Seven years ago, when Ganondorf seized the Triforce, it broke into three parts» con las 3 luces (16750); 16760 «All he received was the Triforce of Power» | 16740 aún la Trifuerza entera (sin problema). Alt.: CINE 8455 Ganondorf «Now this world and the Triforce… belong to me!» |
| d2·0 | Lo segundo: el mundo | E | **BOTW 668** panorámica de Hyrule desde la Meseta con el castillo y la Montaña de la Muerte (669, 679) | cuadro de diálogo del anciano (juego) |
| d2·1 | Una Luna de Sangre, roja | E | **BOTW 3535** la LUNA DE SANGRE sube (3537) y «Ganon's power grows… blood moon» (3547) · 2.º beat (espada en su pedestal): **CINE 8273** Espada Maestra en su pedestal del Templo del Tiempo con el haz de luz (8275, 8285) · otra: BOTW 7605 pedestal del Árbol Deku (7613) | 3527 aún paisaje rojo con HUD; 3557 resucitan los monstruos (sigue siendo la Luna) |
| d2·2 | Y ojo aquí: islas de roca flotando | E | **TOTK 1068** Link al borde de la Isla de los Albores con islas flotando entre las nubes y salta (1069, 1079) | 1059 aún dentro del templo; distinto de equipo·1 (2040) y cierre·0 (1240) |
| d2·3 | Y desfilan los pueblos | E | **BOTW 8303** Yunobo, el goron (8302), y el rótulo «YUNOBO Goron Youth» (8312) · beats extra: **BOTW 13064** Saki (rito de plumas rosas) y la aldea Orni colgada (13077) · **BOTW 4447** rótulo «ZORA'S DOMAIN» y la ciudad azul (4456) · **BOTW 10426** desierto de Gerudo (10430) | 8322 ya es gameplay en Ciudad Goron; el desierto NO trae ruinas claras (A) |
| d3·0 | Lo tercero: caras nuevas | A | **BOTW 3884** los campeones en el Santuario: Daruk (3876), Mipha (3886), Urbosa (3896) | Wes Ball y actores = pegatina |
| d3·1 | Impa, la sheikah | E | **BOTW 2636** Impa en su casa de Kakariko (2637; 2647 «I am much older now…») · 2.º beat (Beedle): **BEEDLE 864** Beedle en su puesto con la mochila (855, 865) | 2627 Link entra por la puerta; 865 opciones de diálogo y 875 menú de la tienda (juego) |
| d3·2 | Y en el tráiler pasa un mercader | E | **BEEDLE 845** Beedle en el Establo Ribera con su MOCHILA gigante: «The name's Beedle» (845, 855) | no hay plano de Beedle CAMINANDO con la mochila (el tráiler lo muestra andando): sale sentado en su puesto |
| d3·3 | Y el rey Rhoam | E | **BOTW 5703** el rey Rhoam vivo, de cerca (5704) y con Zelda (5714) | 5694 Zelda y Link (antes de la ventana); distinto de equipo·2 (5655) |
| fans_voz·4 | ¿Y en el tráiler? Link corre | E | **CINE 8864** Link adulto despierta en el Templo del Tiempo y NO habla, solo Navi (8865, 8875 primer plano serio) | es el Link del remake de OoT, no BotW/TotK: en BotW/TotK no hallé un primer plano de Link de ≥ 9 s (BOTW 4526 y TOTK 700 duran menos de 10 s) |
| fans_juego·5 | Y el tráiler le da la razón | E | **BOTW 17276** Zelda de AZUL, de espaldas (17273) y se voltea (17283) — final del juego | distinto de fans_juego·3 (5390); 17293 ya es plano abierto |
| fans_ganon·4 | Y en el Direct se confirmó | E | **TOTK 20798** Ganondorf gerudo, piel morena y pelo rojo, aprieta el puño (20798) y sonríe (20808) | 20788 era la piedra de Rauru: por eso 20798; distinto de 26580/26660. Uli Latukefu = pegatina |
| fans_musica·3 | ¿Y en el Direct? Ni una palabra | A | **CINE 8074** Zelda niña y Link tocan la ocarina con el pentagrama del juego «The melody that opens the Door of Time» (8075, 8085) | distinto de fans_musica·0 (LPA 9055) |
| quienes·5 | Pues para los que se quejaron | E | **BOTW 17201** Link y Zelda juntos en la colina (17203) y Zelda de cerca: trenza y azul (17213) | 17193 plano general con los dos chiquitos. Alt.: BOTW 10230 los dos de perfil, primer plano (plano corto: < 10 s) |
| fechas·5 | Y el tráiler lo deja en pantalla | A | **TOTK 16948** la Espada Maestra clavada con Link y Zelda en el bosque (16950) y la mano de Link en la empuñadura (16960) | fecha = MG; distinto de fechas·3 (17215) |

Recuento 22-dic: 20 frases nuevas; **14 E** · **6 A** (intro·1, intro·2, d1·0, d3·0, fans_musica·3, fechas·5) · 0 S · 0 R.
Total del video: 58 frases con clip (28 E · 30 A). Fuente nueva: BEEDLE.
No encontrado: Beedle **caminando** con la mochila (sale sentado en su puesto, mochila incluida); un desierto **con ruinas**
claras (BOTW 10426 es desierto con construcciones al fondo); un rito de plumas **rojas** (Saki es rosa; Revali, azul; Teba,
blanco); un primer plano de Link de BotW/TotK de ≥ 9 s (se usó el Link adulto del remake de OoT).

`busquedas.json` por beat sale de `python plan_clips.py` cuando exista `beats.json` (tras `tiempo`); hasta entonces el script deja
`busquedas_frases.json` (por frase, mismo formato `{url, desde}`).
