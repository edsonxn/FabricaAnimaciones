# Arenas de Gaia: rotaciones y análisis jugada por jugada

Fuente: solo lo que se ve y se oye en las grabaciones de OBS; no hay combat log. Whisper (large-v3) no encontró voz: solo el audio del juego.
Tiempos = **segundo del archivo** (cuadros a 1 fps, ±1 s). «(no confirmado)» = no se lee en pantalla.
Archivos: **A** = `2026-11-29 12-19-42.mkv` · **B** = `2026-12-19 18-31-58.mkv` · **C** = `2026-12-19 18-54-44.mkv`.

**Gaia** sale en pantalla como **Gēma**: Sacerdote **Disciplina**, Alianza. Las barras de lanzamiento muestran Penitencia, Penitencia definitiva, Punición, Explosión mental, Sanación relámpago y Control mental. Su índice era 2146 en B y pasó de 2172 a 2176 en C. Los dos archivos de arena son **Solo Shuffle**: 6 rondas en el mismo mapa y con compañeros que rotan.

## Resumen

| Archivo | Partida | Mapa | Resultado |
|---|---|---|---|
| A (0-181 s) | **NO es arena**: mundo abierto (Zandalar/Kul Tiras, vuela y abre un cofre) | – | 0 partidas |
| B (0-648 s) | Solo Shuffle, 3 rondas grabadas | **Coliseo de Maldraxxus** (confirmado: tooltip «Maldraxxus» en B 235 y B 551) | R1 ganada · R2 perdida · R3 sin final (la grabación se corta en 647 con la ronda viva) |
| C (0-613 s) | Solo Shuffle completo, 6 rondas | **Ruinas de Lordaeron** (tooltip «Lordaeron» en C 283; suelo empedrado, rejas góticas, charcos verdes) | **3-3**, +4 de índice (2172 → 2176), +866 de honor, +206 de conquista |

**Corrección al dato del pedido:** en B a los 95 s los aliados de Gaia son **Hagarth** y **Peanutmage**. **Kåpucchi es RIVAL** (Feral), junto con Jwsinglemalt (Furia) y Vibrationz (Restauración).

---

# ARCHIVO B — Coliseo de Maldraxxus (Solo Shuffle)

**Jugadores**
- Hagarth-Stormrage: Humano, **Paladín Reprensión** (tooltips «Árbitro divino», «Albaluz»)
- Peanutmage-Tichondrius: Elfo de sangre, **Mago Escarcha** (Polimorfia, Anillo de Escarcha)
- Jwsinglemalt-Illidan: Tauren, **Guerrero Furia**; 0 rondas en el marcador
- Kåpucchi-Stormreaver: Elfa de la noche, **Druida Feral** (Ciclón)
- Vibrationz-Kel'Thuzad: Enana, **Chamán Restauración** (Maleficio, Lazo relampagueante, Tótem de enlace de espíritu)

## B · Ronda 1: B 14 → 222.5 · GANADA · 3:29
**Gaia + Hagarth (Reprensión) + Peanutmage (Escarcha) vs Jwsinglemalt (Furia) + Kåpucchi (Feral) + Vibrationz (Resto)**

Línea de tiempo:
- **14** se abren las puertas (cuenta atrás desde B 4).
- **26-28** Gaia aturdida.
- **30.9** la interrumpen: «Bloqueo: Sagrado» hasta 33.
- **55.6-60** aturdida y, **59-64**, **Ciclón** de Kåpucchi: **~9 s seguidos sin jugar**. El aturdimiento y el Ciclón son categorías de DR distintas, así que la cadena es legal.
- **58.5 Jwsinglemalt usa su trinket** (el contador marca 2m en 59). No estaba bajo de vida en ningún momento visible: trinket gastado para nada.
- **66** Peanutmage interrumpe a Kåpucchi.
- **72.3** otra patada a Gaia (Sagrado).
- **87** enraizada.
- **88.7-93** «Asustado»: miedo del guerrero (no confirmado qué hechizo).
- **95** Maleficio.
- **104-108** aturdida → **108-111** Ciclón → **113.8** patada.
- **119** «Bloqueo: Sombras»: le cortan el **Control mental** (el tooltip de Control mental sale en 116 y 131).
- **136.5-142.7** Maleficio de Vibrationz.
- **144.5** patada.
- **148.3-153.6** aturdida → **158-161** Lazo relampagueante de Vibrationz → **161.3** patada → **163.5-170** Ciclón. En total ~20 s casi sin control. La DR de aturdimiento se respeta por los tiempos que pasan entre uno y otro (no confirmado al 100 %).
- **185 Kåpucchi baja a ~431 mil** (≈35-40 %) y se salva. **Jwsinglemalt usa el trinket OTRA VEZ** (1:59 en 186).
- **185** patada.
- **189.5-196** Asustado.
- **206-214** Maleficio de Vibrationz sobre Gaia. Mientras ella es una rana, **Jwsinglemalt baja de ~1 M a 247 mil** (207-221).
- **222.5 muere Jwsinglemalt**, golpe de gracia de Peanutmage. No tenía trinket.

