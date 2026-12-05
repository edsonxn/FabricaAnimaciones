# Dossier: «5 atrocidades de Elden Ring que PISASTE sin saberlo»

Canal Runa Caída. Investigación del 4-dic-2026 hecha por un subagente, antes del guion. Ángulo: **«el mapa es la escena del crimen»**. Cada puesto es un lugar por el que el jugador pasa, con la prueba que no vio y el semidiós detrás.

Todo sale de fuentes leídas hoy por API o con `yt-dlp`. De YouTube solo se sacaron subtítulos automáticos, capítulos y metadatos: **ningún video bajado**. Nada de memoria. El wikitext está guardado en `_investigacion/raw/` (`en_*.txt`, `es_*.txt`, `map_*.json`).

## 0. Fuentes y cómo leerlas

| Clave | Fuente | Para qué sirve |
|---|---|---|
| **[EN-wiki]** | `https://eldenring.fandom.com/wiki/<Page>`, API `action=parse&prop=wikitext`. Unas 90 páginas en `raw/en_*.txt`. Las clave: Village of the Albinaurics · Old Albus · Latenna the Albinauric · Nepheli Loux, Warrior · Sir Gideon Ofnir, the All-Knowing (+ /dialogue) · Omenkiller · Albinaurics · Albinauric Pot · Ivory Sickle · Haligtree Secret Medallion (Left/Right) · Nokron, Eternal City · Eternal Cities · Nox · Nox Monk Hood · Nox Mirrorhelm · Iji's Mirrorhelm · Fingerslayer Blade · Remembrance of the Naturalborn · Meteorite of Astel · Eternal Darkness · Mimic Tear Ashes · Nameless Eternal City · Castle Sol · Church of the Eclipse · Commander Niall · Veteran's Prosthesis · Eclipse Shotel · Stranded Souls · Dominula, Windmill Village · Festive Garb · Festive Grease · Godskin Apostle (+ Hood/Robe) · Bolt of Gransax · Ancient Dragon Gransax · Malformed Dragon Armor · Dragon Greatclaw · Golden Lightning Fortification · Chapel of Anticipation · Tarnished's Wizened Finger · Finger Maidens | Texto inglés exacto del juego, notas del japonés y ubicaciones |
| **[ES-wiki]** | `https://eldenring.fandom.com/es/wiki/<Página>`, por API. Hay 26 páginas en `raw/es_*.txt`: Albus · Latenna la albináurica · Gideon Ofnir · Asesino de augurios · Recuerdo del Innato · Hoja dactilocida · Cenizas de lágrima mimética · Luna de Nokstella · Nokron, Ciudad Eterna · Río Siofra · Castillo de Sól · Comandante Niall · Shotel del eclipse · Rayo de Gransax · Leyndell, capital del Reino · Meseta Altus · Picos de los gigantes · Campo sacroníveo · Liurnia, tierra encharcada · Necrolimbo · Astel, Innato del Vacío… | Nombres es-ES, alias «versión latinoamericana» y descripciones `|ES=` copiadas del juego |
| **[MAP]** | `Map:Lands Between` de la wiki (`raw/map_Lands_Between.json`). Imagen `ER Lands Between Map.jpg`, la misma que `../er_marika_atrocidades/mapas/mundo.jpg` (9644×9118). `mapBounds [[0,0],[9644,9118]]` con origen abajo a la izquierda, así que **u = x/9644 y v = 1 − y/9118** | Las coordenadas ✅. Solo trae marcadores de Necrolimbo y de la Península |
| **[OJO]** | Medido a ojo sobre recortes de `mundo.jpg`, buscando la forma de cada lugar (molinos, murallas, cráter o árbol menor) | Las coordenadas ⚠: hay que confirmarlas con un cuadro del mapa del juego antes del render |
| **[AC]** | Subtítulos automáticos de YouTube (`yt-dlp --write-auto-subs`, pista `en-orig`) de compilaciones de diálogos con el audio del juego | Fechar líneas. Margen **±1 s**: pasar Whisper al cortar |
| **[CAP]** | Capítulos (`%(chapters)j`) del longplay sin comentarios **SourceSpy91 `HJ6EIysyst8`** (juego base, 292 441 s) | Ubicar los tramos de cada lugar |

