# Dossier: «5 atrocidades de Márika que el juego te ESCONDIÓ»

Canal Runa Caída. Investigación del 1-dic-2026 (subagente). RENOVACIÓN de `KKxhcwon2kg` (5:54). Todo sale de las fuentes de abajo, leídas hoy por API, descarga directa o `yt-dlp` (solo subtítulos, capítulos, metadatos y cuadros sueltos; ningún video bajado). Nada de memoria. Wikitext guardado en `_investigacion/raw/` (`en_*.txt`, `es_*.txt`).

## 0. Fuentes y cómo leerlas

| Clave | Fuente | Para qué sirve |
|---|---|---|
| **[EN-wiki]** | `https://eldenring.fandom.com/wiki/<Page>` (API `action=parse&prop=wikitext`). Páginas: Queen Marika the Eternal (+ /dialogue = Ecos de Márika) · Smithing Master Hewg/dialogue · Roderika, Spirit Tuner/dialogue · Golden Braid · Grandmother · Shaman Village · Shaman · Iris of Grace · Iris of Occultation · Original Sin · Primordial Nightlord's Rune · Cutting-Gifted Tribe · Hornsent (people) · Hornsent/dialogue · Sir Ansbach/dialogue · Enir-Ilim · Gate of Divinity · Golden Order · Those Who Live in Death · Fia · Godwyn the Golden · Night of Black Knives · Messmer the Impaler · Remembrance of the Impaler · Misbegotten · Winged Misbegotten Ashes · Marika's Scarseal/Soreseal · Blessing of Marika · Mimic's Veil · Erdtree Burial · Shadow Keep… | Texto inglés exacto, japonés (JP_line) y ubicaciones |
| **[ES-wiki]** | `https://eldenring.fandom.com/es/wiki/<Página>` (API). Reina Márika la Eterna · Árbol Áureo · Señor del Círculo · Noche de los Puñales Negros · Asesina de los Cuchillos Negros · Godwyn el Dorado · Maestro herrero Hewg · Roderika · Aquellos que viven en la muerte… | Nombres es-ES y los alias «versión latinoamericana» |
| **[EG]** | Eliteguías `https://www.eliteguias.com/guias/e/er/elden-ring_<sección>-pNNN.php` (ISO-8859-1). talismanes-p103 (Trenza dorada) · p41/p79 (Marcas de Márika) · p54 (Quiste) · objetos-p778/p743 (Iris) · p742 (Bendición) · p744 (Runa de Márika) · p194 (Velo de imitador) · encantamientos-p116 (Árbol Áureo pequeño) · p23/p24 (Letanía / Hoja de la Orden) · cenizas-espiritus-p48 (bastardo alado) · armaduras-p424/425 (Cuchillo Negro) | Descripciones **es-ES transcritas del juego**. Tiene erratas: se marcan [sic] |
| **[AC]** | Subtítulos automáticos de YouTube (`yt-dlp --write-auto-subs`, pista `en-orig`) de compilaciones de diálogos con audio del juego y subtítulos del juego en pantalla | Fechar líneas. **±1 s**: pasar Whisper al cortar |
| **[FR]** | Cuadro suelto bajado con `yt-dlp -g` + `ffmpeg -ss` y mirado | Comprobar que el plano es el que se dice |
| **[TR]** | *Story Trailer* oficial BANDAI NAMCO Europe `K_03kFqWfqs` (tiempos ya medidos con Whisper en el dossier de Maliketh) | La Noche |
| **[COM]** | `canales/comentarios/runa_caida.json` (fecha 2026-12-01, 10 días) | Comentarios útiles |

Clips limpios usados: **Stratek** (compilaciones de diálogos, audio del juego y subtítulos del juego quemados), **SourceSpy91** (`-7P1VNhon6E` SotE 100 % sin comentarios, 84 896 s, con capítulos; `HJ6EIysyst8` juego base), **NeoJetty** (`0exgahfq0iE`, audio del juego), **Project ACE**, **Ape Knight Gaming**, **Lore Turtle** (`LDHuwbF40qA`, montaje de ecos con audio del juego). Prohibidos (como en Maliketh): Fextralife, pgp, Shirrako, Lance McDonald, IGN, VaatiVidya, Zullie, PowerPyx. **Escuchar cada clip antes de usarlo**: solo se comprobaron subtítulos y cuadros.

### Nombres oficiales en español — inglés → es-ES (→ LatAm)

