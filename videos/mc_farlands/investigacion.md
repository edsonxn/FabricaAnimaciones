# Investigación: THE FAR LANDS (Mapped in Blocks, EN, ~10 min)
Fecha de la investigación: 19-dic-2026. Todo lo de abajo se leyó en su fuente (URL al final de cada hecho). Lo que no se pudo leer va como **UNVERIFIED**.
Fuentes base: MCW = minecraft.wiki · FLJ = https://minecraft.wiki/w/Far_Lands_(Java_Edition) · FL = https://minecraft.wiki/w/Far_Lands · FLB = https://minecraft.wiki/w/Far_Lands_(Bedrock_Edition)

## 1. Qué son, dónde empiezan y por qué
1. **Qué son:** «a terrain generation bug» y frontera dura causada por *integer overflow* en los generadores de ruido que dan forma al terreno; producen «massive, spongy terrain walls». — FL https://minecraft.wiki/w/Far_Lands
2. **Coordenada exacta (Java, ≤ Beta 1.7.3):** «The initial Far Lands set occurs between **12,550,821 and 12,550,824** on the positive X and Z axes»; lado negativo **−12,550,824**. El número sale de 2³¹ ÷ 171.103 ≈ **12,550,824.053** (171.103 = incremento por bloque del *low/high noise*); el muestreo cada 4 bloques y un desfase aleatorio [0, 256) mueven el inicio unos bloques. — FLJ
   - Ojo: la página general FL solo da 12,550,824; Kurt y Wikipedia usan 12,550,821 (lado positivo). Usar «about 12.55 million blocks» en la voz.
3. **Qué ruido falla:** el terreno usa Perlin de **16 octaves** en los generadores **Low Noise** y **High Noise**; cada uno convierte su entrada a entero de 32 bits; pasado el límite, el entero se queda en 2³¹−1 y los mismos valores de ruido se repiten a lo largo de ese eje. — FLJ. Esos dos generadores (más **Selector Noise**) nacen con la reescritura del terreno de **Infdev 20100327 (27-mar-2010)**. — https://minecraft.wiki/w/Java_Edition_Infdev_20100327
4. **Tipos (nombres oficiales de la wiki):**
   - **Edge Far Lands / «the Loop»** (desborda 1 eje): pared del tope del mapa hasta el bedrock con «long spongy-like holes», patrón «Swiss Cheese Wall».
   - **Corner Far Lands / «the Stack»** (2 ejes): capas que «stack on top of another repeatedly until it reaches the height limit», normalmente **5-7 capas**: capa superior, capas secas y capas inundadas.
   - **Vertex / «the Abyss»** (3 ejes): «effectively impossible in any version without mods». — FLJ
   - Por dentro: túneles largos y oscuros; arriba y en las esquinas, superficie casi plana con árboles. — FL
5. **Farther Lands:** desborda el **Selector Noise** (escala 80 veces mayor) → empiezan en **±1,004,065,924** bloques; más estiradas, con líneas diagonales repetidas en la esquina. — FLJ (la tabla de la misma página da otro número, 42,949,673, para el selector: contradicción interna de la wiki; usar 1,004,065,924, que repite FL).
6. **Otros límites en ≤ Beta 1.7.3 (FLJ, sección Summary):**
   - **±16,777,216 (2²⁴):** el chunk de spawn se repite (Beta 1.6 Test Build 3 → Beta 1.7.3).
   - **±32,000,000:** frontera intencional: bloques inexistentes, no aparecen mobs, la luz deja de funcionar (video tjb0607 lo enseña, ver §7).
   - **±268,435,456:** parpadeo del terreno · **±2,147,483,647:** el juego se congela · **±34,359,738,368:** límite práctico sin mods.