**Clips limpios:**
- **SourceSpy91** `HJ6EIysyst8`: longplay sin comentarios.
- **Stratek** `gcxjsITgfBA`: compilación Albus + Latenna, audio del juego.
- **Terry Goodwin** `kEbyJcUMPGk`: Nepheli habla de Gideon y de la masacre, 101 s.
- **Jason's Video Games Source** `GE7410sQbio`: espíritu de la Iglesia del Eclipse, 65 s.
- Otros que salieron en la búsqueda, sin revisar: Voice Acting in Games `kM04BPZYLKg` (Nepheli) y `06FoeHmu_RQ` (Latenna) · ryurain `pVgRTTCjgO4` (Albus sin música) y `dHwRW-l-SeY` (Latenna).

**Prohibidos:** Fextralife, pgp, Shirrako, Lance McDonald, IGN, VaatiVidya, Zullie, PowerPyx y Gamerpillar.

**Hay que escuchar cada clip antes de usarlo**: solo se comprobaron los subtítulos automáticos, no el audio ni el cuadro.

### Nombres oficiales en español: inglés → es-ES (→ LatAm)

| Inglés | es-ES [ES-wiki] | LatAm / nota |
|---|---|---|
| Limgrave | **Necrolimbo** | **«Limgrave»** en LatAm [ES-wiki Necrolimbo] |
| Chapel of Anticipation | Capilla de la espera ⚠ (nombre del canal; no se bajó la página es) | — |
| Liurnia of the Lakes | **Liurnia, tierra encharcada** (título de la [ES-wiki]) | La voz puede decir «Liurnia» a secas |
| Village of the Albinaurics | **Aldea de los albináuricos** | — |
| Old Albus | **Viejo Albus** / Albus | — |
| Latenna the Albinauric | **Latenna la albináurica** | — |
| Slumbering Wolf's Shack | **Cabaña del lobo aletargado** | — |
| Sir Gideon Ofnir, the All-Knowing | **Sir Gideon Ofnir el Omnisciente** | Fonética del canal: «Guídeon» (`er_radahn_atrocidades/guion.py` l. 37) |
| Omenkiller | **Asesino de augurios** | — |
| Haligtree Secret Medallion (Right/Left) | **Medallón secreto del Árbol Hierático (derecho/izquierdo)** | — |
| Miquella's Haligtree | **Árbol Hierático de Miquella** | — |
| Moonlight Altar | **Altar del claro de luna** | Gideon: «below the Altar clifflands» |
| Siofra River | **Río Siofra** | — |
| Nokron, Eternal City | **Nokron, Ciudad Eterna** | Fonética: «Nókron» (guion de Radahn) |
| Fingerslayer Blade | **Hoja dactilocida** [ES-wiki] | **El canal ya la llamó «Hoja matadedos»** (`er_ranni_atrocidades`). Mantener «matadedos» para no confundir, o decir las dos UNA vez |
| Remembrance of the Naturalborn | **Recuerdo del Innato** | — |
| Astel, Naturalborn of the Void | **Astel, Innato del Vacío** | **«Astel, Nacido del Vacío»** en LatAm |
| Mimic Tear Ashes | **Cenizas de lágrima mimética** | — |
| Mountaintops of the Giants | **Picos de los gigantes** | — |
| Castle Sol | **Castillo de Sól** (con tilde en la [ES-wiki]) | — |
| Commander Niall | **Comandante Niall** | — |
| Veteran's Prosthesis | **Prótesis de veterano** | — |
| Eclipse Shotel | **Shotel del eclipse** | — |
| Consecrated Snowfield | **Campo sacroníveo** | — |
| Altus Plateau | **Meseta Altus** | — |
| Dominula, Windmill Village | **Dominula, la aldea del molinar** ⚠ (nombre recogido en la sesión anterior; confirmar en Eliteguías) | — |
| Leyndell, Royal Capital | **Leyndell, capital del Reino** | — |
| Bolt of Gransax | **Rayo de Gransax** | — |

## 1. Lo que el canal YA contó: no repetir

Se hizo grep en los 15 `videos/er_*_atrocidades/guion.py`.