| Inglés | Español oficial (es-ES) | LatAm / nota |
|---|---|---|
| Queen Marika the Eternal | **Reina Márika la Eterna** [ES-wiki][EG] | **«Reina Márida la Eterna»** = alias «versión latinoamericana» en [ES-wiki]; lo confirma el comentario de @EdgarFelipe-d9y («no es marika es marida»). Texto del juego LatAm NO VERIFICADO de primera mano |
| Erdtree | **Árbol Áureo** | **«Terrárbol»** en LatAm ([ES-wiki] página Árbol Áureo; y @EdgarFelipe-d9y) |
| Elden Lord | **Señor del Círculo** | **«Señor de Elden»** LatAm ([ES-wiki]) |
| Night of the Black Knives | **Noche de los Puñales Negros** [ES-wiki][EG] | LatAm **NO VERIFICADO** (no está en [ES-wiki]; alucare.fr es traducción automática, no vale). Ver recomendación abajo |
| Black Knife Assassins | **asesinas de los Cuchillos Negros** · Armadura/Capucha de Cuchillo Negro [EG] | — |
| Smithing Master Hewg | **Maestro herrero Hewg** [ES-wiki] | pronunciación: pendiente (añadir a `pronunciacion` del guion) |
| Roderika | **Roderika** | — |
| Golden Braid | **Trenza dorada** [EG talismanes-p103] | — |
| Grandmother | **la Matriarca** [EG] (JP 大母 = «Gran Madre») | — |
| Shaman Village | **Aldea del Chamán**, en **Interior de Vista Sombría** (Hinterland) [EG] | — |
| O Mother (gesto) | NO VERIFICADO en es-ES (en EG no aparece) | decir «el gesto de "Oh, madre"» |
| Minor Erdtree (encantamiento) | **Árbol Áureo pequeño** [EG encantamientos-p116] | — |
| Iris of Grace / of Occultation | **Iris de la Gracia** / **Iris de la Ocultación** [EG] | — |
| Marika's Scarseal / Soreseal | **Marca cicatrizada de Márika** / **Marca ulcerada de Márika** [EG] | — |
| Blessing of Marika / Marika's Rune | **Bendición de Márika** / **Runa de Márika** [EG] | — |
| Shadow Keep | **Fortaleza sombría** [EG] | — |
| Fort of Reprimand | **Fuerte de la reprimenda** [EG] | — |
| Tree Sentinel | **Centinela agreste** [EG] | — |
| Hornsent | **Cornamentado** / los cornamentados | el canal ya lo usa (Messmer) |
| Gate of Divinity | **Puerta de la Divinidad** | ya usado en Radahn |
| Those Who Live in Death | **quienes viven en la muerte** / «aquellos que viven en la muerte» [EG] | — |
| Litany of Proper Death / Order's Blade | **Letanía de una muerte digna** / **Hoja de la Orden** [EG] | — |
| Fia, the Deathbed Companion | **Fia, la Consorte de los Finados** [ES-wiki] | — |
| Misbegotten | **Bastardo** (Cenizas de bastardo alado) [EG] | ya usado en Godrick |
| Mimic's Veil | **Velo de imitador** («Malicia de Márika») [EG] | — |

**Recomendación «Noche de los Puñales Negros» vs «Cuchillos Negros»:** en la VOZ decir **«la Noche de los Cuchillos Negros»**. Motivos: (1) el propio juego es-ES llama a las asesinas «de los Cuchillos Negros» y al arma «Cuchillo negro», así que no es inventado; (2) los videos de Godrick, Ranni y Melina ya lo dijeron así y el de Maliketh dijo «Puñales» → @kaelisaac6114 (30-nov, 1 like) dice que «se escucha raro»; (3) el nombre LatAm del evento no se pudo verificar. En pantalla, UNA vez, la tarjeta: «Noche de los Puñales Negros (versión de España)». Contestarle a @kaelisaac6114 en el video con eso. No afirmar cuál es el texto LatAm.

## 1. Quién es Márika ✅ CONFIRMADO

Reina Márika la Eterna, diosa de las Tierras Intermedias, fundadora de la Orden Dorada, que hizo de su propia persona el dogma: el clérigo Corhyn lo dice textual, «The Golden Order is founded on the principle that Marika is the one true god» [EN-wiki Golden Order]. Es también Radagon (Ley de Regresión; ya contado en el video de Radagon). En la expansión se revela que nació en la **Aldea del Chamán**, un pueblo de chamanes del Reino de las Sombras que los cornamentados torturaban [EN-wiki Shaman Village, Shaman]. Hoy está crucificada y rota dentro del Árbol Áureo.

**Contexto del video viejo (1-2 frases cada uno, NO son puestos):** exilió a Godfrey y le quitó la Gracia · mandó la guerra contra los Gigantes de Fuego · escondió bajo Leyndell a sus hijos augurio (Morgott y Mohg) · ordenó la purga de los cornamentados (Messmer) · rompió el Círculo de Elden.

## 2. CANDIDATAS, cada una con veredicto

### C1. Hewg, el herrero prisionero que fabrica armas para matar a un dios ✅ CONFIRMADO — material NUEVO (grep negativo de «Hewg»)
- Hewg está encadenado a la Mesa Redonda: «I'm a prisoner, and these are my chains… trapped by the Hold, undying, smithing for you fools» y «it helps me forget. The sheer terror of her...» (JP あのお方の恐ろしさ, «el terror de aquella persona») [EN-wiki Smithing Master Hewg/dialogue].
- **Plegaria escondida** (solo si te acercas sin que te vea, tras preguntarle «¿eres un prisionero?»): «Your divinity, have mercy, and grant me forgiveness. The road is yet long. A god is not easily felled. But one day, without fail, you will have your wish. So please, grant me forgiveness, Queen Marika...» [EN-wiki]. Si lo pillas: «those words were not meant for you… my prayers are mine and mine alone» [AC XdYkyHQy4yI 173 s].
- Hablando solo: «I can do better than this! It needs to slay a bloody god!» [EN-wiki].
- Al subir un arma al máximo: «A weapon to slay a god!… Now wield it, and kill them. The demigods. And their god. **Queen Marika herself wishes it so.**» [EN-wiki]. Al morir (tras Maliketh): «Use my masterpiece to slay a god… And my promise to Q-queen Marika» (JP 女王マリカとの誓約, «el juramento con la reina Márika») [EN-wiki].
- Roderika lo confirma: «I know he was given this great entreaty; to craft a weapon which could slay a god… **A fearsome curse, put on him by Queen Marika.**» y, al final, «Slay the god, Marika, who cursed us all.» [EN-wiki Roderika/dialogue].
- Hewg es un **bastardo** (JP 混種) [EN-wiki]; las Cenizas de bastardo alado: «Los bastardos se consideran un castigo por entrar en contacto con el crisol y, desde que nacen, son tratados como esclavos o algo peor.» [EG cenizas-espiritus-p48]. ⚠ Ese texto NO nombra a Márika; el video de Godrick ya contó a los bastardos esclavos de Morne → solo de apoyo.
- **Filtro R46:** la plegaria solo se oye si te escondes; la línea «Queen Marika herself wishes it so» exige un arma +25/+10. El jugador normal NO la oyó. **Atrocidad:** una diosa que esclaviza a un herrero sin muerte posible para que fabrique, sin fin, las armas que la maten a ella y a sus hijos.
- Diálogo en español NO VERIFICADO → la voz parafrasea y se ESCUCHA en inglés.

