# Investigación: «Los 20 EASTER EGGS más difíciles de los Zombies de CoD» (Expediente 141)

Fecha: 22-dic-2026 · Formato: cuenta regresiva de 20, ~14:30-15:00 min (~100 frases) · Base de formato: `videos/cod_sin_resolver/investigacion.md`.
Variable del episodio: **«lo resolvieron… pero les costó»** (hermano de `cod_sin_resolver`). Cada puesto es un Easter egg PRINCIPAL (o el final de un mapa) que la comunidad sí terminó, con QUÉ lo hacía difícil (jugadores obligatorios, pasos que nadie veía, cifras, rondas, cuelgues) y CÓMO/CUÁNDO cayó (primer equipo, fecha, días tras el estreno). Orden: de «lo sacaron en un día» (20) a «24 días y con trampas» (1).

**Arranque: ALCANZA.** 33 candidatos evaluados → 6 fuera por repetidos (ya contados) → 4 fuera por fáciles o sin fuente → **23 limpios** → 20 en ranking + 3 suplentes (+ 4 de reserva débil).

**No repite** nada de los videos anteriores (grep sobre `guion.py` de `cod_misterios`, `cod_mitos_zombies`, `cod_mandela_zombies`, `cod_zombies_eliminado`, `cod_sin_resolver`, `cod_cambios_zombies`, `cod_bo3_cortado`, `cod_villanos_zombies`). Fuera por repetidos aunque salían en las fuentes:
- `cod_misterios`: el concierto/guitarra de IX (930 días, scripts descompilados, p18b), el corazón de Der Eisendrache (Drew Marlowe, p09), la calavera con escopetas de BO2 (p17), el cifrado y la cara de Alcatraz (p04/p10), Blundell en Morse (p12), el «Easter egg imposible» de Blundell (p02). **Por eso el «XI Destroyer» de IX (resuelto 3 años después, gfinity) queda FUERA**.
- `cod_sin_resolver`: todos los cifrados de BO3/BO4 (incl. The Giant, 3.958 días con IA) y las pantallas de Pruebas de Cold War.
- `cod_cambios_zombies` p08 («El apocalipsis para un jugador»): ya contó que el Moon original pedía equipo y requisitos previos y que en BO3 se hace solo. **El n.º 19 (Moon) NO repite eso**: solo el paso de la bola flotante, el «Simón dice» triple y el día que tardaron.
- `cod_mitos_zombies` / `cod_mandela_zombies` / `cod_zombies_eliminado` / `cod_bo3_cortado` / `cod_villanos_zombies`: ningún Easter egg principal contado como «difícil». Ojo de roce: Brutus/Alcatraz (villanos #7) y Kowakujō (villanos #15) → no se usan como villano aquí.

**Cómo verifiqué:**
- **Wiki de CoD por API** (`callofduty.fandom.com/api.php?action=parse&prop=wikitext`): Fly_Trap, Ensemble_Cast, Richtofen's_Grand_Scheme, Little_Lost_Girl, Tower_of_Babble, High_Maintenance, Mined_Games, Time_Travel_Will_Tell, Casimir_Mechanism, Apocalypse_Averted, My_Brother's_Keeper, Love_and_War, Seeds_of_Doubt, For_The_Good_Of_All, A_Better_Tomorrow, Soul-Less, Pest_Control, Sooooul_Key, Dark_Reunion, Fireworks_(quest), Abandon_Ship, Blood_of_the_Dead, Classified, Dust_To_Dust_(Zombies), Kowakujō/Main_Quest, Totenreich/Main_Quest, Seal_the_Deal, Super_Easter_Egg, Golden_Spork + páginas de cada mapa y de cada juego (fechas de salida).
- **Recuento con fecha de «días hasta completarlo»** (BO1→BO3): Gameranx, Kevin Thielenhaus, 13-sep-2016, «Call of Duty: Zombies – Overview Of Every Easter Egg | Completion History» (`gameranx.com/features/id/73743/...`). Cuenta desde la salida de cada DLC hasta el primer video completo en YouTube.
- **Noticias con fecha:** Charlie Intel (Classified, Voyage, Blood of the Dead, Alpha Omega), Gameranx (Classified 6-nov-2018; Radioactive Thing 7-jul-2017), Kotaku (Classified «25 días» y el récord de 9 días de Revelations), MaroonersRock (Revelations, 15-sep-2016), PCGamesN (carrera de BO7, 15-nov-2025), Beebom (Ashes «más de 11 horas»), ComicBook/Tracker.gg (Die Maschine), OpenCritic/TheGamer (Liberty Falls 25-oct-2024), ScreenRant (pasos más difíciles, 15-abr-2021; quests más difíciles, 23-may-2021).
- **Videos de los primeros** (`yt-dlp` con fecha de subida y descripción): SmartGuy (resube sus directos de Twitch con la fecha exacta en la descripción), Nick Greenway/BigHeck225, TheGamingRevolution, NoahJ456, MrRoflWaffles, JCbackfire, PLAYtheGAME, PrestigeIsKey, LoGLegendsofGaming, ODAGamingClan, Eddie100792, MrTLexify/Lex Lounge; y las crónicas de evanf1997 («The Wildest 236 Hours In Zombies History», 16-ene-2026; «The Story of the HARDEST Zombies Easter Egg», 18-nov-2026; «The Story of the Gorod Krovi Miracle», 1-dic-2025) por descripción y capítulos (YouTube bloqueó los subtítulos: «not a bot»).
- **Clips:** hojas 2×2 de 320 px (yt-dlp `--download-sections` de 1 s, sin bajar videos enteros) en `hojas/<id>_<s1-s2-s3-s4>.jpg` (orden: arriba-izq, arriba-der, abajo-izq, abajo-der), miradas una por una.

**Confianza:** ALTA = fecha y equipo de fuente con fecha (noticia o video del propio equipo) + requisito en la wiki · MEDIA = días según un recuento (Gameranx) o un solo video, requisito en la wiki · BAJA = depende de un título de video o de una fuente sin fecha.
**Clips:** ✔ cuadro = visto en la hoja y es ESO · ≈ = lugar/mapa correcto sin el objeto exacto, o solo frase de búsqueda · ✘ = visto y PROHIBIDO.
**Tono:** ironía suave con la comunidad que se desvela («seis días sin dormir… para una cinemática de dos minutos»). Nombrar a los youtubers que lo lograron está bien (son hechos públicos); nunca su cara ni su facecam.

**Discrepancias señaladas:** Classified 24 días (Charlie Intel) vs. 25 (Kotaku) → usar «más de tres semanas» o «24 días» (Charlie Intel es la fuente más directa: da la fecha, 5-nov-2018). Revelations 9 días (MaroonersRock y Kotaku) vs. «10 días / 236 horas» (evanf1997) → usar «nueve días»; las 236 horas solo como «casi diez días». IX: SmartGuy (15-oct-2018) y MrRoflWaffles (video del 16-oct-2018) se dicen «primeros del mundo» → por eso IX queda de suplente.

---

## A. Ranking (orden final 20→1)

### 20. La trampa para moscas de Der Riese (World at War, 2009)
- **Qué es:** con un arma del Pack-a-Punch hay que dispararle a un panel escondido en un callejón junto al laboratorio; salen ocho objetos volando en anillo y se esconden en tres sitios fijos: un osito con un cuchillo Bowie en una ventana alta, otro osito con una botella de Juggernog y una M1911 mejorada en una jaula junto a la Trench Gun, y un mono-bomba con granadas dentro del horno junto a la Thompson (wiki Fly_Trap, «World at War & Black Ops»).
- **Por qué era difícil:** nada te dice que el panel existe; el arma tiene que estar mejorada; los objetos son diminutos y en sitios que no se miran. Samantha solo dice «vamos a jugar a las escondidas» (wiki Fly_Trap).
- **Cómo se resolvió:** «1-2 días» desde la salida (Gameranx 2016, tabla «Der Riese»). La recompensa en World at War: un logro, «Elevate Your Senses», que te dan solo por INICIARLO (wiki Fly_Trap, l. 4).
- **Dato que el jugador normal NO sabía:** en Black Ops 3 (The Giant) volvió con los tres objetos en OTROS sitios, Maxis habla en lugar de Samantha, y ahí sí paga: te da el Annihilator y un Gateworm (wiki Fly_Trap, sección The Giant y l. 4).
- **Confianza:** ALTA (pasos) · MEDIA (días).
- **Clips:** `P20KkcWnoF8@130` ≈ (la jaula junto a la Trench Gun, el osito no se distingue a 320 px) · `P20KkcWnoF8@210` ≈ (el horno de la Thompson) · `P20KkcWnoF8@30` ≈ (pasillo de Der Riese). Video de 2009 (PS3), sin voz encima en los cuadros vistos. **Prohibido:** cualquier cuadro con estandartes/esvásticas (no salió ninguno en 30-210 s; revisar cuadro a cuadro).

### 19. Moon: la bola flotante y el «Simón dice» triple (Black Ops, 2011)
- **Qué es:** el gran plan de Richtofen, el último mapa de Black Ops. Un paso: escoltar una bola flotante hasta la antena y derribarla con la Wave Gun, la única vez que el Easter egg pide esa arma (wiki Richtofen's_Grand_Scheme, «Step 1: Simon Says» y paso de la bola). Otro: el juego de colores de Simón dice, tres veces seguidas, primero con tres colores, luego cuatro, luego cinco (wiki, l. 85).
- **Por qué era difícil:** la Wave Gun sale de la caja (suerte) y la bola hay que protegerla mientras te persiguen (ScreenRant, 15-abr-2021, «Floating Ball Step»: «requires many box spins»). ScreenRant (23-may-2021) lo pone el primero de los más difíciles: «una docena de pasos», horas y cuatro jugadores.
- **Cómo se resolvió:** «1 día» (Gameranx). Moon salió el 23-ago-2011 en Xbox 360 (wiki Moon) y ese mismo día ya había un video «Completed Moon Easter egg Big Bang Theory» (LoGLegendsofGaming, `Gd68nug_MyA`, subido 23-ago-2011); GuruKidHD subió el suyo el 24-ago (`wntXcAxZcAw`).
- **Dato que el jugador normal NO sabía:** si además el equipo había cumplido los Easter eggs previos de Black Ops, el premio era los ocho Perk-a-Colas PERMANENTES y Samantha tomaba el lugar de Richtofen (wiki Super_Easter_Egg).
- **Ya salió en `cod_cambios_zombies` #8:** que el original pedía equipo y requisitos y que en BO3 se hace solo. **Aquí NO se repite**: solo bola, Simón dice y el «un día».
- **Confianza:** ALTA (pasos) · MEDIA (un día).
- **Clips:** `vLQGuWOsGqE@100` ✔ cuadro (Moon, la Wave Gun en mano, la que el paso exige) · `vLQGuWOsGqE@500` ✔ cuadro (Wave Gun contra un zombi) · `vLQGuWOsGqE@300` ≈ (interior de la base lunar). La bola flotante no salió en los cuadros: candidato `eUIgxy0jV2Q` (32 s, Wave Gun mejorada; sin comprobar) o buscar «Moon easter egg sphere wave gun no commentary».

### 18. Origins: cuatro bastones y un botón dentro de un robot gigante (Black Ops 2, 2013)
- **Qué es:** «Little Lost Girl». Hay que construir y mejorar los cuatro bastones elementales (fuego, hielo, rayo y viento) (wiki Little_Lost_Girl, requisitos) y, entre otros pasos, lanzar granadas G-Strike fuera del mapa y meterse en un robot gigante a pulsar un botón rojo (wiki, paso del G-Strike; ScreenRant 2021 «G-Strike Step»).
- **Por qué era difícil:** los robots caminan solos por el mapa y hay que estar bajo el pie correcto; cada bastón mejorado es su propia búsqueda; el paso del G-Strike es mucho más duro jugando solo (ScreenRant 2021, «G-Strike Step»).
- **Cómo se resolvió:** Origins salió el 27-ago-2013 en Xbox 360 (wiki Origins); «2 días» (Gameranx). Primeros videos con la cinemática: BlackAndRedGamer (`Xd3RI1lKhsE`, 28-ago-2013) y MrRoflWaffles «First Reactions After Completing Easter Egg Fully» (`AvV0zKyacPk`, 30-ago-2013). Un foro (callofdutyzombies.com) atribuye la primera a «Phantasy Bacon» y su equipo, sin fecha → no se usa.
- **Dato que el jugador normal NO sabía:** los tres robots se llaman Freya, Odin y Thor (nombres de dioses nórdicos), y en un paso cada bastón se coloca dentro de uno: el de hielo va en Freya (wiki Little_Lost_Girl).
- **Comentario a cruzar:** @simonbarahona2782 (`UgwQAowFtvGzBbF-9fB4AaABAg`, 22-dic) «reportándose para el easter egg de Origins… armado con el bastón de hielo y sin miedo al paso de los panzers» → **CIERTO**: el Easter egg pide los cuatro bastones, incluido el de hielo (wiki Little_Lost_Girl) y el Panzersoldat aparece en Origins desde la ronda 8 (wiki Origins).
- **Confianza:** ALTA.
- **Clips:** `8jY5BJjvBoY@120` ≈ (Origins, final del Easter egg, marca «YOTESLAYA» arriba a la derecha → recortar) · `8jY5BJjvBoY@30` ≈ (túnel con rayo azul) · **Prohibido** `8jY5BJjvBoY` 200 s en adelante: cinemática con Samantha y Eddie NIÑOS (regla del canal). Robot: ver `Y_pgwP0cvyw` abajo. · `Y_pgwP0cvyw@18` ≈ (entrar al robot; se ve el BASTÓN DE HIELO mejorado en mano; OJO: es la versión de Origins de BO3, no la de BO2) · `Y_pgwP0cvyw@24` ≈ (dentro de la cabeza del robot, BO3).

### 17. Call of the Dead: el código del faro (Black Ops, 2011)
- **Qué es:** «Ensemble Cast». Los cuatro personajes originales están atrapados en un cuarto oscuro; para sacarlos: encontrar fusibles, encender radios en orden, poner el timón del barco a las 5 en punto y mover palancas, y marcar en el faro un código de cuatro diales: **2746**, de arriba abajo (wiki Ensemble_Cast, pasos 1-6).
- **Por qué era difícil:** el código no aparece escrito; las radios son secuenciales y si las tocas antes se descuadran (wiki). Y no se puede hacer solo: la versión solitaria es otra, «Stand-in» (wiki Ensemble_Cast, cabecera).
- **Cómo se resolvió:** «1 día» (Gameranx). La guía de Eddie100792 (`cJqF70fNwlU`, 10-may-2011) pasa de 2,2 millones de vistas.
- **Dato que el jugador normal NO sabía:** al terminarlo aparece un power-up de Rayo junto a la puerta, y desde ese logro George A. Romero suelta Rayos en vez de Death Machines al morir; además, si juegas con Richtofen, la «Varilla Dorada» aparece en tu inventario en Shangri-La y en Moon (wiki Ensemble_Cast, recompensa).
- **Confianza:** ALTA (pasos) · MEDIA (un día).
- **Clips:** `EbIt2QvGAZE@4000` ≈ (Call of the Dead, acantilados y barco) · `EbIt2QvGAZE@600` ≈ (interior junto al faro) · ✘ `cJqF70fNwlU` (subtítulos de tutorial quemados en pantalla en todos los cuadros vistos: 60, 180, 300, 450). Faltan los diales del faro: buscar «Call of the Dead lighthouse dials 2746 no commentary».

### 16. TranZit: obedecer a Maxis con la luz apagada (Black Ops 2, 2012)
- **Qué es:** «Tower of Babble». Dos caminos: el de Richtofen y el de Maxis. El de Maxis solo funciona con la electricidad del mapa APAGADA (wiki Tower_of_Babble, l. 14). Un paso pide lanzar cuatro granadas EMP a cuatro farolas verdes distintas (wiki, paso 7).
- **Por qué era difícil:** apagar la luz deja el mapa sin perks; las granadas EMP solo salen de la Caja Misteriosa (wiki Tower_of_Babble: «At least one player must obtain the EMP Grenades from the Mystery Box»); en el lado Richtofen hay que matar al Avogadro con una EMP justo debajo de la torre (wiki). Y para repetir un lado tienes que completar el otro (wiki, l. 17).
- **Cómo se resolvió:** BO2 salió el 13-nov-2012 (wiki Call_of_Duty:_Black_Ops_II); «2 días» (Gameranx). PLAYtheGAME subió «Tower of Babble | Obey Maxis (First on Youtube!)» el 16-nov-2012 (`bKlmkbhyxwU`); MrRoflWaffles, la guía del lado Richtofen, el mismo 16-nov (`rB7unPEOH5k`).
- **Dato que el jugador normal NO sabía:** TranZit era el primer paso de un Easter egg de TRES mapas: el final de verdad pedía que los cuatro jugadores hubieran hecho TranZit, Die Rise y Buried del mismo lado (wiki Mined_Games, «Requirements to end the game»). Ver n.º 6.
- **Confianza:** ALTA.
- **Clips:** `urYd4l0u4MU@2800` ≈ (TranZit, niebla del camino) · `urYd4l0u4MU@3500` ≈ (niebla) · `urYd4l0u4MU@800` ≈ (interior con mesa). Sin farolas ni EMP en cuadro: buscar «Tranzit Maxis side lamp posts EMP no commentary».

### 15. Attack of the Radioactive Thing: un examen de química (Infinite Warfare, 2017)
- **Qué es:** «Soul-Less». Hay que mezclar el compuesto químico correcto; la guía de Gameranx (7-jul-2017) lista QUINCE compuestos posibles. Las radios piden pilas que llevan zombis con mochila (wiki Soul-Less).
- **Por qué era difícil:** el compuesto cambia por partida; y un paso pide cambiar el filtro de color de todo el mapa al color correcto, deducido de un número escondido («el Ojo») (wiki Soul-Less, «Step 4: Changing the Color filter»).
- **Cómo se resolvió:** el mapa salió el 6-jul-2017 en PS4 (wiki Attack_of_the_Radioactive_Thing); al día siguiente Gameranx ya publicaba cómo vencer al jefe (7-jul-2017). SmartGuy lo completó el 9-jul-2017 (`2WLhav_2tyU`, «First Completion», fecha en la descripción).
- **Dato que el jugador normal NO sabía:** la guía tuvo que traer una tabla de quince compuestos químicos reales para resolver el paso (Gameranx, 7-jul-2017): un examen de química en un mapa de zombis de los años cincuenta (el mapa ocurre en enero de 1953, wiki Attack_of_the_Radioactive_Thing).
- **Confianza:** ALTA (requisito) · MEDIA (fecha: SmartGuy no dice «primero del mundo»).
- **Clips:** `l8ibUf-PfAc@3000` ✔ cuadro (Radioactive Thing, el cangrejo gigante, jefe del Easter egg) · `l8ibUf-PfAc@2200` ≈ (coches de la gasolinera/motel) · `l8ibUf-PfAc@1400` ≈ (motel). **Prohibido `l8ibUf-PfAc@600`: menú de pausa.** Retrato del personaje en el HUD (es del juego, válido).

### 14. Shaolin Shuffle: el teléfono público que habla en Morse (Infinite Warfare, 2017)
- **Qué es:** «Pest Control». Un paso pide descifrar mensajes en código Morse que salen de un teléfono público (ScreenRant 2021, «Payphone Step»); el objetivo es recuperar la tercera pieza de la Llave del Alma y acabar con la plaga de ratas (wiki Pest_Control).
- **Por qué era difícil:** el Morse no se ve, se oye entre zombis; ScreenRant lo llama «enrevesado».
- **Cómo se resolvió:** salió el 18-abr-2017 en PS4 (wiki Shaolin_Shuffle); SmartGuy lo completó el 20-abr-2017 (`c6d3xRHTegk`, fecha en la descripción). MrRoflWaffles tituló su directo «SHAOLIN SHUFFLE EASTER EGG HUNT: RAT KILLED, ALL SYMBOLS FOUND!» (`nsA05DDcwTE`, búsqueda de YouTube; fecha sin confirmar).
- **Dato que el jugador normal NO sabía:** en Xbox y PC salió 30 días después, el 18-may-2017: los de PS4 ya lo habían resuelto un mes antes (wiki Shaolin_Shuffle).
- **Confianza:** MEDIA.
- **Clips:** `clrQXIgwTVE@30` ✔ cuadro (Shaolin Shuffle, el teléfono público con su teclado y número en pantalla) · `clrQXIgwTVE@220` ✔ cuadro (otro teléfono público, de cerca) · `clrQXIgwTVE@330` ≈ (andén del metro). **Prohibido `clrQXIgwTVE@120`: negro.** · ✘ `pTd6UaD91NA` (facecam y barras de donaciones en todos los cuadros).

### 13. Gorod Krovi: los cilindros que nadie resuelve sin una web (Black Ops 3, 2016)
- **Qué es:** «Love and War». Incubar un huevo de dragón, alimentar un generador y meter códigos según las luces de unos cilindros (ScreenRant, «Cylinder Step»: «casi imposible sin ayuda; suele pedir una web hecha por fans»). Después, las pruebas de S.O.P.H.I.A. (capítulos «Sophia trials» de evanf1997, `0o9ShJ5cbpY`).
- **Por qué era difícil:** muchos elementos con tiempo y al azar que cambian de orden cada partida (wiki Love_and_War: «co-op can be seen as preferable»).
- **Cómo se resolvió:** salió el 12-jul-2016 en PS4 (wiki Gorod_Krovi); «1 día» (Gameranx). JCbackfire subió la cinemática el 13-jul-2016 con signo de pregunta: «WORLD'S FIRST?» (`svoCN8DFafM`); SmartGuy lo completó el 14-jul (`sakzJnDth34`).
- **Dato que el jugador normal NO sabía:** si lo terminas en menos de 115 minutos desde el inicio de la partida, te dan todos los perks (wiki Love_and_War). evanf1997 lo llama «el milagro de Gorod Krovi»: hubo que adivinar una contraseña de Kronos (capítulos «Sophia and password guess», «Kronos password secrets» de `0o9ShJ5cbpY`, 1-dic-2025).
- **Confianza:** ALTA (pasos) · MEDIA (primer equipo).
- **Clips:** `nX7m47AjzmQ@3400` ≈ (Gorod Krovi, cañón y ruinas de Stalingrado) · `nX7m47AjzmQ@4600` ≈ (pelea con rayos) · `nX7m47AjzmQ@2200` ≈ (niebla). Sin cilindros en cuadro: buscar «Gorod Krovi cylinder step no commentary».

### 12. Shangri-La: cuatro jugadores, cuatro diales, al mismo segundo (Black Ops, 2011)
- **Qué es:** «Time Travel Will Tell». Desde el primer paso, los cuatro jugadores tienen que pulsar a la vez cuatro diales en el cuarto de inicio para torcer el tiempo (wiki Time_Travel_Will_Tell, requisitos «Four players» y paso 1). Luego, paneles en el puente, el meteorito del pasado y la dinamita de Brock.
- **Por qué era difícil:** sin cuatro personas es IMPOSIBLE; el mapa es estrecho (ScreenRant 2021: «muchos lo ven imposible»).
- **Cómo se resolvió:** salió el 28-jun-2011 (wiki Shangri-La); «2 días» (Gameranx); ODAGamingClan subió los pasos 1-13 el 1-jul-2011 (`2k75IIDAHr0`, `vqtbManpfqg`).
- **Dato que el jugador normal NO sabía:** el Easter egg cuenta la historia de dos exploradores, Brock y Gary, que despertaron el eclipse por accidente; Gary murió primero (wiki TTWT, trasfondo).
- **Confianza:** ALTA.
- **Clips:** `gu7Ou74qbZQ@1100` ≈ (Shangri-La, puente de la jungla) · `gu7Ou74qbZQ@600` ≈ (vegetación del templo) · `gu7Ou74qbZQ@200` ≈ (interior oscuro; texto pequeño de juego arriba a la izquierda). Falta el cuarto de los diales: buscar «Shangri-La dials step four players no commentary».

### 11. Die Rise: los anillos dorados de los ascensores (Black Ops 2, 2013)
- **Qué es:** «High Maintenance». Los cuatro jugadores tienen que pararse a la vez en cuatro anillos dorados encima de cuatro ascensores (wiki High_Maintenance, paso 1). Al final, golpear una torre de radio con los Galvaknuckles en el orden que marcan unas fichas de mahjong: ocho fichas, once sitios posibles (wiki, «The Mahjong Tiles»).
- **Por qué era difícil:** requiere cuatro jugadores sí o sí y dificultad Original (wiki, l. 13); las fichas cambian de sitio (wiki).
- **Cómo se resolvió:** salió el 29-ene-2013 en Xbox 360 (wiki Die_Rise); «2 días» (Gameranx); PrestigeIsKey subió «Completion & Reaction» el 1-feb-2013 (`lsNA0D9V9eQ`).
- **Dato que el jugador normal NO sabía:** un paso pide matar zombis sin parar en el piso del Buda hasta que Maxis diga «La reencarnación mostrará el camino» (wiki, paso de los 15 zombis).
- **Confianza:** ALTA.
- **Clips:** `Q_7uJ7uq0VY@110` ✔ cuadro (Die Rise, techo del dragón/anillos dorados, tutorial del paso 1) · `Q_7uJ7uq0VY@50` ≈ (azotea en llamas) · `Q_7uJ7uq0VY@80` ≈ (interior del edificio). **Logo «ToPro» arriba a la izquierda en todo el video → recortar o tapar.**

### 10. Voyage of Despair: los diales del Titanic (Black Ops 4, 2018)
- **Qué es:** «Abandon Ship». Un paso pide encontrar símbolos y relojes por todo el barco y copiarlos en juegos de diales del puente y de la popa (ScreenRant 2021, «Dials Step»: «tedioso y exige memoria»). Otro: matar zombis «catalizadores» (eléctrico, de agua, de veneno…) junto a unos enchufes para crear cuatro símbolos-teletransportador; solo uno por ronda, y luego se activan en un orden concreto (wiki Abandon_Ship).
- **Por qué era difícil:** el barco se hunde a mitad de partida y cambia el recorrido; los diales son por grupos y por zonas; el paso de los símbolos obliga a esperar ronda a ronda (wiki Abandon_Ship: «Only one Catalyst Zombie can be killed near an Outlet per round»).
- **Cómo se resolvió:** BO4 salió el 12-oct-2018 (wiki BO4); los Easter eggs se desbloquearon a las 10:00 PT de ese día (Charlie Intel). Primeros del mundo: NoahJ456, SmartGuy y beebat2, en directo (Charlie Intel); SmartGuy fecha su «WORLD FIRST» el 16-oct-2018 (`WMwLHaHSaBU`). Cuatro días.
- **Dato que el jugador normal NO sabía:** el mapa también tiene cifrados propios (wiki Voyage_of_Despair/Ciphers) → **no contarlos** (los cifrados ya salieron en `cod_sin_resolver`).
- **Confianza:** ALTA.
- **Clips:** `d1EYWdOU7nk@3800` ✔ cuadro (Voyage of Despair, «Poop Deck», cubierta del barco de noche) · `d1EYWdOU7nk@5000` ✔ cuadro (pelea en la cubierta) · `d1EYWdOU7nk@1000` ≈ (camarote). **`d1EYWdOU7nk@2500` lleva subtítulos del juego (válido pero tapa; evitar).**

### 9. The Final Reich: el gramófono que dicta números (WWII, 2017)
- **Qué es:** «Dark Reunion», el Easter egg «hardcore» que salva a Klaus. Hay que construir LAS CUATRO variantes de la pistola Tesla (wiki Dark_Reunion) y, en el bar, poner un disco en el gramófono y matar entre 30 y 50 zombis con el Red Talon; luego una luz parpadea en verde los números que hay que meter en la «Voz de Dios» (wiki Dark_Reunion; ScreenRant 2021 «Gramophone Step»).
- **Por qué era difícil:** nadie te dice cuántos zombis; el código no se lee, se cuenta en parpadeos.
- **Cómo se resolvió:** WWII salió el 3-nov-2017 (wiki Call_of_Duty:_WWII); Gameranx publicó la guía «hardcore» el 6-nov-2017: tres días.
- **Dato que el jugador normal NO sabía:** el mapa tiene DOS Easter eggs principales: el «casual» (Fireworks) y el «hardcore», y el segundo se hace a la vez que el primero (wiki Dark_Reunion: «must be completed up until the hilt of Barbarossa's sword is shot»).
- **Confianza:** ALTA (pasos) · MEDIA (tres días por fecha de guía, sin primer equipo con nombre).
- **Clips:** `0Vg25MkeFNY@3500` ≈ (Final Reich, escombros) · `0Vg25MkeFNY@7500` ≈ («Village Square», noche) · `0Vg25MkeFNY@5500` ≈ (interior con pistolas). **PROHIBIDO `0Vg25MkeFNY@1500`: estandarte rojo con emblema en cuadro.** · **Prohibido en todo el mapa:** águilas/escudos del Reich en cuadro (Final Reich y Mittelburg los tienen); gramófono sin comprobar: buscar «Final Reich gramophone red talon step no commentary».

### 8. Der Eisendrache: un arco mejorado POR jugador (Black Ops 3, 2016)
- **Qué es:** «My Brother's Keeper». Primis asalta el castillo para «borrar» al Dempsey de otra dimensión (wiki My_Brother's_Keeper). Por cada jugador de la partida hay que mejorar un arco elemental, y los pasos 2 y 6 piden arcos mejorados (wiki, requisitos).
- **Por qué era difícil:** cada arco mejorado es su propio Easter egg (cuatro distintos); con cuatro jugadores son cuatro búsquedas.
- **Cómo se resolvió:** salió el 2-feb-2016 en PS4 (wiki Der_Eisendrache); «2 días» (Gameranx); NoahJ456 subió «WORLDS FIRST "DER EISENDRACHE" EASTER EGG ENDING CUTSCENE» el 5-feb-2016 (`q4gkyalNbXc`). SmartGuy lo hizo SOLO el 6-feb (`sKP-_NSiiXk`).
- **Dato que el jugador normal NO sabía:** al final, Richtofen manda volar la Luna (wiki My_Brother's_Keeper: «blowing up Griffin Station and the Moon»).
- **Ya salió en `cod_misterios` p09:** el corazón escondido del castillo. **Aquí NO se nombra.**
- **Confianza:** ALTA.
- **Clips:** `LqsPElwy8TA@600` ✔ cuadro (Der Eisendrache con arco del Vacío mejorado, morado) · `LqsPElwy8TA@3600` ✔ cuadro (portal morado del arco) · `LqsPElwy8TA@2500` ≈ (patio del castillo).

### 7. Ascension: tres días… para una Death Machine de 90 segundos (Black Ops, 2011)
- **Qué es:** el «Mecanismo de Casimir». Un paso exige que los cuatro jugadores pulsen cuatro interruptores AL MISMO TIEMPO durante una ronda de monos espaciales (wiki Casimir_Mechanism, requisitos «Four Players»).
- **Por qué era difícil:** sincronizar a cuatro personas en plena ronda especial («cuenten de tres», dice la wiki) sin que los monos se lleven los perks.
- **Cómo se resolvió:** salió el 1-feb-2011 (wiki Ascension); «3 días», el más lento de Black Ops 1 (Gameranx).
- **Dato que el jugador normal NO sabía:** la recompensa en Black Ops 1: Gersch te da las gracias y una Death Machine por 90 segundos. En BO3, además, todos los perks (wiki Casimir_Mechanism).
- **Confianza:** ALTA.
- **Clips:** ≈ sin comprobar (YouTube bloqueó «not a bot» 3 veces): candidatos `DIr7kZIXWrU`, `ODwS6NDTuWU` (Lalogri, quizá con textos: revisar). Búsqueda: «Ascension Casimir Mechanism four switches space monkey round no commentary».

### 6. Ashes of the Damned: la carrera mundial que el ganador anuló (Black Ops 7, 2025)
- **Qué es:** «Dust To Dust», el primer Easter egg de BO7. Pide tener mejorada del todo a Ol' Tessie (el autobús), el guantelete Necrofluid y reactivar a Klaus (wiki Dust_To_Dust).
- **Por qué era difícil:** «una de las búsquedas más largas de la historia de Zombies»: la comunidad tardó «más de 11 horas» (Beebom, actualizado 17-nov-2025). Y el premio era para TODOS: el primer equipo del mundo desbloqueaba el modo Maldito (Cursed) para todos los jugadores (wiki Dust_To_Dust, «World's First completion»).
- **Cómo se resolvió:** BO7 salió el 14-nov-2025 (wiki BO7). El equipo de MrRoflWaffles terminó primero, pero un fallo hizo a un compañero invisible para los enemigos durante horas; Milo dijo: «mi victoria no cuenta» y pidió a Treyarch esperar a otro equipo; el de NoahJ456 llegó después. Treyarch: «la misión principal de Ashes of the Damned está resuelta»; el parche arregló «un fallo raro que hacía que los enemigos ignoraran a los jugadores» (PCGamesN, Ken Allsop, 15-nov-2025).
- **Dato que el jugador normal NO sabía:** el primer «primero del mundo» de la saga que el propio ganador rechazó.
- **Confianza:** ALTA.
- **Clips:** ≈ sin comprobar (YouTube bloqueó «not a bot» 3 veces): candidatos `X1GnzdEfgNs` (Mr Cheebo, sin comentarios), `ezevICetkOw`. Búsqueda: «Ashes of the Damned main quest full no commentary». Cinemática: no usar si sale facecam.

### 5. Buried: el final que pedía cuatro jugadores… con TRES Easter eggs cada uno (Black Ops 2, 2013)
- **Qué es:** «Mined Games» y el final de la historia de BO2. Cada lado necesita cuatro jugadores para completarse; el paso 6 de Richtofen exige cuatro sí o sí (wiki Mined_Games, l. 11-13 y 83). Para el final del juego, los CUATRO jugadores tenían que haber completado Tower of Babble, High Maintenance y Mined Games del MISMO lado (wiki Mined_Games, «Requirements to end the game»).
- **Por qué era difícil:** un código en cifrado de «tres en raya» (tic-tac-toe) da el nombre de tres carteles de los túneles, elegidos al azar entre cinco, que hay que golpear con los Galvaknuckles o el cuchillo Bowie (wiki Mined_Games); más tres mapas por persona.
- **Cómo se resolvió:** salió el 2-jul-2013 (wiki Buried); «2 días» (Gameranx).
- **Dato que el jugador normal NO sabía:** trece años después, el 10-ago-2026, MrTLexify (Lex Lounge) subió «World's FIRST 2 Player Buried Easter Egg Completion (No Mods)» (`8H8byLoROM0`): el Easter egg «de cuatro» hecho entre DOS.
- **Confianza:** ALTA (requisitos) · MEDIA (el «primero de dos» es la palabra del propio youtuber).
- **Clips:** `r288VblaThw@300` ≈ (Buried, pueblo subterráneo de madera) · `r288VblaThw@1200` ≈ (reja de la cárcel) · `r288VblaThw@700` ≈ (calle oscura con el Paralizador). Faltan los carteles de los túneles: buscar «Buried mined games tunnel signs no commentary».

### 4. Blood of the Dead: el regreso a Alcatraz que tardó más de cinco días (Black Ops 4, 2018)
- **Qué es:** la nueva versión de Mob of the Dead. El Easter egg pide liberar espíritus con el Escudo Espectral, abrir el cuarto secreto del alcaide con la Cuchara (o haciendo que un Brutus EMP rompa la pared en la ronda 17), y más (wiki Blood_of_the_Dead, «Most Escape Alive (Main Quest)»). Un paso: encontrar un pájaro espectral que solo se ve con el escudo, con ~40 sitios posibles, cuatro veces (ScreenRant 2021, «Spectral Bird Step»). Otro: un mensaje en Morse en la central eléctrica (capítulos «Powerhouse and Morse code» de `H1ANFDCNzx4`).
- **Por qué era difícil:** evanf1997 lo titula «la historia del Easter egg MÁS DIFÍCIL de Zombies»: «tan complejo que tardaron más de CINCO DÍAS» (descripción de `H1ANFDCNzx4`, 18-nov-2026).
- **Cómo se resolvió:** BO4 salió el 12-oct-2018; primeros del mundo: GiantWaffle, AdmiralBahroo, woops y Vulta, en directo por Twitch (Charlie Intel). NoahJ456 subió la cinemática el 18-oct-2018 (`Io-hXNGYegY`) y SmartGuy lo completó el 18-oct (`ZfcNiQb6_so`).
- **Dato que el jugador normal NO sabía:** la pared del cuarto secreto también se abre metiendo **666** en el teclado de los túneles (aparece un Brutus EMP) (wiki Blood_of_the_Dead, paso 2).
- **Ojo:** Brutus ya salió como villano (`cod_villanos_zombies` #7) y Alcatraz/su cifrado en `cod_misterios`: aquí solo el pájaro, el Morse y los cinco días.
- **Confianza:** ALTA (equipo y pasos) · MEDIA («más de cinco días» = evanf1997).
- **Clips:** `YEnHAOLvHZY@3500` ✔ cuadro (Blood of the Dead, muelles «Docks» de Alcatraz) · `YEnHAOLvHZY@5500` ≈ (Citadel) · `YEnHAOLvHZY@7500` ≈ (pelea final). Lleva subtítulos de diálogo del juego (válidos; elegir tramos sin ellos). Falta el pájaro espectral: buscar «Blood of the Dead spectral bird step no commentary».

### 3. Shadows of Evil: seis días y cuatro jugadores obligatorios (Black Ops 3, 2015)
- **Qué es:** «Apocalypse Averted». Rituales de los cuatro pecadores con sus ofrendas escondidas: la pluma del abogado va en una caja que cuelga de una grúa y solo cae si la Bestia electrifica un medidor; el cinturón de campeón cuelga de una cadena sobre el muelle (wiki Apocalypse_Averted). Luego, el Hombre Sombra.
- **Por qué era difícil:** para terminarlo hacen falta CUATRO jugadores: el paso final solo se activa con cuatro en la partida (wiki Apocalypse_Averted). Solo, se llega al Hombre Sombra y ahí se acaba. Símbolos vistos desde un tranvía en marcha (ScreenRant 2021).
- **Cómo se resolvió:** BO3 salió el 6-nov-2015 (wiki BO3); **6 días**, el más lento de la saga hasta entonces (Gameranx). Video «WORLD FIRST | Shadows of Evil Easter Egg Completion + Cutscene» de Admiral Bahroo (`XaazfgGmw98`; fecha de subida sin confirmar: YouTube bloqueó la consulta).
- **Dato que el jugador normal NO sabía:** es el ÚNICO Easter egg de BO3 que no se puede hacer solo; todos los demás sí (wiki For_The_Good_Of_All: «aside from Apocalypse Averted»).
- **Ya salió:** el chicle de SoE (`cod_misterios` #30), el filtro noir (`cod_sin_resolver` #15) y el «imposible» de Blundell → no se mencionan.
- **Confianza:** ALTA (requisito, 6 días) · BAJA (fecha del video de Bahroo).
- **Clips:** `JQyMUkZlYHM@1000` ✔ cuadro (Shadows of Evil, Morg City de noche; el HUD muestra CUATRO marcadores de jugador, justo lo que la voz dice) · `JQyMUkZlYHM@2500` ≈ (callejón de Morg City) · `JQyMUkZlYHM@4500` ≈ (ritual con luz morada) · `JQyMUkZlYHM@6300` ≈ (niebla morada). Falta la grúa de la pluma: buscar «Shadows of Evil lawyer pen crane beast no commentary».

### 2. Revelations: nueve días, el récord de la saga (Black Ops 3, 2016)
- **Qué es:** «For The Good Of All», el final de la historia de los Ultimis: abrir la Llave Invocadora y acabar con el Hombre Sombra (wiki For_The_Good_Of_All). Un paso: disparar a las lápidas con los nombres del grupo de Origins en el orden en que murieron (wiki For_The_Good_Of_All, «Step 1: Tombstones»). Otro: matar nueve Margwas en total (MaroonersRock, paso 3).
- **Por qué era difícil:** la comunidad tardó en descifrar los pasos («took a while to figure out», MaroonersRock 15-sep-2016); nada en el mapa dice el orden de las muertes de los personajes.
- **Cómo se resolvió:** salió el 6-sep-2016 en PS4 (wiki Revelations (map)). El 13-sep, en el recuento de Gameranx, seguía sin completarse. Primeros del mundo: **BigHeck225 y Nick Greenway, DOS jugadores**, en PS4 (video «First-in-the-World» `9Za1YqM6eGk`, 15-sep-2016; MaroonersRock 15-sep-2016). **Nueve días**: récord (Kotaku: «Revelations tenía el récord del Easter egg más largo: nueve días»). evanf1997: «236 horas» (`7gjuQDd4lB8`).
- **Dato que el jugador normal NO sabía:** el récord lo rompieron DOS personas, no un equipo de cuatro: BigHeck225 y Nick Greenway (MaroonersRock); y fue el único Easter egg de BO3 que el recuento de Gameranx del 13-sep tuvo que dejar «sin completar».
- **Confianza:** ALTA.
- **Clips:** `meXCXexHWHc@2500` ✔ cuadro (Revelations, portal rojo y Sirviente Apothicon morado) · `meXCXexHWHc@4000` ≈ (zona con fuego) · `meXCXexHWHc@1000` ≈ (pasillo oscuro). Faltan las lápidas: buscar «Revelations tombstones step no commentary». · `tecyU0TNQLs@50` ≈ (Revelations, la zona de inicio con las islas flotantes de las tumbas, de noche) · `tecyU0TNQLs@110` ≈ (piedra marcada, probable lápida) · `tecyU0TNQLs@20` ≈ (torre con rayos azules). **Logo «DALEK» arriba a la derecha → recortar.**

### 1. Classified: buscaron una misión que no existía (Black Ops 4, 2018)
- **Qué es:** el remake de Five (el Pentágono). Classified NO tiene misión principal: la cinemática final sale sola al llegar a la **ronda 150** (wiki Classified, l. 47 y «Main Quest»).
- **Por qué era difícil:** la comunidad pasó «semanas y semanas» buscando el Easter egg (Gameranx, 6-nov-2018); cuando por fin se supo, el problema era otro: el juego se cerraba. «Casi todo el que lo intenta sufre un cuelgue»; las partidas podían caerse pasada la ronda 60 (Gameranx).
- **Cómo se resolvió:** el 5-nov-2018, **24 días después de la salida**, Pluto, TheGamingRevo y dkdynamite consiguieron la cinemática… usando exploits (Charlie Intel). TheGamingRevolution subió «WORLD'S FIRST CLASSIFIED EASTER EGG ENDING CUTSCENE!» ese mismo día (`8LW4FfuvWhY`). Kotaku: «resuelto tras 25 días frustrantes» y rompió el récord de nueve días de Revelations.
- **Dato que el jugador normal NO sabía:** los fans se enfadaron: «pocos jugadores legítimos verán la cinemática» (Gameranx, reacciones del subreddit). En 2020, dkdynamite publicó cómo hacerlo sin tocar el mando con un fallo para saltar rondas («How To Do The Classified Easter Egg AFK In 2020 | Easy INFINITE Specialist Round Skip Glitch», `6wXtgB7RcZA`, título de YouTube).
- **Confianza:** ALTA (wiki + Charlie Intel + Gameranx; 24 vs. 25 días anotado).
- **Clips:** `BP9atYj4vTM@200` ✔ cuadro (Classified, «Conference Room» con chispas) · `BP9atYj4vTM@600` ✔ cuadro («War Room Upper Level») · `BP9atYj4vTM@1400` ≈ («Deserted Hallway», en rojo). Los nombres de zona son HUD del juego (válidos). **Marca de agua tenue «MKIceAndFire» abajo a la derecha → recortar.** Cinemática ronda 150: `lrIexgM6XqU` (sin comprobar).

### Orden final 20→1

| Puesto | Easter egg | Juego/mapa | Cuánto tardaron | Confianza | Clip principal |
|---|---|---|---|---|---|
| 20 | Fly Trap | WaW Der Riese | 1-2 días | ALTA/MEDIA | `P20KkcWnoF8@210` ≈ |
| 19 | Bola flotante y Simón dice | BO1 Moon | 1 día (mismo día del estreno) | ALTA/MEDIA | `vLQGuWOsGqE@100` ✔ (Wave Gun) |
| 18 | Cuatro bastones + robot | BO2 Origins | 2 días | ALTA | `8jY5BJjvBoY@120` ≈ |
| 17 | Código 2746 del faro | BO1 Call of the Dead | 1 día | ALTA/MEDIA | `EbIt2QvGAZE@4000` ≈ |
| 16 | Maxis con la luz apagada | BO2 TranZit | 2 días | ALTA | `urYd4l0u4MU@2800` ≈ |
| 15 | Examen de química | IW Radioactive Thing | 1-3 días | ALTA/MEDIA | `l8ibUf-PfAc@3000` ✔ (jefe) |
| 14 | Teléfono en Morse | IW Shaolin Shuffle | 2 días | MEDIA | `clrQXIgwTVE@30` ✔ (teléfono) |
| 13 | Cilindros + 115 minutos | BO3 Gorod Krovi | 1 día | ALTA/MEDIA | `nX7m47AjzmQ@3400` ≈ |
| 12 | Cuatro diales a la vez | BO1 Shangri-La | 2 días | ALTA | `gu7Ou74qbZQ@1100` ≈ |
| 11 | Anillos dorados y mahjong | BO2 Die Rise | 2 días | ALTA | `Q_7uJ7uq0VY@110` ✔ (recortar logo) |
| 10 | Diales del barco | BO4 Voyage of Despair | 4 días | ALTA | `d1EYWdOU7nk@3800` ✔ |
| 9 | Gramófono y cuatro Teslas | WWII Final Reich | 3 días | ALTA/MEDIA | `0Vg25MkeFNY@3500` ≈ |
| 8 | Un arco por jugador | BO3 Der Eisendrache | 2 días | ALTA | `LqsPElwy8TA@600` ✔ (arco) |
| 7 | Cuatro botones a la vez | BO1 Ascension | 3 días | ALTA | ≈ sin comprobar |
| 6 | Carrera anulada | BO7 Ashes of the Damned | +11 horas | ALTA | ≈ sin comprobar |
| 5 | Cuatro jugadores × tres mapas | BO2 Buried | 2 días (y de dos, 13 años después) | ALTA/MEDIA | `r288VblaThw@300` ≈ |
| 4 | Pájaro espectral y Morse | BO4 Blood of the Dead | +5 días | ALTA/MEDIA | `YEnHAOLvHZY@3500` ✔ |
| 3 | Cuatro obligatorios | BO3 Shadows of Evil | 6 días | ALTA | `JQyMUkZlYHM@1000` ✔ (4 jugadores) |
| 2 | El récord | BO3 Revelations | 9 días | ALTA | `meXCXexHWHc@2500` ✔ |
| 1 | Ronda 150 y cuelgues | BO4 Classified | 24 días | ALTA | `BP9atYj4vTM@200` ✔ |

Reparto: WaW 1 · BO1 4 · BO2 4 · BO3 4 · BO4 3 · IW 2 · WWII 1 · BO7 1 (ninguno pasa de 4).

### Suplentes (por orden)
1. **IX: dos «primeros del mundo»** (BO4, 2018): SmartGuy fecha su «WORLD FIRST» el 15-oct-2018 (`H6vOAQyaxZM`) y MrRoflWaffles sube «OFFICIAL IX EASTER EGG FIRST IN THE WORLD» el 16-oct-2018 (`axyuBvbRQ4A`). Tres días tras la salida. MEDIA. Ojo: el concierto de IX ya salió (`cod_misterios` #18): solo la misión principal y la disputa.
2. **Zombies in Spaceland** (IW, 2016): SmartGuy «WORLD FIRST» el 6-nov-2016 (`xjdvnvTP5tY`, directo de casi 4 h); IW salió el 4-nov-2016 → dos días. Gameranx marcaba «CONFIRMED COMPLETE» el 9-nov. MEDIA.
3. **Mob of the Dead – Pop Goes the Weasel** (BO2, 2013): necesita al menos dos jugadores y uno tiene que ser Weasel (Arlington) (wiki Pop_Goes_the_Weasel); «1 día» (Gameranx). MEDIA. No pasa porque BO2 ya tiene 4 y Alcatraz roza `cod_misterios`.
- Reserva débil: **Alpha Omega** (BO4, 2019: unas ocho horas tras la salida, cuatro jugadores encabezados por @The_Beebat, Charlie Intel); **Dead of the Night** (BO4: «en menos de 24 horas», Gameranx); **The Darkest Shore** (WWII: jefe Meistermeuchler y un minijuego tipo «Batalla naval», ScreenRant 2021; sin primer equipo con fecha); **Kowakujō** (BO7, 25-jun-2026: once linternas con ~10 s entre cada una, wiki Kowakujō/Main_Quest; sin primer equipo con fecha).

### Descartados (con motivo)
- **Concierto/guitarra XI de IX, corazón de Der Eisendrache, escopetas de la calavera, cifrado y cara de Alcatraz, «Easter egg imposible», todos los cifrados:** ya contados (ver cabecera).
- **Die Maschine** (Cold War): lo resolvieron en ~2 h 15-20 min (NoahJ456, Geeky Pastimes, CodeNamePizza y Starr Burrst, 13-nov-2020; ComicBook y Tracker.gg). Demasiado fácil para la lista; **sirve de contraste** en el gancho o el cierre.
- **Liberty Falls** (BO6): resuelto el mismo día del estreno, 25-oct-2024 (NoahJ, Ch0pper, Freckleston y Pizza; OpenCritic/TheGamer). Fácil.
- **Zetsubou No Shima** (BO3): «menos de 1 día» (Gameranx) y se puede solo (wiki Seeds_of_Doubt). Fácil.
- **Terminus, Citadelle des Morts, The Tomb, Shattered Veil, Reckoning (BO6), Totenreich, Astra Malorum, Paradox Junction (BO7), Firebase Z, Mauer der Toten, Forsaken (CW), Vanguard:** sin primer equipo ni tiempo con fuente fechada → «sin fuente», fuera.
- **Beast from Beyond / Rave in the Redwoods** (IW): solo títulos de video «WORLDS FIRST» sin fecha comprobada (YouTube bloqueó la consulta) → sin fuente.
- **La «Lluvia de cohetes» de Ascension con una granada** (ggrecon, 6-mar-2023): es un Easter egg menor, no difícil.
- **El Kino con el teléfono / jefe secreto de las cajas eléctricas de Kino:** mitos, no Easter eggs resueltos.

---

## B. Comentarios a cruzar

| id | Autor | Texto (resumen) | ¿Es cierto? |
|---|---|---|---|
| `Ugx4h7CQYYPzaYHCiyV4AaABAg` | @juanemmanuelnunezcelaya9899 (21-dic) | pide «un video de las búsquedas más largas de easter egg» | Petición, no dato. Encaja con el n.º 1-2: la más larga documentada es Classified (24 días, Charlie Intel), y antes Revelations (9 días, récord según Kotaku). Agradecer con remate: «te traje las más largas… y una que el ganador anuló». |
| `UgwQAowFtvGzBbF-9fB4AaABAg` | @simonbarahona2782 (22-dic) | «reportándose para el easter egg de Origins… con el bastón de hielo y sin miedo al paso de los panzers» | **CIERTO**: el Easter egg de Origins pide los cuatro bastones, incluido el de hielo (wiki Little_Lost_Girl), y el Panzersoldat sale en Origins desde la ronda 8 (wiki Origins). Va en el n.º 18. |
| `UgyaSQct7p0T5mTHj2B4AaABAg` | @yjuanqui2272 (22-dic) | «buena suerte con los easter eggs» (suscriptor 842) | Saludo, sin dato. Agradecimiento en el cierre. |
| `UgzLVJcwjfVCb2x6OG94AaABAg` | @estebancastillo67532 (21-dic) | «Día 1 pidiendo que el expediente 141 haga tutoriales de los easter eggs» | Petición (no crítica: broma amable a su favor, regla §R18 5-dic). |
| `UgzApge_UNrkYaZpund4AaABAg` | @sorciagonzalezsigfridrafae914 (18-dic) | «¿Has pensado hacer los tutoriales de los easter eggs?» | Petición, igual que la anterior: usar solo UNA de las dos. |
| `UgwlG6oospUPf7W1rsd4AaABAg` | @Bass0112 (19-dic) | en Blood of the Dead el Golden Spork Knife se puede dejar en una tina de sangre de New Industries y ya no se recupera | **Sin fuente.** La wiki (Golden_Spork) confirma la tina de sangre de la enfermería para la cuchara, pero no ese uso con el cuchillo. No usar como dato. |
| `UgwAIdog3f7zbqZ_kWB4AaABAg`… (otros ≤ 10 días) | — | Kino, TranZit, Gorod Krovi (misterios, no Easter eggs resueltos) | No encajan. |

---

## C. Ideas para el gancho (~10-25 s)
- **0-10 s, el más fuerte: Classified (n.º 1).** Contador de rondas subiendo hasta 150 sobre gameplay de Classified (`BP9atYj4vTM@200`/`@600` ✔) + golpe de «pantalla congelada» (cuelgue simulado, R48). «Veinticuatro días buscando un Easter egg… que no existía. Había que llegar a la ronda ciento cincuenta. En un juego que se cerraba en la sesenta.»
- **«No es lo único» (3 imágenes, 10-18 s):** (1) el HUD con CUATRO jugadores de Shadows of Evil (`JQyMUkZlYHM@1000` ✔); (2) Revelations con el contador «9 días» (`meXCXexHWHc@2500` ✔); (3) Ashes of the Damned: «el ganador dijo: mi victoria no cuenta» (clip ≈ sin comprobar).
- **18-25 s, la promesa:** «Veinte Easter eggs que la comunidad SÍ resolvió. Unos en un día. Otros… en semanas. Y uno con trampa.» Contraste opcional: «Die Maschine cayó en dos horas.»
- **Animaciones nuevas (R48):** (1) **reloj de arena por puesto** que se llena con los días que tardaron (1 día → 24 días), siempre visible; (2) **contador de jugadores obligatorios** (siluetas 1-4 que se encienden; «4/4 o nada»); (3) **sello «PRIMERO DEL MUNDO» tachado** para Ashes; (4) **marcador de rondas** que sube a 150 con «CRASH» en la 60 para Classified.

### Kit Atlas (≤ 10 % y solo al inicio, Expediente 141)
- **Shadows of Evil:** plano oficial de Morg City (2400×1800) `https://static.wikia.nocookie.net/callofduty/images/8/8e/Morg_City_map_BO3.jpg/revision/latest?cb=20160112010028` y vista aérea `https://static.wikia.nocookie.net/callofduty/images/5/55/Shadows_of_Evil_Overhead_BOIII.png/revision/latest?cb=20150713002136` (1920×944). **El mejor para una toma 3D** (distritos, tranvía, símbolos).
- **Classified (n.º 1 / gancho):** la wiki NO tiene plano cenital; solo la pantalla de carga 4K `https://static.wikia.nocookie.net/callofduty/images/f/f0/Classified_Loading_Screen.jpg/revision/latest?cb=20181218012248` → no sirve como mapa. Usar clip.
- **Revelations / Blood of the Dead / Buried:** sin plano oficial en la wiki (Blood of the Dead solo pantalla de carga 4K: `.../f/f5/BOTD_Loading_Screen_BO4.jpg/revision/latest?cb=20181026122702`).
- **Ashes of the Damned:** mapa táctico oficial en callofduty.com: `https://www.callofduty.com/guides/blackops7/zombies/ashes-of-the-damned` (interactivo; capturarlo).
- **Recomendación:** UNA toma Atlas en el primer minuto con Morg City (SoE, n.º 3) o el mapa táctico de Ashes (n.º 6); el resto, clips.

## D. Sonidos que hay que oír (voz callada)
| Puesto | Sonido | Clip | Nota |
|---|---|---|---|
| 20 | Samantha: «vamos a jugar a las escondidas» al disparar el panel | ≈ `P20KkcWnoF8` (sin localizar el segundo exacto) | frase en inglés, no traducir; voz de niña → solo audio, sin imagen de Samantha |
| 14 | El Morse del teléfono público de Shaolin Shuffle | ≈ `clrQXIgwTVE` (cerca de @30) | dejar ≥ 3 s sin voz |
| 9 | Los parpadeos/zumbido del gramófono de Final Reich | ≈ sin clip | opcional |

Comprobar en la mezcla FINAL con Whisper + `previews/citas_audio.mp3` (R04-10).

## E. Notas de producción
- **Tramos prohibidos:**
  - `8jY5BJjvBoY` (Origins, YOTESLAYA): 200 s en adelante = cinemática con Samantha y Eddie niños; marca «YOTESLAYA» arriba a la derecha → recorte siempre.
  - `cJqF70fNwlU` (Call of the Dead, Eddie100792): subtítulos de tutorial en pantalla → todo el video.
  - `pTd6UaD91NA` (Shaolin): facecam + barras de donaciones → todo el video.
  - `8LW4FfuvWhY` (Classified, TheGamingRevolution): logos «Revolution», tarjetas de Pluto/dkdynamite, «suscríbete» y video sugerido → todo el video (solo como fuente).
  - `l8ibUf-PfAc@600`: menú de pausa. `clrQXIgwTVE@120`: negro.
  - `0Vg25MkeFNY@1500` (Final Reich): estandarte rojo con emblema → revisar cuadro a cuadro todo tramo de Final Reich.
  - `Q_7uJ7uq0VY` (Die Rise): logo «ToPro» arriba a la izquierda → recortar siempre.
  - `BP9atYj4vTM` (Classified): marca de agua tenue abajo a la derecha → recortar.
  - `d1EYWdOU7nk@2500` y `YEnHAOLvHZY`: subtítulos de diálogo del juego (válidos, pero elegir tramos sin ellos).
  - `Y_pgwP0cvyw`: es Origins de BO3 (Chronicles), no BO2: solo si la voz no dice «Black Ops 2» en ese momento.
- **Personas reales:** MrRoflWaffles, NoahJ456, SmartGuy, TheGamingRevo, dkdynamite, Pluto, BigHeck225, Nick Greenway, GiantWaffle, AdmiralBahroo, MrTLexify: solo se nombran; nunca su cara.
- **Símbolos:** Der Riese y Final Reich sin estandartes, águilas ni esvásticas en cuadro.
- **Niños:** nada de Samantha/Eddie niños (cinemática final de Origins, finales de BO3).
- **Atlas ≤ 10 % y solo al inicio** (Expediente 141, R64).
- **Mejora propuesta:** el reloj de arena de los días como hilo conductor: el espectador ve crecer la dificultad puesto a puesto (1 día → 24 días).