- **Albináuricos** (Mohg, l. 126-127): ya se dijo «gente creada por manos humanas, a la que la gracia nunca tocó» (la descripción del **Albinauric Bloodclot**) y que el Árbol Hierático es «donde viven tantos repudiados». **NO volver a usar esa cita del Bloodclot.**
- **Nokron** (Radahn, l. 138): la estrella cae en Necrolimbo, abre el cráter e Iji te manda bajar a Nokron. **No contar otra vez cómo se abre Nokron**: entrar ya bajando.
- **Hoja matadedos** (Ranni, l. 12 y 107): cuando la entregas, Seluvis aparece muerto. **No está contado** de dónde sale ni que es «la prueba de la alta traición».
- **Nepheli** (Sinluz l. 65, Ranni): sale por la poción y Velo Tormentoso. **La masacre de la aldea no está contada.**
- **Gideon** sale en 10 guiones, pero nunca en relación con la aldea, Latenna o Ensha.
- **Doncellas** (Sinluz l. 74, 107-109, 198-212; Melina; Mohg): Therolina, el Favor de Varré, «no sirves a ninguna» y el trato con Melina. **El cadáver de la doncella en la Capilla de la espera NO está contado.**
- **Sin menciones:** Gransax, Dominula, Castillo de Sól, Niall, Astel (solo como estrella en Radahn), lágrima mimética, Nox, Siofra.
- **Iji** sale en 4 guiones, pero nadie ha citado su yelmo («Iji tenía miedo, aterrado de su propia traición»). Grep `aterr` = 0.
- **Reservados para otro video** (fórmula §8): Bayle, Rennala, Godwyn y Midra. La Tierra Sombría queda fuera.

## 2. Los 5 puestos (de 5 a 1)

### N.º 5. Leyndell: el dragón clavado en la muralla (Meseta Altus, capital) — EL MÁS DÉBIL

- **Lo que todos vieron:** el cadáver gigante de Gransax, atravesado sobre las murallas de la capital, de camino a Leyndell.
- **La prueba que no viste:**
  - Rayo de Gransax [ES-wiki], texto del juego: «Gransax era un dragón antiguo que, en una ocasión, hizo llover la calamidad sobre la capital del Reino. **Es el único momento registrado en la historia en el que los muros de Leyndell han caído.** Esto marcó el inicio de la guerra contra los dragones antiguos.»
  - Malformed Dragon Armor [EN-wiki]: los centinelas «had an epiphany» y quisieron «become dragons themselves». Son los centinelas agrestes draconianos que te cierran el paso en las Afueras de la capital.
  - Dragon Greatclaw [EN-wiki]: «whittled from the claw of a great, ancient dragon, wielded by grotesque Tree Sentinels».
- **La atrocidad:** la capital «inexpugnable» cayó una vez. Sus guardianes acabaron tallando armas con las garras de los dragones muertos y deformándose para parecerse a ellos.
- **Ancla:** débil. Márika y la Orden Dorada (es su capital). Godfrey va solo como PREGUNTA (¿qué Señor del Círculo peleó esa guerra?). **La paz con Fortissax es de Godwyn: reservado**, y además ya salió en el video de Ranni.
- **¿Lo sabía el jugador normal?** Que el dragón está ahí, sí. Que los muros solo cayeron esa vez y que los centinelas se volvieron dragones, no.
- **NO decir:** quién mató a Gransax ni quién lo clavó (no hay texto leído que lo diga). Nada de Godwyn.
- **Alternativa recomendada:** cambiar este puesto por otra región aún sin investigar (Caelid sin Radahn, o la Península del Llanto). Leyndell está dentro de la Meseta Altus [ES-wiki] y **repite región con Dominula**.

### N.º 4. Dominula, el festival que deja sangre (Meseta Altus, oeste)

- **Lo que todos vieron:** el pueblo de los molinos, flores y bailarinas, el jefe Apóstol Sacrodermo y las mujeres de capa azul que te rodean bailando.
- **La prueba que no viste:**
  - Festive Garb [EN-wiki]: «Ceremonial garb worn by dancers at the festivities in Dominula, the village of windmills. **Faintly bloodstained.**»
  - Festive Grease [EN-wiki]: «made from a mixture of bone shards…» y «The delightful festival is an old tradition; **one old enough for the Erdtree to tacitly tolerate its endurance.**»
  - Alma varada del sur del pueblo [EN-wiki Stranded Souls]: «Eek... I hear a festive melody... **No, no, don't skin me...** My hide is filthy, I swear...»
  - Godskin Apostle Robe [EN-wiki]: «Robe made by sewing together **patches of smooth skin**.»