7. **Efectos al llegar (FLJ):** lag intenso «caused by massive numbers of falling sand or gravel entities» (en un jugador; no en servidores); rayos que caen en superficies de Y=127 invisibles y sin fuego; **lluvia NEGRA** en vez de azul; la nieve no se acumula; cuevas bajo el nivel del mar inundadas; todo menos el carbón «extremely difficult to acquire»; mobs hostiles «run rampant» por la oscuridad; abundan los calamares en lo inundado.
8. **Temblor (jitter):** viene de `RenderList` (Infdev 20100624); leve a 4,096 bloques; a partir de **8,388,608** el desfase es de un bloque entero. — FLJ. La wiki aclara que el desfase de render es «purely a floating-point bug», NO causado por las Far Lands. — FL
9. **Notch (9-mar-2011, blog «The Word of Notch», post «Terrain generation, Part 1», leído en copia de archive.org):** «They're not infinite, but there's no hard limit either. It'll just get buggier and buggier the further out you are.» · posiciones de chunk en entero de 32 bits (≈ ±2 mil millones = «about 25% of the distance from where you are now to the sun») · a lo lejos «the player may move slower», «the physics starts bugging out, so the player can randomly fall into ground blocks» · **«My gut feeling is that nobody ever has so far, and nobody will. Walking that far will take a very long time. Besides, the bugs add mystery and charisma to the Far Lands.»** · terreno = ruido Perlin 3D como «density», muestreado a baja resolución (8× horizontal, 4× vertical) con interpolación lineal; fórmula exacta «a bit involved (and secret!)». — http://notch.tumblr.com/post/3746989361/terrain-generation-part-1 (original da 404; copia web.archive.org 2011)
10. **World border (Java):** borde personalizable añadido en el snapshot **14w17a** (Java 1.8); por defecto en **X/Z ±29,999,984** (diámetro 59,999,968); sigue existiendo un límite de mundo a 30 millones. — https://minecraft.wiki/w/World_border · fecha exacta de 14w17a: UNVERIFIED. FL dice que la frontera intencional de Java 1.8 quedó «more than twice as far as the former boundary» (= más del doble que las Far Lands).