Por qué murió Jw: lo enfocaron Hagarth y Peanutmage mientras su chamán gastaba el GCD en hechizar a Gaia en vez de curarlo. Además ya había quemado el trinket dos veces.

✔ **ACIERTOS de Gaia**
- Aguantó 3:29 contra un equipo que le metió **~45 s de control** (aturdimientos, 3 Ciclones, 2 miedos, 3 Maleficios, 6 patadas) sin que muriera nadie de su equipo.
- Intentó el Control mental (119) como jugada ofensiva.

✖ **ERRORES de Gaia**
- Comió 3 Maleficios (95, 136, 206) en línea de visión del chamán. Con el pilar central de Maldraxxus a mano, rompiendo la visión se le cae al chamán la mitad del control.
- No se ve que use su trinket en ninguna cadena de ~9 s (no confirmado: su trinket no sale en pantalla).
- Le cortaron el Control mental (119): lo lanzó sin cubrirse de la patada.

✖ **ERRORES de los rivales**
- **Jwsinglemalt quemó el trinket en 58.5 sin estar en peligro y otra vez en 185.** Murió en 222 sin él.
- Kåpucchi gastó tres Ciclones en la sanadora en vez de en el mago o el paladín que hacían el daño.
- Vibrationz hechizó a Gaia (206) justo cuando su guerrero caía: era el momento de curar.

✔ **Compañeros:** Peanutmage interrumpe (66) y da el golpe de gracia; Hagarth y Peanutmage cambian bien a Jw cuando lo ven sin trinket.

## B · Ronda 2: B 259 → 441.5 · PERDIDA · 3:03
**Gaia + Jwsinglemalt (Furia) + Kåpucchi (Feral) vs Hagarth (Reprensión) + Peanutmage (Escarcha) + Vibrationz (Resto)**

- **259** puertas.
- **269.6-274.3** Gaia aturdida.
- **275** Kåpucchi interrumpe el Maleficio de Vibrationz ✔.
- **~280** trinket de Hagarth. **282-286** Gaia desorientada (no confirmado de qué hechizo).
- **286** Anillo de Escarcha de Peanutmage. **286.3** patada a Gaia. **287** Jwsinglemalt interrumpe a Peanutmage.
- **289.8-295** Polimorfada. **~293** trinket de Peanutmage.
- **297-300** y **304-306** aturdida (tótem del chamán, no confirmado).
- **327** Kåpucchi interrumpe a Peanutmage.
- **334-338** aturdida.
- **336, 367, 384** Jwsinglemalt interrumpe a Peanutmage (4 cortes en total ✔).
- **352.5** patada (Sombras). **355.5-360.7** Polimorfia.
- **379-383** Peanutmage baja a ~264 mil y se salva. Gaia castea Punición/Penitencia en ese momento.
- **401-406** aturdida. **409** desorientada.
- **411-418** Polimorfia (con un Maleficio en 415). **424** enraizada. **425** patada.
- **428.3-433.6** Lazo relampagueante.
- **439** Gaia está pegada al pilar central y le sale el error «No puedes hacer eso en movimiento». **Jwsinglemalt al 25 %.**
- **441 Gaia empieza Sanación relámpago con Jw al 14 %** (le faltaban 0.6 s) → **441.5 muere Jwsinglemalt** (golpe de gracia de Peanutmage). Gaia tenía el 36 % de maná.

Por qué murió Jw: estuvo **~5 s sin sanadora**, entre el Lazo (428-433) y el reposicionamiento detrás del pilar. Cuando ella pudo lanzar, ya estaba al 14 % y la cura con tiempo de lanzamiento no llegó.

✔ **ACIERTOS de Gaia:** sostuvo 3 minutos contra un Reprensión y un mago con 4 Polimorfias y 2 Maleficios encima.