- **La atrocidad:** un festival con olor a sangre que el Árbol Áureo «toleró en silencio» por ser tan viejo, y un alma que, al oír la música de la fiesta, suplica que no la desuellen.
- **Ancla:** Márika y la Orden Dorada (el Árbol lo toleraba). Es débil.
- **¿Lo sabía el jugador normal?** Casi nadie lee la descripción de la grasa festiva ni encuentra el alma del sur.
- **EN CONTRA:**
  - Maliketh p. 147 ya dijo «Sacrodermo quiere decir piel de dios. Los apóstoles desollaban dioses»: **no repetir eso.**
  - El canal Stelazios ya hizo un video de DOMINULA (×1,0).
  - Que en el festival se desollara a gente **es una inferencia**: va como PREGUNTA («¿qué se celebraba con esa música?»).
- **Texto es-ES:** de la Festive Garb/Grease y del alma, PENDIENTE de Eliteguías (la [ES-wiki] no trae esas páginas).

### N.º 3. Nokron: el pueblo que castigaron sin cielo (subterráneo, bajo Necrolimbo)

- **Lo que todos vieron:** bajas al Río Siofra o a Nokron y arriba hay un cielo estrellado, aunque estás bajo tierra. Ciudades en ruinas, monjes Nox con yelmo de espejo y la lágrima mimética.
- **La prueba que no viste:**
  - Nox Monk Hood [EN-wiki]: «Long ago, the Nox invoked the ire of the Greater Will, and were **banished deep underground**. Now they live under a **false night sky**, in eternal anticipation of their liege.» En japonés dice además que los «destruyeron» (滅ぼされた) [EN-wiki Nox, nota].
  - Hoja dactilocida [ES-wiki], texto del juego: «Esta hoja supuestamente nacida de un cadáver es el tesoro oculto de la Ciudad Eterna de Nokron. **Este amuleto manchado de sangre es la prueba de la alta traición cometida por las ciudades eternas y simboliza su caída.**» En inglés: «proof of the high treason… symbolizes its downfall».
  - Iji's Mirrorhelm [EN-wiki]: «Worn by those committed to high treason, it wards off the intervention of the Greater Will… **Iji was afraid. Terrified of his own treachery.**»
  - Cenizas de lágrima mimética [ES-wiki]: «Las lágrimas miméticas son el resultado del intento de la Ciudad Eterna de **forjar a un señor**.»
  - Eternal Darkness [EN-wiki]: «the despair that brought about its ruin made manifest».
- **La atrocidad:** por intentar fabricar su propio Señor y forjar un arma contra los dioses, a una ciudad entera la enterraron viva bajo un cielo de mentira. La hoja que Ranni usa es la prueba del crimen por el que los castigaron.
- **Ancla:** **Ranni.** La Hoja matadedos es la que tú le llevas; ya se contó que la entregas, pero no de dónde sale. Iji es su consejero.
- **¿Lo sabía el jugador normal?** Ve el cielo falso, pero no sabe que es un castigo ni que la hoja es una prueba de traición.
- **NO decir:**
  - **Que Astel destruyó Nokron.** Según la [EN-wiki Eternal Cities], Astel arrasó la **ciudad eterna SIN NOMBRE** («the nameless Eternal City was completely leveled… the others were left mostly intact»). El Recuerdo del Innato dice «destruyó una Ciudad Eterna y conquistó sus cielos», sin decir cuál. Si sale Astel, que sea «otra ciudad eterna», como PREGUNTA.
  - Que la lágrima mimética «es» un Señor: fue un **intento**.
- **Texto es-ES:** de Nox Monk Hood y del yelmo de Iji, PENDIENTE de Eliteguías.

### N.º 2. Castillo de Sól: rezaban por un eclipse que nunca llegó (Picos de los gigantes)

- **Lo que todos vieron:** el castillo nevado camino del Campo sacroníveo, el jefe Comandante Niall con su pierna-cuchilla y la Shotel del eclipse en el altar.
- **La prueba que no viste:**
  - Alma de la Iglesia del Eclipse [EN-wiki Stranded Souls]: «Ohh great sun! Frigid sun of Sol! **Surrender yourself to the eclipse! Grant life to the soulless bones!**»
  - Alma de la azotea [EN-wiki]: «**Lord Miquella, forgive me.** The sun has not been swallowed. Our prayers were lacking. **Your comrade remains soulless...** I will never set my eyes upon it now... Your divine Haligtree...»
  - Prótesis de veterano [ES-wiki Niall], texto del juego: «El Comandante Niall, veterano del Castillo de Sól, **ofreció su prótesis a cambio de las vidas de los caballeros derrotados y apresados**, a quienes reunió en un ejército apátrida.» La nota de la [EN-wiki] dice que **en japonés ofreció su PIERNA** («offered his right leg»).
  - Shotel del eclipse [ES-wiki]: «En Sól, el eclipse infunde un gran temor, pero no es posible apartar la mirada ante tal fenómeno.»
  - Royal Remains Armor [EN-wiki Castle Sol]: «the bones belong to an ancient lord―**the soulless king**… who was known as **Ensha**». Ensha es el de la Mesa Redonda que te embosca cuando tienes media medalla (hilo con el N.º 1).