### C2. La Trenza dorada: la confesión que Márika dejó en su aldea ✅ CONFIRMADO (texto) + ⚠ ESPECULACIÓN (qué confesó)
- Trenza dorada [EG talismanes-p103]: «Una trenza de cabello dorado cortada. La ofrenda de la reina Márika a la Matriarca. […] ¿Cuál fue su plegaria? ¿Su deseo, su confesión? No queda nadie para responder y Márika nunca regresó a casa.» JP: 告解 (confesión, término religioso) y 大母 (Gran Madre). La wiki enlaza «her confession» con la página **Original Sin** [EN-wiki Golden Braid].
- La aldea es una **zona secreta**: solo se abre haciendo el gesto «O Mother» ante una estatua de Márika junto a la gracia Puerta trasera de la Fortaleza sombría; la custodian **dos Centinelas agrestes** que llevan cada uno una **Bendición de Márika** [EN-wiki Shaman Village; EG objetos-p742: «Creada por Márika para Messmer. Fue la única que preparó.»]. → si la bendición era única, ¿por qué la llevan los guardianes de su aldea? ⚠ pregunta, no dato.
- El Recuerdo del Empalador dice que Messmer quedó escondido «junto al pecado original» (❌ ya contado en Messmer, solo como puente).
- Nightreign, Runa del Señor de la Noche primordial: la tribu de los injertos «had glimpsed what they should not; the very sin of the Erdtree. For their trespass, so were they punished.» (JP 黄金樹の罪) [EN-wiki Primordial Nightlord's Rune]. ⚠ No nombra a Márika.
- [EN-wiki Queen Marika] cita una página oficial de Bandai Namco (eventos de SotE) según la cual Márika veló el Reino de las Sombras para ocultar las pruebas de sus pecados. **NO VERIFICADO** directamente (no se abrió la página) → no decirlo como cita.
- ❌ Ya contado (Melina): Árbol Áureo pequeño, «Márika bañó su aldea natal en oro, sabiendo muy bien que no había nadie a quien sanar» → solo 1 frase de contexto.
- **Filtro R46:** zona secreta + talismán dentro de un tronco; casi nadie leyó la descripción. Contar como **pregunta**: «¿qué confesó?».

### C3. La Puerta de la Divinidad: el dios que nació de una pila de cadáveres ✅ CONFIRMADO + ⚠ ESPECULACIÓN (que sea Márika)
- Ansbach, en confianza: «The tower of shadow houses a divine gateway. A well-kept secret, it was, but... The gateway was once the birthplace of a god. **A god we know all too well.**» [EN-wiki Sir Ansbach/dialogue]. ⚠ No dice «Márika».
- La Puerta, en la cima de Enir-Ilim, la torre de los cornamentados, está hecha de **innumerables cadáveres prensados y fundidos** en dos columnas [EN-wiki Gate of Divinity, descripción visual comprobable en el juego].
- El Cornamentado: «The Erdtree is my peoples' enemy—**By Marika long betray'd, set aflame.**» y al final «Lord of the Erdtree, Lord of Marika... You too deserve to face the reckoning. Your lord is slain. And you are next, Marika.» [EN-wiki Hornsent/dialogue].
- ❌ La purga de los cornamentados ya se contó (Messmer y video viejo): aquí el ángulo nuevo es **la traición** (usó su puerta para ser diosa y después los quemó) + la puerta de cadáveres.
- ❌ El video de Radahn ya mencionó la Puerta (por Miquella), no su origen.

### C4. «Hay que exterminarlos hasta el último»: la Orden de Márika contra quienes viven en la muerte ✅ CONFIRMADO (ángulo nuevo; ⚠ roce con Maliketh)
- Eco de Márika en el **Gran Ascensor de Dectus** (lo recita Melina): «The Erdtree governs all. The choice is thine. Become one with the Order. Or divest thyself of it. To wallow at the fringes; a powerless upstart.» [EN-wiki Queen Marika/dialogue]. Grep negativo: NUNCA usado en el canal.
- D: «Those Who Live in Death fall outside the principles of the Golden Order. Their mere existence sullies the guidance of gold, tainting its truth. And so it is, the vermin must be exterminated... Down to the very last.» [EN-wiki Those Who Live in Death; AC q-YL48Rr7L0 con subtítulo del juego en pantalla, captura 12]. ❌ La presentación de D («cazo a quienes viven en la muerte») ya se usó en Maliketh; esta línea no.
- Letanía de una muerte digna / Hoja de la Orden [EG encantamientos-p23/p24]: «Un encantamiento utilizado por los fundamentalistas de la Orden Dorada… Cualquiera que sea abatido por este encantamiento no podrá revivir. La función de estos cazadores es erradicar la causa profanada: todo por la perfección de la Orden Dorada.»
- Rogier: «These souls have committed no offence. They have every right to life, only, they happened to touch upon a flaw in the Order.» [EN-wiki; AC EbTt4y1bEVc].
- Fia: «Stay the persecution of Those Who Live in Death» y «like the dogmatic brutes of the Golden Order» [EN-wiki Fia; AC ocOp0QdSeos].
- Corhyn: la Orden Dorada se funda en que Márika es el único dios verdadero [EN-wiki Golden Order]. → enlaza la Orden con ella.

### C5. La Gracia era un engaño ✅ CONFIRMADO (texto) — ⚠ roce con Messmer
- Iris de la Gracia [EG objetos-p778]: «En el Reino de las Sombras, este artificio fue empleado por los sacerdotes del Árbol Áureo para calmar, de forma muy efectiva, los temores de su rebaño.» Iris de la Ocultación [EG p743]: lo mismo pero «para **intensificar** […] los temores de su rebaño».
- **El japonés es más duro**: 欺瞞であり、故に効果的であった = «**era un engaño, y por eso era eficaz**» (las dos) [EN-wiki JP_line3]. La traducción española lo suaviza.
- La pupila del iris es la **Runa de Márika** [EN-wiki notas]. Runa de Márika [EG p744]: «Restos dorados de la Gracia concedida personalmente por la reina Márika a los héroes que se unieron a la cruzada por ella… El brillo de la Gracia de la reina Márika ciega hasta a los más hábiles.»
- Marca cicatrizada [EG talismanes-p41]: «Un ojo grabado con una Runa de Elden. Se dice que se trata del sello de la Reina Márika… Estos sellos representan el deber de por vida de aquellos elegidos por los dioses.» Marca ulcerada [EG p79]: «La pesada carga carcome al portador encargado de llevarla, como una maldición de la que no es posible librarse.»
- ❌ Ya contado: el ojo de Messmer con sello de Gracia; Queelign recibe el Iris (video de Messmer, línea 162). Ángulo nuevo: el **texto del iris** (engaño) y las Marcas.

### C6. «Malicia de Márika» ⚠ APOYO (débil)
- Velo de imitador [EG objetos-p194]: «Cuando Godrick fue expulsado de Leyndell […] fue uno de los muchos tesoros que se llevó consigo. También recib eel [sic] nombre de "Malicia de Márika".» Sin más contexto → dato curioso, no puesto.

### C7. Godwyn enterrado en las raíces ⚠ APOYO / respaldo (pide @JohnMaldonado-f8g9i)
- Quiste del Príncipe de la Muerte [EG talismanes-p54]: «procede del Príncipe de la Muerte, un vástago de los dorados y primer semidiós en morir.» El cuerpo de Godwyn en las raíces del Árbol es el origen de la Raíz mortuoria [EN-wiki Erdtree Burial]. ❌ La Noche y la raíz ya se contaron (Maliketh, Ranni) → solo como cierre/guiño.

### C8. Eco del Dormitorio de la Reina ⚠ APOYO
- «O Radagon, leal hound of the Golden Order. Thou'rt yet to become me. Thou'rt yet to become a god. Let us be shattered, both. Mine other self.» [EN-wiki Queen Marika/dialogue]. Grep: no usado. Sirve de cierre (desprecio a su otra mitad).

### C9. Nox «MarikaLineage» / marionetas «descendant of Marika» ⚠ CONTENIDO CAMBIADO — NO VERIFICADO
- Aparece en notas de la wiki; no se comprobó el archivo ni la versión. NO usar sin verificar.

### C10. Las cosas que la comunidad repite y no tienen texto ❌
- «Márika maldijo a Maliketh con el hambre eterna / lo engañó para dejarlo en Farum» (@CaluSeet): sin texto que lo diga. Ver §7.
- «Márika condenó a los cornamentados bajo Leyndell» (@XxfergusxX4694): sin texto. Ver §7.

### LO YA CONTADO EN EL CANAL (grep de `Márika|Hewg|Dectus|trenza|iris|Rogier|Fia|Ansbach|bastardo|Puerta de la Divinidad|quienes viven` en `videos/er_*/guion.py`)
- **Godfrey:** ecos de la Tercera Iglesia (exilio, «os despojo de la Gracia»), Iglesia del Peregrinaje y Primera Iglesia (gigantes); gemelos augurio bajo tierra.
- **Melina:** «hija de Márika»; ecos Tercera/Primera Iglesia; **Árbol Áureo pequeño** (aldea natal bañada en oro); ojo sellado / Reina del Ojo Velado.
- **Messmer:** purga de los cornamentados por orden de Márika; Bendición de Márika («la única que preparó»); Runa de Márika; Recuerdo del Empalador (ojo arrancado + sello de Gracia + «junto al pecado original»); «Madre… Márika… una maldición»; **Queelign recibe el Iris de la Gracia**; Túnica de cordón trenzado; bestia divina = plegaria de una anciana contra Márika.
- **Maliketh:** Muerte extraída / Orden Dorada; asesinas = númenes ligadas a Márika; «Aun así, ella lo traicionó»; presentación de D; Raíz mortuoria.
- **Morgott:** la Orden hizo de los augurios una maldición. **Radagon:** Ley de Regresión, «hijos de un solo dios», Trenza roja de gigante. **Ranni:** la Noche, Godwyn. **Sinluz:** eco del Muro exterior («sacrificios»), Zampaheces y Maldición del semillero. **Rykard:** «guerras de exterminio». **Godrick:** bastardos esclavos de Morne; Roderika (no Hewg). **Radahn:** Puerta de la Divinidad (por Miquella). **Miquella:** Ansbach (otras líneas).
- **NUNCA contado:** Hewg y su plegaria · Roderika «maldición de Márika» · Trenza dorada / confesión · gesto «O Mother» y Centinelas de la aldea · texto del Iris (engaño) · Marcas cicatrizada/ulcerada · eco de Dectus · eco del Dormitorio · Letanía/Hoja de la Orden · Rogier «no han cometido ningún delito» · Fia «persecución» · Ansbach «cuna de un dios» · Cornamentado «por Márika traicionados» · Puerta hecha de cadáveres · Velo «Malicia de Márika» · Nightreign «pecado del Árbol Áureo».

## 3. Citas listas para usar (EN del juego; ES = traducción del canal salvo [EG])

| Cita | Fuente | Estado |
|---|---|---|
| «Your divinity, have mercy, and grant me forgiveness… A god is not easily felled… So please, grant me forgiveness, Queen Marika...» → «Su divinidad, tened piedad y concededme el perdón. El camino aún es largo. Un dios no cae fácilmente. Pero un día, sin falta, tendréis vuestro deseo. Así que, por favor, perdonadme, reina Márika.» | Hewg [EN-wiki] | ✅ EN · ES NO VERIFICADO |
| «Now wield it, and kill them. The demigods. And their god. Queen Marika herself wishes it so.» → «Ahora empúñala y mátalos. A los semidioses. Y a su dios. La propia reina Márika lo desea.» | Hewg [EN-wiki] | ✅ EN |
| «A fearsome curse, put on him by Queen Marika.» / «Slay the god, Marika, who cursed us all.» | Roderika [EN-wiki] | ✅ EN |
| «¿Cuál fue su plegaria? ¿Su deseo, su confesión? No queda nadie para responder y Márika nunca regresó a casa.» | Trenza dorada [EG] | ✅ es-ES del juego |
| «The gateway was once the birthplace of a god. A god we know all too well.» | Ansbach [EN-wiki] | ✅ EN |
| «The Erdtree is my peoples' enemy—By Marika long betray'd, set aflame.» | Cornamentado [EN-wiki] | ✅ EN |
| «Become one with the Order. Or divest thyself of it. To wallow at the fringes; a powerless upstart.» | Eco de Dectus [EN-wiki] | ✅ EN |
| «…the vermin must be exterminated... Down to the very last.» | D [EN-wiki] | ✅ EN |
| «These souls have committed no offence. They have every right to life…» | Rogier [EN-wiki] | ✅ EN |
| «La función de estos cazadores es erradicar la causa profanada: todo por la perfección de la Orden Dorada.» | Letanía de una muerte digna [EG] | ✅ es-ES |
| «…empleado por los sacerdotes del Árbol Áureo para calmar, de forma muy efectiva, los temores de su rebaño.» + JP «era un engaño, y por eso eficaz» | Iris de la Gracia [EG] + [EN-wiki JP] | ✅ |
| «…como una maldición de la que no es posible librarse.» | Marca ulcerada de Márika [EG] | ✅ es-ES |
| «They had glimpsed what they should not; the very sin of the Erdtree.» | Runa del Señor de la Noche primordial (Nightreign) [EN-wiki] | ✅ EN, ⚠ no nombra a Márika |

## 4. Lugares para MAPAS (x,y en rejilla 0-1; y desde arriba)

| Lugar | Mapa | x, y | Estado |
|---|---|---|---|
| Leyndell / Árbol Áureo | `mapas/mundo_rejilla.jpg` | 0,45, 0,39 / 0,49, 0,42 | ✅ (del dossier de Maliketh) |
| Mesa Redonda (Hewg, Roderika, D, Fia, Rogier) | — | fuera del mapa | usar `pantallas/01,03,12,13,14` |
| Gran Ascensor de Dectus | mundo_rejilla | NO MEDIDO (entre Liurnia y la meseta de Altus) | pendiente |
| Fortaleza sombría (Shadow Keep) | `mapas/sombras_rejilla.jpg` | ≈ 0,50, 0,43 | ⚠ a ojo; calibrado con el Gólem de horno «Church District Highroad» = 0,634, 0,512 [EN-wiki Map:Enemy Location - Furnace Golem] |
| Interior de Vista Sombría (meseta verde) | sombras_rejilla | ≈ 0,60–0,76, 0,36–0,44 | ⚠ a ojo |
| Aldea del Chamán («Interior oriental», se entra por el oeste) | sombras_rejilla | ≈ 0,72, 0,39 | ⚠ a ojo — confirmar en `sombras_rejilla.jpg` antes del MG |
| Belurat / Enir-Ilim / Puerta de la Divinidad | sombras_rejilla | ≈ 0,27, 0,58 | ⚠ a ojo (Rauh = 0,283, 0,49 y Llanura de las tumbas = 0,385, 0,66 por la calibración) |
| Fuerte de la reprimenda (Iris de la Ocultación) | sombras_rejilla | NO MEDIDO | pendiente |

Ruta del n.º 2: Fortaleza sombría (estatua + gesto) → sureste → Aldea del Chamán.

## 5. ESCENAS IMPORTANTES y clips (ids y segundos; nada descargado)

| Escena | Clip | Segundos | Nota |
|---|---|---|---|
| Hewg encadenado en su yunque | XdYkyHQy4yI (Stratek) | 0–75 | [FR] 147 s plano del yunque |
| Plegaria de Hewg (plano limpio con subtítulo del juego) | IOUg9QJjUF0 (Project ACE, 60 s) | 3,7–21,5 | alternativa del mismo momento |
| Hewg arma al máximo | 0exgahfq0iE (NeoJetty) | 785–816 | escuchar antes: posible música |
| Roderika en la Mesa Redonda | fBR5XJMPnXM (Stratek) | 513–530 · 576–587 | [FR] 525 s con subtítulo |
| Trenza dorada en el menú | 5y0cWcOk41U (Ape Knight Gaming) | 3–8 | [FR] 5 s |
| Llegada a la Aldea del Chamán (rótulo «Shaman Village») | 5y0cWcOk41U | 40–60 | [FR] 45 y 55 s |
| Gesto «O Mother» | LGb65GUV3uA (Ape Knight Gaming) | 36–43 | [FR] 41 s |
| Centinelas agrestes del Interior (los que llevan la Bendición) | -7P1VNhon6E (SourceSpy91) | capítulo 57751 «Tree Sentinels (Boss Fight)»; 57800–57935 | [FR] 57890 |
| Enir-Ilim (subida) | -7P1VNhon6E | capítulo 81015 «Enir Ilim» → 83750 escalinata | [FR] 83750 |
| Puerta de la Divinidad (cadáveres) | -7P1VNhon6E | entre 84112 y 84199 (antes de «Promised Consort Radahn») | NO capturado; buscar el cuadro |
| Cornamentado | INoq5UMCr-o (Stratek) | 0–24 · 366–385 | [FR] 18 s |
| Ansbach | 6208qZmD8M4 (Stratek) | 170–192 | [FR] 185 s |
| Eco de Dectus (Melina) | LDHuwbF40qA (Lore Turtle) | 64–87 | [FR] 72 s, audio del juego con subtítulo |
| D | q-YL48Rr7L0 (Stratek) | 258–286 | [FR] 275 s |
| Rogier | EbTt4y1bEVc (Stratek) | 486–503 | [FR] 495 s |
| Fia | ocOp0QdSeos (Stratek) | 327–337 · 508–513 | [FR] 510 s |
| La Noche (contexto) | K_03kFqWfqs (tráiler oficial) | 26,1–52,7 [WH]; Godwyn muerto 49 s limpio | — |

### SONIDOS para que la voz los mande ESCUCHAR (cortar como sfx; [AC] = ±1 s → Whisper al cortar)

| # | Línea (EN original) | Video id | Segundos |
|---|---|---|---|
| S1 | Hewg: «Your divinity, have mercy, and grant me forgiveness. The road is yet long. A god is not easily felled. But one day, without fail, you will have your wish. So please, grant me forgiveness, Queen Marika...» | **XdYkyHQy4yI** | **143,8 – 161,5** [AC] (alt. IOUg9QJjUF0 3,7–21,5) |
| S2 | Hewg: «No, no, no… I need to do better than this! This'll never kill a god. I can do better than this! It needs to slay a bloody god!» | XdYkyHQy4yI | 189,8 – 201,0 [AC] |
| S3 | Hewg: «Besides, it helps me forget. The sheer terror of her...» | XdYkyHQy4yI | 64,4 – 71,2 [AC] |
| S4 | Hewg: «…Thanks to you, my wish is granted. Now wield it, and kill them. The demigods. And their god. Queen Marika herself wishes it so.» | **0exgahfq0iE** | **798,9 – 815,5** [AC] (desde «Oh, finally!» 785,4) |
| S5 | Hewg moribundo: «And my promise to Q-queen Marika.» | XdYkyHQy4yI | 335,6 – 341,8 [AC] |
| S6 | Roderika: «…to craft a weapon which could slay a god. Though I can't help but think of it as a curse. A fearsome curse, put on him by Queen Marika.» | fBR5XJMPnXM | 513,0 – 527,2 [AC] |
| S7 | Roderika: «So slay her, with the weapons he smithed. Slay the god, Marika, who cursed us all.» | **fBR5XJMPnXM** | **576,7 – 587,0** [AC] |
| S8 | Ansbach: «The tower of shadow houses a divine gateway. A well-kept secret, it was, but... the gateway was once the birthplace of a god. A god we know all too well.» | **6208qZmD8M4** | **176,8 – 192,0** [AC] |
| S9 | Cornamentado: «The Erdtree is my peoples' enemy—By Marika long betray'd, set aflame.» | **INoq5UMCr-o** | **13,9 – 20,6** [AC] |
| S10 | Cornamentado: «Lord of the Erdtree, Lord of Marika... You too deserve to face the reckoning. Your lord is slain. And you are next, Marika.» | INoq5UMCr-o | 369,4 – 384,4 [AC] |
| S11 | Eco de Dectus (Melina): «The Erdtree governs all. The choice is thine. Become one with the Order. Or divest thyself of it. To wallow at the fringes; a powerless upstart.» | **LDHuwbF40qA** | **64,4 – 86,3** [AC] |
| S12 | D: «Those Who Live in Death fall outside the principles of the Golden Order… the vermin must be exterminated... Down to the very last.» | **q-YL48Rr7L0** | **269,3 – 285,0** [AC] |
| S13 | Rogier: «These souls have committed no offence. They have every right to life, only, they happened to touch upon a flaw in the Order.» | EbTt4y1bEVc | 495,7 – 502,7 [AC] |
| S14 | Fia: «…stay the persecution of Those Who Live in Death.» | ocOp0QdSeos | 508,3 – 513,0 [AC] |
| S15 | Ranni (tráiler): «On a night of wint'ry fog, the Rune of Death was stolen…» | K_03kFqWfqs | 26,1 – 52,7 [WH] |

### Capturas en `pantallas/` (1920×1080; detalle en `pantallas/_fuentes.txt`)
01 Hewg en el yunque (subtítulo de la plegaria) · 02 Hewg rezando · 03 Roderika «A fearsome curse, put on him by Queen Marika» · 04 Trenza dorada en el menú · 05 rótulo «Shaman Village» · 06 campo de flores de la aldea · 07 gesto «O Mother» · 08 Centinela agreste del Interior · 09 celda de Queelign (pobre) · 10 Cornamentado «By Marika long betray'd» · 11 Ansbach «birthplace of a god» · 12 D «sullies the guidance of gold» · 13 Fia «persecution» · 14 Rogier «no offence» · 15 escalinata de Enir-Ilim · 16 Godwyn muerto (tráiler) · 17 Melina, eco de Dectus · 18 Ansbach y Thiollier en Enir-Ilim (NO es la Puerta) · 19 bosque con niebla (tráiler). Falta: la Puerta de la Divinidad y el talismán dentro del tronco con la Matriarca.

## 6. PUESTOS PROPUESTOS (del 5 al 1)

### N.º 5 — «La Gracia era un ENGAÑO» (C5)
- **Gancho:** esa luz dorada que te guía todo el juego… en la expansión hay un objeto que admite para qué servía.
- **Datos:** Iris de la Gracia/Ocultación (calmar o intensificar el miedo del rebaño) [EG] · JP «era un engaño, y por eso eficaz» [EN-wiki] · pupila = Runa de Márika [EN-wiki] · Marca ulcerada «maldición de la que no es posible librarse» [EG].
- **En pantalla:** captura 09 / clip 3wQCfgdGfec; menú del iris (falta captura); mapa sombras: Fortaleza sombría y Fuerte de la reprimenda.
- **ESCUCHAR:** — (ninguna línea fuerte; opcional S11 como puente al n.º 4).
- **Por qué el jugador no lo sabía:** objeto de misión que se entrega a Queelign sin leer; el matiz está solo en japonés.

### N.º 4 — «Hasta el último»: la Orden de Márika contra los que no mueren (C4)
- **Gancho:** su propia voz te lo avisa en un ascensor: o te unes a la Orden, o te arrastras en los márgenes.
- **Datos:** eco de Dectus [EN-wiki] · Corhyn: Márika es el único dios verdadero · D «exterminar hasta el último» · Letanía «erradicar la causa profanada… por la perfección de la Orden Dorada» [EG] · Rogier «no han cometido ningún delito» · Fia «persecución».
- **En pantalla:** 17 (Melina en Dectus), 12, 14, 13; mapa mundo con el Ascensor de Dectus (medir).
- **ESCUCHAR:** S11 (LDHuwbF40qA 64,4–86,3) y S12 (q-YL48Rr7L0 269,3–285,0); S13 opcional.
- **Por qué no lo sabía:** el eco solo sale si descansas en esa gracia y esperas a Melina; la línea de D exige hablarle varias veces.

### N.º 3 — «Un dios que conocemos demasiado bien» (C3)
- **Gancho:** en lo alto de la torre de los cornamentados hay una puerta hecha de cadáveres. Y alguien dice quién nació ahí.
- **Datos:** Puerta de cadáveres fundidos [EN-wiki Gate of Divinity] · Ansbach «la cuna de un dios… uno que conocemos demasiado bien» · Cornamentado «por Márika largamente traicionados, incendiados» · «And you are next, Marika» · ⚠ que el dios sea Márika es deducción (decirlo como pregunta).
- **En pantalla:** 15, 18, 10, 11; clip -7P1VNhon6E 84112–84199 (buscar la Puerta); mapa sombras Belurat/Enir-Ilim.
- **ESCUCHAR:** S8 (6208qZmD8M4 176,8–192,0) y S9 (INoq5UMCr-o 13,9–20,6).
- **Cuidado:** la purga ya se contó (Messmer): solo una frase.

### N.º 2 — «La confesión que nadie oyó» (C2)
- **Gancho:** Márika volvió una vez a su pueblo, dejó un mechón de pelo… y nunca regresó.
- **Datos:** Trenza dorada (plegaria, deseo, confesión; JP 告解) [EG][EN-wiki] · aldea secreta tras el gesto «O Mother» ante su estatua · dos Centinelas agrestes con la Bendición de Márika «la única que preparó» [EG] · Nightreign: «el pecado del Árbol Áureo» ⚠ · (1 frase) el Árbol Áureo pequeño ya contado.
- **En pantalla:** 07 → 08 → 05 → 06 → 04; mapa sombras con ruta Fortaleza → Aldea.
- **ESCUCHAR:** — (la Matriarca no habla; usar la música de la aldea del juego, no Lyria).
- **Etiqueta:** ✅ texto / ⚠ ESPECULACIÓN el contenido de la confesión.

### N.º 1 — «El herrero que forja armas para matarla… porque ella lo pidió» (C1) — la más escondida y la más sólida
- **Gancho:** el viejo herrero de la Mesa Redonda reza en secreto. Y le pide perdón a Márika… por no haberla matado todavía.
- **Datos:** prisionero sin muerte posible, «el terror de ella» · plegaria escondida · «It needs to slay a bloody god!» · «Queen Marika herself wishes it so» · Roderika: «una maldición terrible que le puso la reina Márika» y «mata al dios, a Márika, que nos maldijo a todos» · (apoyo) bastardos tratados como esclavos [EG].
- **En pantalla:** 01, 02, 03; clips XdYkyHQy4yI, IOUg9QJjUF0, 0exgahfq0iE, fBR5XJMPnXM.
- **ESCUCHAR:** S1 (XdYkyHQy4yI 143,8–161,5), S4 (0exgahfq0iE 798,9–815,5), S7 (fBR5XJMPnXM 576,7–587,0).
- **Remate:** la diosa encadenó a alguien para fabricar su propia muerte… y la de sus hijos.

**Respaldo (por si un puesto cae):** C8 eco del Dormitorio («leal perro de la Orden Dorada… rompámonos los dos») · C6 «Malicia de Márika» · C7 Godwyn en las raíces (guiño a @JohnMaldonado-f8g9i). Si se exigen 5 puestos 100 % vírgenes, NO salen: C3, C4 y C5 tienen roce parcial con Messmer/Maliketh (se dice en una frase y se sigue). Zampaheces NO hace falta.

## 7. Datos falsos comunes que NO hay que decir
- «La Bendición de Márika la llevan los Centinelas porque se la dio a ellos»: el texto dice que la creó para Messmer y que fue la única → la contradicción es pregunta, no dato.
- «Ansbach dice que Márika nació en la Puerta»: NO la nombra.
- «La Runa del Señor de la Noche dice que Márika cometió el pecado»: dice «el pecado del Árbol Áureo».
- «Bandai confirmó que Márika escondió el Reino de las Sombras por sus pecados»: NO VERIFICADO aquí.
- «Márika maldijo a Maliketh con el hambre eterna / lo engañó para encerrarlo en Farum» (@CaluSeet, 1-dic): sin texto. Lo único confirmado: «Aun así, ella lo traicionó» (ya contado).
- «Márika condenó a los cornamentados bajo Leyndell» (@XxfergusxX4694, 22-nov): sin texto; bajo Leyndell están los augurios.
- «Los bastardos son esclavos por orden de Márika»: el texto culpa al contacto con el crisol, no a ella.
- «Márida» / «Terrárbol» como texto oficial LatAm: solo lo dice [ES-wiki] + un comentario.
- «Hewg dice en español…»: no tenemos el texto es-ES/LatAm de sus diálogos.

## 8. Pendientes para la sesión de guion
1. Whisper sobre S1, S4, S7, S8, S9, S11, S12 para segundos exactos (hoy ±1 s por [AC]); escuchar que no haya voz encima (Lore Turtle, NeoJetty, Ape Knight).
2. Cuadro de la **Puerta de la Divinidad** en `-7P1VNhon6E` 84112–84199 y del talismán en el tronco con la Matriarca (no capturados).
3. Medir en `sombras_rejilla.jpg` Aldea del Chamán, Fortaleza sombría, Belurat y Fuerte de la reprimenda (hoy a ojo), y el Gran Ascensor de Dectus en `mundo_rejilla.jpg`.
4. Nombre es-ES del gesto «O Mother» (no está en [EG]).
5. Si se quiere usar la página oficial de Bandai Namco (eventos SotE), abrirla y citarla; si no, no.
6. Nox «MarikaLineage»: verificar o descartar.
7. `fab.py yt repetidos er_marika_atrocidades` antes de `voz` (R46).

## Comentarios útiles (≤ 10 días antes del 1-dic-2026; `canales/comentarios/runa_caida.json`)

| Fecha | id | Usuario | Texto (resumen literal) | Uso |
|---|---|---|---|---|
| 1-dic | UgzdZd9a5mn4sCN2h-B4AaABAg | @mandraque7 | «…también creo q tienes pendiente atrocidades de Marika» | agradecimiento en el gancho: «pendiente saldado» |
| 30-nov | UgzUY_9QkcEEoVR_gLF4AaABAg | @kaelisaac6114 (1 like) | «la noche de los puñales negros se escucha raro aquí JAJAJA» | respuesta: Cuchillos Negros en la voz + tarjeta es-ES |
| 23-nov | UgyB1EoWLW8OFtGeOMh4AaABAg | @EdgarFelipe-d9y | «en la traducción latina no es árbol aureo es terrarbol no es marika es marida» | agradecer y poner una vez «Márida / Terrárbol en Latinoamérica» ([ES-wiki] lo confirma) |
| 30-nov · 26-nov · 26-nov · 23-nov | UgwTIGHnawkiPRQTRmt4AaABAg · UgzeRAxr9_U2nDy-NZB4AaABAg · UgzTW_ZtGf6XJ8AQklp4AaABAg · UgxOAqHl1nI8796CbEd4AaABAg | @JohnMaldonado-f8g9i | «DIA 9 ESPERANDO A GODWYN!…» / «Cuando tendremos a GODWYN!!!!????» | burla cariñosa: Godwyn sale en el video… muerto (C7) |
| 1-dic | UgwJLq5OA-jZGLjA9yl4AaABAg | @CaluSeet | «fue maldito por marika con el hambre eterna y Marika lo engañó para que quede atrapado en farum» | corrección con burla: no hay texto (§7) |
| 27-nov | UgwwjFPc4sr_O7YYnGt4AaABAg | @zoharysakiyamablue471 | «los malditos cornamentados hicieron cosas muy horribles a las mujeres del pueblo natal de Márika» | apoyo del n.º 2/3 (chamanas en tinajas = contexto) |
| 22-nov | UgwJSlXBno3eEYwuI_x4AaABAg | @XxfergusxX4694 (1 like) | «…marika le pidió a messmer exterminarlos, para luego condenarlos bajo leyndell» | mitad bien (la purga), mitad sin texto (§7) |
| 30-nov | Ugyr7JbMMCBInPnAmzJ4AaABAg | @isaackbradleyfreegamer3168 | reto: «las atrocidades de la reina de los ojos velados» | opcional |
| 1-dic · 26-nov · 24-nov · 23-nov | UgzdZd9a5mn4sCN2h-B4AaABAg … | @Rafael-jg5lb, @Arian26-d5y, @az097760, @barialfx | piden Zampaheces | anunciar Zampaheces como siguiente (cierre) |

Ya señalados en `ESTADO.md` (no repetir trabajo): @CharlieMaan «IA slop». Pasar `fab.py yt repetidos` (R46): ningún comentario de esta tabla se comprobó contra los ya usados.