✖ **ERRORES de Gaia**
- **Comió 4 Polimorfias (289, 355, 411…) y 2 Maleficios.** Se quedaba en línea de visión del mago.
- **441: cura con tiempo de lanzamiento con el aliado al 14 %.** Pedía algo instantáneo (escudo, defensivo externo) o lanzar antes, en 439, cuando estaba al 25 % (no confirmado qué tenía disponible).
- Se movió del pilar justo cuando el guerrero se caía (439).

✖ **ERRORES de los rivales:** Hagarth y Peanutmage gastaron los trinkets muy pronto (280 y 293). Les salió bien porque ganaron, pero Peanutmage se quedó al ~264 mil sin trinket en 379-383 y casi cae.

✔/✖ **Compañeros**
- ✔ Jwsinglemalt corta 4 veces al mago y Kåpucchi corta el Maleficio (275).
- ✖ Jwsinglemalt vuelve a morir sin defensivo visible: es su segunda ronda muerto. Tampoco hubo cambio de objetivo cuando Peanutmage se quedó sin trinket.

## B · Ronda 3: B 477 → 647+ · SIN RESULTADO (la grabación se corta)
**Gaia + Hagarth (Reprensión) + Jwsinglemalt (Furia) vs Kåpucchi (Feral) + Vibrationz (Resto) + Peanutmage (Escarcha)**

- **477** puertas.
- **494.5** patada. **499.9-503.7** aturdida → **503-507.2** Ciclón. **509** patada.
- **519-524.5 GAIA CANALIZA PENITENCIA DEFINITIVA** (sube volando con alas de luz). **Peanutmage cae a 159 mil (13 %)** y Kåpucchi a ~369 mil. Peanutmage vuelve a ~760 mil en 1 s (no confirmado si fue Alterar tiempo o el Tótem de enlace de espíritu).
- **531-537** Maleficio/Polimorfia. **539** enraizada.
- **564-566** Peanutmage otra vez bajo (~251 mil). **568** patada.
- **573-574** Gaia lanza Control mental. **~579** trinket de Peanutmage. **~584** trinket de Vibrationz (no confirmado).
- **601** patada. **604** y **609-612** Peanutmage bajo (~244-323 mil).
- **614 Kåpucchi a 205 mil (19.6 %)** → trinket en **~615**.
- **621-626** enraizada.
- **644-647** Gaia canaliza Control mental… y **ahí se acaba el archivo**.

✔ **ACIERTOS de Gaia**
- **La Penitencia definitiva de 519 es la mejor jugada ofensiva del archivo:** deja al mago al 13 % y obliga a los rivales a gastar el botón de salvarse.
- Sigue sanando y presionando: los dos rivales quedan sin trinket (579 y 615).

✖ **ERRORES de Gaia:** comió otro Ciclón (503) y otra cadena de Polimorfia/Maleficio; de nuevo, falta de línea de visión.

✖ **Rivales:** Peanutmage pasa medio round bajo el 25 %; se salva por cura, no por posición.

---

# ARCHIVO C — Ruinas de Lordaeron (Solo Shuffle, 3-3)

**Jugadores**
- Chonn-Drakkari: Pandaren, **Monje Viajero del viento**, Horda; **0 rondas ganadas**
- Ïtachï-Illidan: Elfa de la noche, **Monje Tejedor de niebla** (Canción de Chi-Ji, Niebla reconfortante, Relámpago crepitante de jade); 3 rondas
- Pheenrix: Orco, **Brujo Destrucción** (Miedo, Descarga de Caos, Fuego de alma, Incinerar); 4 rondas, 2 golpes de gracia
- Fatemonk-Frostmourne: Humano, **Monje Viajero del viento**; 4 rondas, 4 golpes de gracia
- Blowëd-Area52: Orco, **Guerrera Furia**; 4 rondas

El chat de las salas de salida trae joyas: «focsu go» (C 456-459, durante la cuenta atrás), «focus chon xd», «just know i'm focusing you bucko» y «Gotta karma that brotha» (C 512-518).

## C · Ronda 1: C 2.5 → 55 · PERDIDA · 0:52
**Gaia + Chonn (Viajero) + Fatemonk (Viajero) vs Blowëd (Furia) + Ïtachï (Tejedor) + Pheenrix (Destrucción)**