- **La atrocidad:**
  - Un castillo entero rezó a un sol helado para que se lo tragara un eclipse y diera vida a unos huesos sin alma, por encargo de Miquella. El rito falló, y el último que queda en la azotea le pide perdón a Miquella.
  - El comandante que te espera se cortó la pierna para comprar la vida de sus hombres. No pueden morir y siguen peleando como ejército sin patria.
- **Ancla:** **Miquella**: «Lord Miquella, forgive me».
- **¿Lo sabía el jugador normal?** Casi nadie habla con las dos almas ni lee la prótesis. Lo de la pierna en japonés, nadie.
- **NO decir:**
  - Que el «camarada sin alma» es Godwyn (reservado). Va como PREGUNTA: «¿a quién querían darle un alma?».
  - Que Ensha es el «rey sin alma»: la armadura lo dice como rumor («It is said…»).
- **Texto es-ES:** de las dos almas, PENDIENTE de Eliteguías o de un cuadro con los subtítulos es-ES.

### N.º 1. Aldea de los albináuricos: la masacre que te mandaron a terminar (Liurnia, suroeste)

- **Lo que todos vieron:**
  - Un pueblo destrozado bajo un acantilado, con «vasijas» que hablan y bichos pálidos atacándote.
  - Nepheli en la cuesta.
  - Un Asesino de augurios con su perfumista.
- **La prueba que no viste:**
  - **Nepheli** [EN-wiki]: «I...can no longer trust in father... **To think he'd order his men to enact such tragedy...** Where is the justice he purports, in that?» Antes, en la aldea: «I witnessed a sight much the same, in my infancy… **A waking nightmare, made by men.**» Después: «**My father cast me out.** For indulging my emotions. Forgetting the mission. **Punishment for offing his pawns.**» El padre es Gideon y los peones son los asesinos.
  - **Albus**, disfrazado de vasija [ES-wiki Albus]: «**The cursemongers have destroyed everything.**» y «We're finished. **The whole village is finished.**» Luego te da su mitad del medallón: «A chosen land awaits us Albinaurics. The medallion is the key that leads to the city.»
  - **Gideon te manda a ti** [EN-wiki Gideon/dialogue]: si tienes la mitad derecha, «**Find the Albinauric woman.** She hides in a cave to the west of the Laskyar Ruins». Si tienes la izquierda, «**Find the village of the Albinaurics.** It lies to the southwest of Liurnia, below the Altar clifflands. And some of the old village folk have hidden the secret medallion's other half somewhere.» Al tener media medalla, **Ensha te embosca** en la Mesa Redonda [ES-wiki Gideon, l. 36].
  - **Latenna** [EN-wiki]: «That I possess no such medallion. **Or have you come to take more from me? Was my other half not enough?**» Su «otra mitad» es su lobo, Lobo [EN-wiki].
  - **Albinauric Pot** [EN-wiki]: «The Knights of the Cuckoos do declare. Behold, thy defiled blood…» Ya los perseguían antes.
  - **Ivory Sickle** [EN-wiki]: «dedication to the Haligtree, **despite never having entered its presence**». Morían fieles a un refugio que nunca vieron.
- **La atrocidad:** Gideon, el «omnisciente» de la Mesa Redonda que te da consejos, mandó arrasar la aldea para quitarles el medallón del Árbol Hierático. Cuando no lo encontró, **te mandó a ti** a terminar el trabajo, con la dirección exacta de la aldea y de Latenna.
- **Ancla:** **Miquella** (el refugio prometido) y **Malenia**: Gideon, al llegar tú al Árbol Hierático, dice «I'd expect to find Malenia there». Además, el ángulo «TÚ»: fuiste el recadero.
- **¿Lo sabía el jugador normal?**
  - Que la aldea está destruida, sí.
  - Que la orden fue de Gideon solo lo sabe quien agota a Nepheli, y casi nadie lo une con que Gideon le da al jugador la dirección de la aldea.