## 2. Descubrimiento
11. **Primera aparición real:** «First confirmed appearance of the true Far Lands» = **Infdev 20100327 (27-mar-2010)**; antes, en **Infdev 20100227-1414**, el mundo se volvía piedra sólida pasando ±33,554,432 («first truly visible Far Lands»). Infdev generó Far Lands del 27-mar al 18-jun-2010. — FLJ · FL
12. **Quién las encontró primero:** **UNVERIFIED** (ni FL, ni FLJ, ni la página de Infdev 20100327 lo dicen).
13. **Primer video con «Far Lands» en el título:** tjb0607, «the Far Lands at X/Z 32,000,000», subido **31-mar-2011**, llegó con `/tele` (mod de comandos). Dato = lo que afirma el propio autor en su descripción. — https://www.youtube.com/watch?v=AKlDiHh95gY
14. **Cita «they're a bug but I like them»: NO EXISTE en lo leído** → no usarla. La cita verificable equivalente es «the bugs add mystery and charisma to the Far Lands» (hecho 9).
15. **Notch y el nombre de The End:** tuit del **30-jul-2011**, en plena discusión por renombrar a los Endermen «Far Landers»: «How about we just rename the "far lands" to "the end" instead?» → de ahí viene el nombre de la dimensión The End. — FL (cita https://twitter.com/notch/status/97216060708753408)

## 3. Eliminación
16. **Java:** eliminadas en **Beta 1.8 Pre-release (8-sep-2011**, «initially privately released and then leaked»); terreno más grande y plano, biomas aleatorios, nivel del mar 64→63. — https://minecraft.wiki/w/Java_Edition_Beta_1.8_Pre-release · **Beta 1.8 (Adventure Update) salió el 14-sep-2011**; las Far Lands se movieron a **±53,905,378,859,432,519** (~53.9 mil billones), inalcanzables sin mods. — https://minecraft.wiki/w/Java_Edition_Beta_1.8 · FLJ. El jitter también se arregló ahí. — FLJ
   - farlandsorbust.com/about dice «September 12, 2011 update… (Minecraft 1.8)»: contradice a MCW (8 y 14-sep). Usar MCW.
17. **Ironía oficial:** el *splash* **«Check out the far lands!»** se añadió en la MISMA versión que las quitó (Beta 1.8 Pre-release); la wiki dice que Notch las arregló «accidentally». — https://minecraft.wiki/w/Splash
18. **Sobrevivieron en el eje Y:** las Far Lands del cielo/suelo «were overlooked» en Beta 1.8; con **Customized worlds** (14w17a, Java 1.8) se podían provocar; desaparecen con la reescritura de **1.13 (18w06a)**. — FLJ
19. **Bedrock / Pocket Edition:** aparecen en **Pocket Edition 0.9.0** (mundos infinitos); empiezan en **+12,550,821 / −12,550,824** (End: +12,550,817); se quitan en **Bedrock 1.17.30** empujándolas más allá del límite de 32 bits. Bedrock usa floats de 32 bits (Java 64) → aspecto distinto: en Windows 10/Xbox One/PS4 solo «nothingness» (océano y bedrock), en móvil y Switch la Edge; existía un **skygrid** de bloques flotantes. Jitter: leve desde ±16,384, muy visible desde ±524,288; **Stripe Lands** desde ±16,777,216; pasando ±4,194,304 ya no se puede caminar normal; teletransporte topado a ±30,000,000. — FLB https://minecraft.wiki/w/Far_Lands_(Bedrock_Edition) (fechas de cada versión: UNVERIFIED)

## 4. El regreso (2026)
20. **Java 26.3 Pre-Release 1 (1-sep-2026):** nueva propiedad de depuración **`ENABLE_FARLANDS`**: «Disables the Beta 1.8 modulo patch which fixed the Far Lands and other floating-point precision bugs»; «The traditional form of the Far Lands only appear in the Nether and the End». Se activa con argumentos de Java `-DMC_DEBUG_ENABLED -DMC_DEBUG_ENABLE_FARLANDS` (no es opción del menú). — https://minecraft.wiki/w/Java_Edition_26.3_Pre-Release_1 · FLJ · descripción del video de Phoenix SC (usa además `DISABLE_LIQUID_SPREADING` y `DISABLE_FLUID_GENERATION`)
21. Con la propiedad: End desde **+12,550,817**, Nether desde **+12,550,821**; en el Nether queda un océano de lava a **Y=31**; por etapas el terreno se rompe hasta que a **±12,758,545** ya no genera nada. — FLJ
22. **No venía en las notas del parche:** la encontraron testers; Automaton (2-sep-2026) la probó y vio terreno roto cerca de X 2,814,300 / Z 2,812,300 en Espectador. — https://automaton-media.com/articles/newsjp/minecraft-far-lands-20260902-464569/ · ⚠ contradicción con MCW («solo Nether y End»): el video de Dultrax tiene capítulo «Overworld Far Lands Collapse» (2:49) → el Overworld moderno se rompe distinto. Revisar el video antes de afirmarlo.
23. **April Fools que las traiga de vuelta: UNVERIFIED** (nada encontrado).

## 5. KurtJMac — «Far Lands or Bust» (FLoB)
24. **Inicio:** Episodio #001 «The First Day» subido el **7-mar-2011** (yt-dlp, https://www.youtube.com/watch?v=Dp-IYneuHi8, 1.1 M vistas); Guinness y el infobox de Wikipedia dicen **6-mar-2011**; PCGamesN dice 28-mar-2011 (✗, minoría). Empezó como Let's Play normal; **en el episodio 11 decidió caminar al Oeste** hacia las Far Lands, sin mods ni trucos. — https://farlandsorbust.com/about.html
25. **Versión:** congelada en **Beta 1.7.3** (salió el **8-jul-2011**, https://minecraft.wiki/w/Java_Edition_Beta_1.7.3) = última con Far Lands. Su frase: «I will continue the expedition in Minecraft Beta 1.7.3 for as long as I must!» — farlandsorbust.com/about. (Lo que se deduce: el ep. 1 de marzo NO pudo grabarse en 1.7.3.)
26. **Llegada:** **sábado 4-oct-2025**, Twitch, «FLoB-a-Thon 2025 – Day 69»; pulsó F3 en **12,550,825** (un bloque dentro). Cartel: «Here Farlanders first set foot upon Far Lands! October 4, 2025.» — https://en.wikipedia.org/wiki/Far_Lands_or_Bust · https://www.pcgamesn.com/minecraft/far-lands-or-bust-ends-kurtjmac · VOD https://www.youtube.com/watch?v=fOS10VEgpuk (capítulo «4th Segment and REACHING THE FAR LANDS» desde 3:38:50) · PC Gamer 5-oct-2025 (titular «It took 14 years…»).
27. **Duración y ritmo:** «Fourteen and a half years» (farlandsorbust.com); Notch calculó en 2014 ~**800 horas** de caminata (Wikipedia); la MC Wiki, citada por Kurt, ~**820 horas**. Ritmo medido por la wiki: **4.3 bloques/s** caminando → a 6 h/día = 92,880 bloques/día ≈ **136 días** para 12.5 M. — FL
28. **Hitos de jitter (Wikipedia):** 524,288 (temp. 3) · 1,048,576 (temp. 4) · 2,097,152 (temp. 5) · 4,194,304 (ago-2020) · **8,388,608 (16-abr-2024)**. Ep. 470 (8-abr-2015): «the terrain jitter doubled». — Wikipedia · farlandsorbust.com/about
29. **Episodios:** **853** de FLoB + **295** de FLoB-a-Thon (+45 de la secuela) — Wikipedia; «over 850 on YouTube» — farlandsorbust.com. Ep. final #853 «The 12,550,821 F3 Monument!» (30-dic-2025, «Far Lands National Park»). Sigue como **«Far Lands and Beyond»** (temp. 13 desde 31-dic-2025).
30. **Caridad:** Child's Play (más de **$400,000** solo para ella) → Direct Relief (2018-19, 2023-24), PAWS (2020), Equal Justice Initiative (desde 30-ago-2020), CDC Foundation, Equality Texas, UNRWA (2025)… — Wikipedia. **Total: «over $530,000»** — https://farlandsorbust.com/ (y FL, consultado 2-may-2026). Guinness: **$478,683.68** al **15-abr-2024**, récord «Most money raised by a charity walk in a videogame (individual)», 8,388,608 bloques = 8,388 km — https://www.guinnessworldrecords.com/world-records/768724-most-money-raised-by-a-charity-walk-in-a-videogame-individual . Prensa redondea distinto: 80.lv «more than $490,000», GamesRadar «over $500k». Usar «more than half a million dollars».
31. **Mojang lo celebró:** video oficial «He Walked in Minecraft for 14 YEARS» (canal Minecraft, **2-may-2026**, 4.88 M vistas): «We said it wasn't possible…. Turns out we were wrong!» — https://www.youtube.com/watch?v=T82Ex9ZImhQ · splash nuevo **«One does not simply walk to the Far Lands»** en el snapshot **25w46a (11-nov-2025)**, un mes después. — https://minecraft.wiki/w/Java_Edition_25w46a
32. **No fue el primero:** **KilloCrazyMan** terminó caminando sin atajo del Nether en **junio 2020** (video 19-jun-2020) y Notch le donó **$6,000** en dos donaciones; tuit de Notch (20-jun-2020): «Turns out I was wrong about nobody ever walking to farlands!» — FL. Más de **120** viajes registrados en 2026 (≈1/6 completos) — FL (farlands.cc).

## 6. Secretos poco conocidos (todos verificados)
33. **Lluvia negra y rayos invisibles** sobre la cima de las Far Lands; el lag no es «el terreno» sino miles de entidades de arena/grava cayendo. — FLJ
34. **El chunk de spawn se repite** a ±16,777,216 (Beta 1.6 TB3 → 1.7.3). — FLJ
35. **Nether Far Lands:** por la escala 1/8 basta llegar a **±1,568,853** en el Nether para salir en las Far Lands del Overworld; un portal en las Far Lands del Overworld lleva al Nether a ±4,000,000, y pasar un portal más allá de ±4,000,000 en el Nether **crashea**. Primer viaje completo al Nether Far Lands: **Xelanater, junio 2022**. — FLJ · FL
36. **Far Lands en el cielo y el suelo (eje Y)** sobrevivieron hasta 1.13 en Customized worlds. — FLJ
37. **Bedrock tenía un «skygrid»** de bloques sueltos flotando y caminar se volvía imposible desde ±4,194,304. — FLB
38. **Notch predijo los bugs de física** en 2011 («randomly fall into ground blocks»); la página de Bedrock confirma que allí jugadores y mobs caen a través de bloques. — notch.tumblr (archivo) · FLB
39. **Otras apariciones oficiales:** Minecraft: Story Mode ep. 4 («a happy accident», la casa de Ivor está en las Far Lands); Super Smash Bros. Ultimate: la ruta Classic de Steve se llama «Journey to the Far Lands». — FL
- UNVERIFIED (no usar): Far Lands en Minecraft Earth; relación con Minecraft 4k; sonidos raros propios de las Far Lands.

## 7. Clips de YouTube (EN) — gameplay para el video
Datos con yt-dlp el 19-dic-2026. Minutos = capítulos del autor (no los vi; revisar 3 cuadros por clip antes de `fx`, §R71).
| # | Video · canal | URL | Fecha · dur. | Qué sale / tramo |
|---|---|---|---|---|
| 1 | the Far Lands at X/Z 32,000,000 · tjb0607 | youtu.be/AKlDiHh95gY | 2011-03-31 · 2:12 | Beta original, ±32 M sin luz (0:15-1:10), terreno a 12,550,821 (1:10-2:12); música de fondo |
| 2 | Minecraft: Exploring the Far Lands Ep 2 – The Corner Far Lands · Allam A. | youtu.be/eAZnDQKMWGw | 2021-04-08 · 9:28 | CORNER/Stack: llegada 0:00, superficie 0:27, capas por dentro 2:23-5:24 |
| 3 | Exploring the Far Lands of Beta 1.7 · Dultrax | youtu.be/FTMzUhIW3oc | 2025-04-26 · 3:14 | límites de 32 bits en Beta 1.7.3 |
| 4 | Why are the 26.3 Far Lands Different? · Dultrax | youtu.be/T9Lag10pARI | 2026-09-18 · 9:52 | 26.3 Far Lands 0:23-1:41, colapso Overworld 2:49, Beta 1.7.3 4:54-7:02 |
| 5 | Walking through the Farlands in Minecraft Beta 1.7.3 · IsaakVedel | youtu.be/eL00q8DDHzM | 2025-11-11 · 3:40 | caminata en la Edge (servidor) |
| 6 | Exploring the Farlands in Minecraft b1.7.3 · underlined | youtu.be/TrdnDLribgw | 2019-01-07 · 10:08 | exploración larga Beta 1.7.3 |
| 7 | Exploring The Real Farlands (Beta 1.7.3) · Game Bullet | youtu.be/mgEJzht0af8 | 2026-09-04 · 15:38 | exploración larga; muy pocas vistas |
| 8 | Minecraft Beta 1.7.3 Farlands · Marcohabik | youtu.be/-kKi1gyErGM | 2022-03-15 · 1:42 | clip corto Edge |
| 9 | Far Lands in Minecraft 1.18.1 · Bensuperpc | youtu.be/UbLwfBH1PdQ | 2022-01-07 · 3:26 | Far Lands en versión moderna con MOD (marcar «modded») |
| 10 | SURPRISE FARLANDS UPDATE IS HERE. · Phoenix SC | youtu.be/ANR0xL-lAsE | 2026-09-01 · 8:23 | 26.3 con la bandera debug (tiene facecam/edición: revisar) |
| 11 | FLoB-a-Thon 2025 Day 69 «THE FAR LANDS» · KurtJMac | youtu.be/fOS10VEgpuk | 2025-10-05 · 4:58:07 | la llegada: segmento desde 3:38:50 (stream con overlay: recortar) |
| 12 | FLoB #001 The First Day · KurtJMac | youtu.be/Dp-IYneuHi8 | 2011-03-07 · 14:59 | el primer día (2011) |
Explicadores con capítulos útiles para ubicar escenas (no copiar su info, §R71): AntVenom «Every Minecraft Far Lands, Ever.» youtu.be/BX3To8fzawY (Corner Stack 6:53, Farther Lands 8:25, Sky/Void 9:15) · Lentern «The COMPLETE History…» youtu.be/ExqfNJivDYA (Infdev 1:42-9:50).

**Competencia (títulos y vistas, 19-dic-2026):**
- Wemmbu «I Explored the Minecraft Farlands» 7.55 M (36:31, ene-2026)
- Minecraft «He Walked in Minecraft for 14 YEARS» 4.88 M (8:07, may-2026)
- FitMC «Do 2b2t's Far Lands Exist?» 4.55 M · Kunai «What's Beyond the Far Lands?» 4.38 M (8:00, dic-2022)
- Milo and Chip «Minecraft Far Lands...» 3.87 M · nalu «Minecraft Has an Edge. I Found It.» 2.17 M
- AntVenom «breaking Minecraft's FINAL Distance Limit...» 2.10 M · «Every Minecraft Far Lands, Ever.» 1.75 M · «WHAT CAUSED the MINECRAFT FAR LANDS to HAPPEN?!» 1.52 M
- LoreCraft «The Story of Minecraft's FARLANDS...» 1.64 M · Phoenix SC «SURPRISE FARLANDS UPDATE IS HERE.» 1.41 M (1-sep-2026) · OMGcraft «How to Get to the Far Lands in Minecraft» 1.41 M
- Auritanyl «every minecraft distance limit, ever.» 0.98 M · Caprillix «How Far Does Minecraft's Farlands Go?» 0.51 M · Lentern 0.36 M
- Patrón: «I Explored / What's Beyond / Story of» + misterio; el ángulo «Mojang los trajo de vuelta en 2026» solo tiene Phoenix SC (1.4 M) y Dultrax (37 mil).

## Contradicciones encontradas
- 12,550,821 vs 12,550,824: ambos correctos (positivo vs negativo / con desfase); FL general solo da 12,550,824.
- Inicio de FLoB: 6-mar (Guinness, Wikipedia infobox) / 7-mar (subida del ep. 1, tabla de Wikipedia) / 28-mar (PCGamesN, ✗).
- Total caritativo: $478,683.68 (Guinness, abr-2024) → >$490k (80.lv) → >$500k (GamesRadar) → >$530k (sitio oficial, 2026).
- Fecha de la eliminación: 8-sep-2011 pre-release / 14-sep-2011 Beta 1.8 (MCW) vs «September 12, 2011» (farlandsorbust.com).
- 26.3: MCW «solo Nether y End» vs Automaton/Dultrax con terreno roto en el Overworld.
- Selector noise: 1,004,065,924 (texto) vs 42,949,673 (tabla) en la misma página FLJ.

## 8. Añadido en el hilo (19-dic)
40. **Wolfie** = el lobo de Kurt en FLoB, «Wolfie McWolfington», camina con él en Supervivencia; en un episodio Kurt le dispara sin querer y lo cura. — búsqueda web 19-dic (Wikipedia/wikiwand «Far Lands or Bust», far-lands-or-bust.fandom.com, GamesRadar «After 14-and-a-half years…»).