- **15.6-20** Gaia aturdida.
- **22.5-30** Asustada: Miedo de Pheenrix (7.5 s).
- **30-33** Incapacitada (no confirmado qué hechizo). **35** enraizada.
- **49** Chonn al 51 %; Gaia castea **Penitencia** (ofensiva).
- **51** Chonn al 70 %. **53** Chonn al 44 %.
- **55 Chonn muere.** La barra de Gaia marca «Interrumpido».

Por qué murió Chonn: lo bajaron del 70 % a 0 en ~4 s (Blowëd + Pheenrix) mientras Gaia gastaba el lanzamiento en daño. No se ve ningún defensivo externo ni escudo sobre Chonn.

✖ **ERRORES de Gaia:** **en 49-53, Penitencia ofensiva con su aliado cayendo del 70 al 44 %.** Tocaba escudo o defensivo externo sobre Chonn (no confirmado cuál tenía disponible).

✖ **Rivales:** ninguno visible: ronda limpia de los tres.

✖ **Compañeros:** Chonn no usa ningún defensivo visible y muere a los 52 s.

## C · Ronda 2: C 90 → 170.5 · GANADA · 1:20
**Gaia + Pheenrix (Destrucción) + Blowëd (Furia) vs Ïtachï (Tejedor) + Chonn (Viajero) + Fatemonk (Viajero)**

- **90** puertas.
- **98.8-101.8** Incapacitada.
- **101** Ïtachï lanza **Canción de Chi-Ji** → **102.6-108.2** Gaia «Dormido».
- **110.5-114.4** aturdida.
- **129-133.5 PENITENCIA DEFINITIVA de Gaia**: Chonn baja a **~190 mil** (≈16-20 %) en 133 y se salva. En 138 ya está en 714 mil.
- **~144** trinket de Chonn.
- **143.6-146.4** incapacitada. **147-153** Dormida (otra Canción de Chi-Ji).
- **161.5-165** aturdida.
- **170.5 muere Chonn** (calavera en 171) con el trinket en enfriamiento. Golpe de gracia probablemente de Pheenrix (no confirmado).

✔ **ACIERTOS de Gaia:** la Penitencia definitiva de 129 obliga a Chonn a gastar el trinket en 144, y ese trinket le falta en 170.

✖ **ERRORES de Gaia:** durmió dos veces con la Canción de Chi-Ji (102 y 147, ~12 s en total). La segunda pudo esquivarla separándose del monje (no confirmado si tenía trinket).

✖ **Rivales:** Chonn gasta el trinket en 144 y muere 26 s después sin él. Ïtachï gasta dos Canciones de Chi-Ji en la sanadora en vez de en el brujo que hacía el daño.

## C · Ronda 3: C 206 → 308.5 · GANADA · 1:42
**Gaia + Fatemonk (Viajero) + Blowëd (Furia) vs Ïtachï (Tejedor) + Pheenrix (Destrucción) + Chonn (Viajero)**

- **206** puertas. **220** patada.
- **224** Fatemonk interrumpe a Pheenrix.
- **227** Miedo de Pheenrix → **228-233** Gaia asustada/dormida.
- **241-242** incapacitada.
- **254 Blowëd interrumpe el Miedo de Pheenrix** ✔.
- **260-265.8** Gaia canaliza **Penitencia definitiva**. **~268** trinket de Pheenrix.
- **270-271** «Horrorizado» (Espiral mortal, no confirmado). **272-275** aturdida.
- **283** tooltip «Lordaeron».
- **290-291** incapacitada + patada (Canción de Chi-Ji 292). **292-296** Dormida.
- **299** Fatemonk vuelve a interrumpir a Pheenrix.
- **306** Pheenrix a **79 780 (7 %)**.
- **308.5 muere Pheenrix** (golpe de gracia de Fatemonk) sin trinket.

✔ **ACIERTOS de Gaia:** sanó a dos monjes y a una guerrera bajo ~17 s de control; Penitencia definitiva a tiempo (260).

✖ **ERRORES de Gaia:** sin errores claros visibles.

✖ **Rivales:** Pheenrix gastó el trinket en 268 y murió 40 s después sin él. El Miedo de 254 lo lanzó a la vista de una guerrera con interrupción.

✔ **Compañeros:** Fatemonk corta 2 Miedos y remata; Blowëd corta el Miedo de 254.

## C · Ronda 4: C ~350 → 424 · PERDIDA · ~1:14
**Gaia + Pheenrix (Destrucción) + Chonn (Viajero) vs Blowëd (Furia) + Ïtachï (Tejedor) + Fatemonk (Viajero)**