- **NO decir:**
  - Que Latenna muere «por tu culpa». La [EN-wiki] dice que al mostrarle el medallón «she will die» y dejas sus cenizas, y que si ya tenías la mitad izquierda «Latenna will already be dead». Puede ir como PREGUNTA, **solo después de mirar el cuadro**.
  - Que el perfumista trabajaba para Gideon (la [ES-wiki] dice «podría»).
  - La cita del Bloodclot (ya usada en Mohg).

## 3. Gancho de intro y cierre

- **Gancho, Capilla de la espera:** es el primer cuarto del juego.
  - [EN-wiki Chapel of Anticipation]: al despertar, «Their ill-starred Finger Maiden is slumped against the south wall, **lying in a pool of her blood**. Her body holds the Tarnished's Wizened Finger».
  - Dedo marchito del Sinluz [EN-wiki]: «It is a **relic of those who came before**, left to help those who would come after.»
  - Frase: el primer cadáver que pisaste en Elden Ring fue el de tu propia doncella, y su dedo lleva todo el juego en tu inventario.
  - Quién la mató, como PREGUNTA.
  - Comprobar con un cuadro de `HJ6EIysyst8` desde el s 0 (capítulo «The Journey Begins»).
  - **No repetir:** «maidenless» de Varré ni «no sirves a ninguna» (Sinluz y Mohg).
- **Cierre:** volver al mapa entero con los 5 alfileres y la capilla. «El mapa no es un paisaje: es un expediente.» Después, preguntar cuál de los cinco pisó sin mirar y pedir el siguiente semidiós (apuntados: Bayle, Rennala, Godwyn y Midra).

## 4. Mapa: u,v en `mundo.jpg` (9644×9118)

| Punto | u, v | Fuente |
|---|---|---|
| Iglesia de Elleh | 0,380, 0,792 | ✅ [MAP] |
| El primer paso (gracia junto a la Capilla de la espera; la capilla no está en el mapa) | 0,3836, 0,8062 | ✅ [MAP] |
| Tumba abandonada | 0,3874, 0,8107 | ✅ [MAP] |
| Velo Tormentoso | 0,3256, 0,7333 | ✅ [MAP] |
| Afueras del Bosque Neblinoso (Mistwood Outskirts) | 0,451, 0,761 | ✅ [MAP] |
| Aldea Summonwater | 0,4503, 0,72 | ✅ [MAP] |
| Árbol áureo menor de Necrolimbo | 0,4706, 0,765 | ⚠ [OJO] |
| **Pozo del río Siofra** (entrada en superficie; Nokron está debajo) | ≈ 0,475, 0,770 | ⚠ [OJO], estructura circular al este del árbol menor |
| Ruinas del Bosque Neblinoso (el cráter de la estrella, entrada a Nokron) | ≈ 0,459, 0,785 | ⚠ [OJO] |
| Árbol áureo menor de Liurnia (suroeste) | 0,1497, 0,588 | ⚠ [OJO]; recortado otra vez hoy: 0,148, 0,587 |
| **Meseta del Altar** («Altar clifflands»): centro | ≈ 0,184, 0,646 (se extiende de u 0,142 a 0,22 y de v 0,622 a 0,669) | ⚠ [OJO] |
| **Aldea de los albináuricos** | **PENDIENTE.** Según Gideon está «al suroeste de Liurnia, bajo los acantilados del Altar», o sea al pie de la meseta de arriba. Fijar el punto con un cuadro del mapa del juego | — |
| Ruinas de Laskyar y Cabaña del lobo aletargado | PENDIENTE | — |
| Leyndell | ≈ 0,45, 0,39 | ⚠ dossier de Márika |
| **Dominula** | ≈ 0,379, 0,279 | ⚠ [OJO], íconos de molinos |
| Castillo Sombrío (de referencia) | ≈ 0,305, 0,29 | ⚠ [OJO] |
| **Castillo de Sól** | ≈ 0,630, 0,195 | ⚠ [OJO], fortaleza amurallada al oeste del lago helado (≈ 0,686, 0,224) |
| Árbol menor del Campo sacroníveo | ≈ 0,587, 0,219 | ⚠ [OJO] |
| Árbol Hierático de Miquella (destino del medallón) | ≈ 0,581, 0,110 | ⚠ [OJO] |

**Ruta que sugiere el guion:** Capilla → Pozo de Siofra (bajada a Nokron) → Aldea de los albináuricos → Leyndell → Dominula → Castillo de Sól → Árbol Hierático. La línea del medallón (Aldea → Sól → Árbol Hierático) sirve de hilo visual entre el N.º 1 y el N.º 2.

## 5. Pegatinas (nombres de archivo de la [EN-wiki])

| Puesto | Imágenes |
|---|---|
| Gancho | `Eldenringchapelofantic.jpg` · `ER Icon Tool Tarnished's Wizened Finger.png` |
| N.º 1 Aldea | `ER Village of the Albinaurics 2.jpeg` · `ER Site of Grace Village of the Albinaurics.png` · **caras**: `ER NPC Closeup Albus.png`, `ER NPC Closeup Latenna.png`, `ER NPC Closeup Nepheli.png`, `ER NPC Closeup Gideon.png` · `ER Enemy Omenkiller.png` · `ER Village of Albinaurics OK.jpg` · `ER Icon Key Item Haligtree Secret Medallion (Left).png` · `ER_Icon_Key_Item_Haligtree_Secret_Medallion_(Right).png` · `ER Icon pot albinauric.png` · `ER Icon weapon Ivory Sickle.png` |
| N.º 2 Sól | `ER Castle Sol.png` · `Elden Ring Church of the Eclipse (Panorama).png` · `ER Site of Grace Church of the Eclipse.png` · `Commander Niall.jpg` (comprobar que se le ve la cara, §R44) · `ER Icon weapon Veteran's Prosthesis.png` · `ER Icon weapon Eclipse Shotel.png` |
| N.º 3 Nokron | `ER Nokron, Eternal City.png` · `ER Siofra River.png` · `ER Icon Key Item Fingerslayer Blade.png` · `ER Icon Remembrance of the Naturalborn.png` · `ER Icon Armor Nox Monk Hood.png` · `ER Icon Armor Iji's Mirrorhelm.png` · `ER Icon Ash Mimic Tear Ashes.png` |
| N.º 4 Dominula | `ER Dominula, Windmill Village.png` · `ER Site of Grace Windmill Village.png` · `ER Godskin Apostle Dominula.jpeg` · `ER Render Godskin Apostle.png` · `ER Icon Armor Festive Garb.png` · `ER Icon Tool Festive Grease.png` |
| N.º 5 Leyndell | `ER Leyndell, Royal Capital.png` · `ER Object Ancient Dragon Gransax01.png` · `ER Icon weapon Bolt of Gransax.png` · `ER Icon Armor Malformed Dragon Armor.png` |

**Cuidado:** en la Aldea, la [EN-wiki] usa `ER NPC Closeup Albus.png`; la [ES-wiki], `NPC Albus.png`. Comprobar en la hoja `pegatinas_check.jpg` (§R32) que cada cara es de quien se nombra.

## 6. Clips (de 2 a 4 por puesto; segundos aproximados, salvo los fechados con [AC])