- **~350** puertas. **352-355** y **355.7-357.3** Gaia aturdida dos veces seguidas.
- **370-372** incapacitada.
- **376-381** **Penitencia definitiva**: no se ve que deje a nadie bajo (Blowëd sigue en ~1,25 M).
- **406-407** y **411-412** Gaia castea **Control mental**. Si entró, no está confirmado.
- **420-421** incapacitada.
- **421** Canción de Chi-Ji → **422-428** Gaia DORMIDA.
- **423** Pheenrix al **13 %** → **424 muere Pheenrix** con Gaia dormida.

Por qué murió Pheenrix: lo bajaron justo cuando la sanadora quedó fuera 5.3 s por la Canción de Chi-Ji. Fue un CC sincronizado con el burst, de manual.

✖ **ERRORES de Gaia**
- Tercera Canción de Chi-Ji de la partida (es un cono frontal: se esquiva sin ponerse delante del monje).
- Gastó la Penitencia definitiva (376) en daño que no bajó a nadie.

✖ **Rivales:** ninguno visible.

✖ **Compañeros:** Pheenrix muere sin defensivo visible.

## C · Ronda 5: C ~460 → 497 · GANADA · ~0:37 (la ronda más rápida)
**Gaia + Fatemonk (Viajero) + Pheenrix (Destrucción) vs Blowëd (Furia) + Ïtachï (Tejedor) + Chonn (Viajero)**

- **456-459** cuenta atrás 4-3-2-1 con el chat diciendo «focsu go».
- **~460** puertas.
- **470.5-474** aturdida. **472** Canción de Chi-Ji → **474-479.5** Dormida.
- **494-497.5 PENITENCIA DEFINITIVA** de Gaia. Chonn a **347 mil** (496) → **muere en 497** (calavera en su marco).

✔ **ACIERTOS de Gaia:** **la Penitencia definitiva remata a Chonn**. Es la jugada más limpia de los dos archivos: sale del sueño, sube volando y la ronda acaba.

✖ **Rivales:** Chonn muere en 37 s; el chat lo había avisado («focus chon»).

## C · Ronda 6: C ~532 → 604 · PERDIDA · ~1:12
**Gaia + Chonn (Viajero) + Blowëd (Furia) vs Ïtachï (Tejedor) + Pheenrix (Destrucción) + Fatemonk (Viajero)**

- **512-518** sala de salida con el chat «Gotta karma that brotha». **528-531** cuenta atrás.
- **541-543** incapacitada. **544-546** aturdida.
- **545** Canción de Chi-Ji → **546-552** Dormida (5.9 s). **552** incapacitada.
- **556-557** Penitencia. **561-562** Sanación relámpago.
- **566-571** Penitencia definitiva (sin baja visible).
- **580** Control mental. **583** incapacitada.
- **589-592** Sanación relámpago.
- **597** Pheenrix lanza Miedo → **599-604.4** Gaia ASUSTADA (5.4 s).
- **~603-604 muere Chonn** (marco «Muerto»).
- **605** marcador final.

Por qué murió Chonn: el Miedo de Pheenrix sacó a la sanadora y el burst llegó en esa ventana. El mismo patrón que en la R4.

✖ **ERRORES de Gaia:** comió el Miedo (597) a la vista del brujo. Es la cuarta vez que la sacan con CC justo antes de una muerte (R1, R4 y R6 son iguales).

✖ **Compañeros:** Chonn termina con **0 rondas de 6**. Fue el objetivo de la sala entera.

---

## Patrones (para el comentario del video)

1. **Gaia es imán de control:** en B R1, ~45 s de control en 3:29. Todos los equipos rivales abren sobre ella.
2. **Su mejor arma es la Penitencia definitiva.** Mata en C R5 (494-497), deja a un rival al 13 % en B R3 (519-524) y obliga a gastar el trinket en C R2 (129-133).
3. **Su error repetido es la línea de visión:** 4 Polimorfias + 5 Maleficios en B y 4 Canciones de Chi-Ji en C. Las muertes de sus aliados (B R2, C R1, C R4, C R6) llegan siempre mientras ella está en CC o lanzando daño.
4. **Los rivales tiran el trinket.** Jwsinglemalt lo gasta en el segundo 58 sin estar bajo (B R1), y Chonn (C R2) y Pheenrix (C R3) mueren con el suyo en enfriamiento.
5. No se ve en pantalla que Gaia use su propio trinket (no confirmado: no hay marco con su contador).