| Puesto | Clip | Qué se ve |
|---|---|---|
| Gancho | `HJ6EIysyst8` desde el s 0 («The Journey Begins») | Despertar en la capilla, con la doncella muerta contra la pared sur. **Fijar el segundo y mirar el cuadro** |
| N.º 1 | `HJ6EIysyst8`, tramo 56559-90600 («South Liurnia»; la aldea no tiene capítulo propio) | La aldea, las vasijas y el Asesino de augurios. **Fijar el segundo** |
| N.º 1 | `gcxjsITgfBA` (Stratek) | Albus y Latenna con el audio del juego (ver §7) |
| N.º 1 | `kEbyJcUMPGk` (Terry Goodwin) | Nepheli sobre Gideon y la masacre (ver §7) |
| N.º 1 | `HJ6EIysyst8` s 290780 («Gideon») | Gideon de jefe, de remate opcional |
| N.º 2 | `HJ6EIysyst8` s 242497 («Castle Sol») | El castillo y la azotea |
| N.º 2 | `HJ6EIysyst8` s 244708 («Niall») | La pierna-cuchilla en acción |
| N.º 2 | `GE7410sQbio` (Jason's Video Games Source, 65 s) | Hablar con el espíritu de la Iglesia del Eclipse y tomar la Shotel. **Sin subtítulos: escucharlo entero** |
| N.º 2 | `HJ6EIysyst8` s 245237 («Consecrated Snowfield») / 260084 («Haligtree») | Hacia dónde llevaba el medallón |
| N.º 3 | `HJ6EIysyst8` s 104227 («Siofra River») | El cielo falso bajo tierra |
| N.º 3 | `HJ6EIysyst8` s 128933 («Nokron») y 129985 («Mimic Tear») | La ciudad y la lágrima mimética |
| N.º 3 | `HJ6EIysyst8` s 153936 («Astel») | Solo si se dice «otra ciudad eterna» (ver §2) |
| N.º 4 | `HJ6EIysyst8`, tramo 170036-215625 («Altus Plateau»; Dominula sin capítulo propio) | Molinos, bailarinas y el Apóstol. **Fijar el segundo** |
| N.º 5 | `HJ6EIysyst8` s 215625 («Leyndell») | Gransax sobre la muralla al entrar. **Fijar el segundo** |

## 7. Lo que hay que ESCUCHAR (líneas fechadas con [AC]; ±1 s; Whisper al cortar)

| Clip | Segundo | Línea |
|---|---|---|
| `kEbyJcUMPGk` | 17 | «My father cast me out. For indulging my emotions…» |
| `kEbyJcUMPGk` | 46 | «…can no longer trust in father…» |
| `kEbyJcUMPGk` | 50-53 | «…such tragedy… Where is the justice he purports, in that?» |
| `gcxjsITgfBA` | 32-34 | Albus: «We're finished. The whole village is finished.» |
| `gcxjsITgfBA` | 37 | Albus: «The cursemongers have destroyed everything.» |
| `gcxjsITgfBA` | 59-63 | Albus: «A chosen land awaits us Albinaurics. The medallion is the key…» |
| `gcxjsITgfBA` | 116-119 | Latenna: «…or have you come to take more from me? Was my other half not enough?» |
| `GE7410sQbio` | ¿? (65 s en total) | Alma del Eclipse: «Ohh great sun! Frigid sun of Sol!…». **Sin [AC]** |
| PENDIENTE | — | Alma de la azotea de Sól («Lord Miquella, forgive me»). No se encontró clip propio; buscarla en `HJ6EIysyst8` tras 242497 |
| PENDIENTE | — | Alma de Dominula («don't skin me»). No se encontró clip; buscarla en `HJ6EIysyst8`, tramo de Altus |

Si la voz dice «escucha», la línea tiene que OÍRSE en la mezcla final (regla de oro 10, `previews/citas_audio.mp3`).

## 8. Candidatos descartados

| Candidato | Por qué no |
|---|---|
| Liurnia inundada | No hay ningún texto que explique por qué está bajo el agua: sería inventar |
| Castillo Sombrío | Casa Marais y Elemer, pero no se encontró una atrocidad con texto |
| Ordina, pueblo litúrgico | Sin texto. Solo fantasmas de arqueras albináuricas y de Cuchillos Negros |
| Aldea Achacosa | Todo es Llama Frenética, que es de Midra (reservado) |
| Cueva de la cárcel | Nada fuerte |
| Aldea de los Ermitaños | Hay bailarines de Dominula muertos, pero sin texto que lo explique |
| Jarburgo (Liurnia este) | **Respaldo.** Living Jar Shard: «…targets for poachers»; Diallos muere defendiéndolo; Jar-Bairn: «Strong enough I deserve to have Uncle's insides». Sin semidiós y repite región con la Aldea |

## 9. Pendiente antes del guion

1. Fijar la u,v de la **Aldea de los albináuricos**, de Laskyar y de la Cabaña con un cuadro del mapa del juego. Confirmar las ⚠.
2. Fijar los segundos de `HJ6EIysyst8`: capilla (doncella muerta), aldea, Dominula, Gransax y las dos almas de Sól.
3. Transcribir el es-ES de Eliteguías para Festive Garb y Festive Grease, Nox Monk Hood, el yelmo de Iji, las almas de Sól y Dominula, Albinauric Pot e Ivory Sickle, y el nombre de la Capilla de la espera.
4. Decidir el N.º 5: Gransax (débil, repite la Meseta Altus) o un lugar nuevo de otra región.
5. Mirar en un cuadro qué pasa con Latenna al darle el medallón antes de decir nada de su muerte.
