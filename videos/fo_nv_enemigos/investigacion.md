# Investigación — «15 ENEMIGOS ocultos de New Vegas que casi nadie vio» (Radio Yermo)
Fecha: 10-dic-2026 · Alcance: New Vegas base + Dead Money, Honest Hearts, Old World Blues, Lonesome Road (GRA no añade criaturas). Sin mods.

## Método y avisos
- Datos: wikitexto de Fallout Wiki (fallout.fandom.com, por su API; las cifras salen de las tablas «Stats creature FNV» = datos del GECK) y nombres en español de Nukapedia ES (fallout.fandom.com/es). Nukapedia ES usa la traducción oficial, pero **no se cotejó con los archivos del juego**: donde la propia Nukapedia se contradice, se dice.
  - Ojo: Nukapedia ES llama al radscorpion de NV **«Mutascorpius»** (la página «Mutascorpio (Fallout: New Vegas)» redirige ahí); el video anterior dijo «mutascorpio» (nombre de la página de FO3). Para el night stalker la lista general dice «Nocturno legendario» y la página de la criatura «Acechador Nocturno Legendario».
- Clips: buscados con yt-dlp; cada segundo marcado en **negrita** se comprobó sacando el cuadro real con ffmpeg sobre la URL del video (sin bajarlo). Donde dice «capítulo», es solo el inicio del capítulo. Voz/caras/marca de agua: NO comprobado en audio; los canales Twothless, Ray Dhimitri y Charred publican peleas cortas sin comentarista según título/descr., pero confírmalo al bajar.
- **Ya usados en `fo_enemigos_ocultos` (NO repetir), confirmado en su guion.py:** cazador legendario (Silver Peak Mine = el *Cazador*, la avispa, no el night stalker), Stripe, Gabe (ciberperro de Borous), sanguinario legendario (Dead Wind Cavern), Rawr, tochomosca legendaria. Por eso el **acechador nocturno legendario** sí está libre.
- Dead Money no tiene ningún enemigo único escondido que pase el filtro (sus únicos —Dog/God, fantasmas— son de la historia); se deja fuera.

---

## 15 — Rey acechador del lago (Lakelurk king) · lakelurk, base
- **ES:** «Rey acechador del lago» (Nukapedia ES, lista de criaturas). EN: Lakelurk king.
- **Dónde:** Camp Guardian caves (cuevas de Camp Guardian), en Guardian Peak, noreste del mapa junto al lago Mead; sala grande con varios nidos de huevos. Celdas: `CampGuardianCaves`, `CampGuardianCaves2`. Ojo: no confundir con «Camp Guardian cave» (singular), la de las ratas.
- **Filtro:** está al fondo de una cueva lateral de un sitio sin misión principal; casi nadie la recorre entera.
- **Datos:** nivel 18 · 300 PV · cuerpo a cuerpo 70 de daño · suelta 10 % carne de acechador del lago · ID 00145eda. Rareza: al matarlo, los demás acechadores de la cueva entran en frenesí y se atacan entre ellos.
- **Fuente:** https://fallout.fandom.com/wiki/Lakelurk#Lakelurk_king · https://fallout.fandom.com/wiki/Camp_Guardian_caves
- **Clips:** https://www.youtube.com/watch?v=bAzYOZTieRI **@180** («Fallout: New Vegas - Lakelurk King!», 265 s, Wallace William; cuadro real: VATS apuntando al rey; @105 un acechador de cerca; @210 su cadáver con el letrero «Lakelurk King»; hay HUD y VATS, sin cara) · alternativa https://www.youtube.com/watch?v=1k7SUmsfDxU (HITMARX, 690 s).
- **Imagen:** https://fallout.fandom.com/wiki/Special:FilePath/Lakelurk_king.png

## 14 — La Supervisora del Refugio 34 (Overseer) · necrófago salvaje único, base
- **ES:** «Supervisora» (Nukapedia ES; nota de la wiki: así sale en el GECK). EN: Overseer (en inglés el juego solo dice «Overseer»).
- **Dónde:** Refugio 34 (Vault 34), al suroeste de la Base Nellis y al este de las granjas de la RNC; despacho del supervisor, sobre una plataforma con dos torretas Vault-Tec debajo. Celdas `Vault34`, `Vault34a/b/c`.
- **Filtro:** el Refugio 34 es opcional y está inundado de radiación; el despacho es lo último del recorrido.
- **Datos:** nivel 12 · **900 PV, el necrófago con más vida de todo el Mojave** · cuerpo a cuerpo 100 · explosión de aura 15 de daño + 5 rad/s durante 3 s · se cura con la radiación (+1 PV por cada 10 rad) · color naranja, mezcla de resplandeciente y segador · ID 00132541.
- **Fuente:** https://fallout.fandom.com/wiki/Feral_ghoul_(Fallout:_New_Vegas)#Overseer
- **Clips:** https://www.youtube.com/watch?v=qyAXDCMgOnM **@45** («OVERSEER Vault 34 Boss Fight (VERY HARD)», 87 s, Twothless; cuadro real: la Supervisora naranja brillante de frente; @60 otra vez de cuerpo entero) · alt. https://www.youtube.com/watch?v=6wy7UjpeYrw (93 s).
- **Imagen:** https://fallout.fandom.com/wiki/Special:FilePath/Vault_34_Overseer.png

## 13 — Geco de fuego legendario (Legendary fire gecko) · base
- **ES:** «Geco de fuego legendario» (Nukapedia ES). EN: Legendary fire gecko.
- **Dónde:** Fire Root Cavern (caverna Fire Root): entrada norte al sureste de la mina de oro Searchlight East y al suroeste del campamento de buscadores de Smith Mesa; la entrada sur conecta con el cráter Cottonwood. Celdas `SLCavernFireRoot` / `SLCavernFireRootINT`.
- **Filtro:** uno de los 5 legendarios del juego, en una cueva sin misión al sur del mapa.
- **Datos:** nivel 25 · 385 PV · mordisco 115 de daño · aliento de fuego 23 · ~el doble de tamaño que un geco de fuego · suelta 80 % piel de geco de fuego + carne de geco · ID 00167efd. En la misma cueva está el Gnomo Malvado (huevo de pascua).
- **Fuente:** https://fallout.fandom.com/wiki/Gecko_(Fallout:_New_Vegas)#Legendary_fire_gecko · https://fallout.fandom.com/wiki/Fire_Root_Cavern
- **Clips:** https://www.youtube.com/watch?v=kCjd_CTybcM **@42** («LEGENDARY FIRE GECKO Boss Fight (LOCATION)», 68 s, Twothless; cuadro real: VATS con el letrero «Legendary Fire Gecko»; @12 escupiendo fuego; @66 su cadáver) · alt. https://www.youtube.com/watch?v=bCvGYizEknI (97 s).
- **Imagen:** https://fallout.fandom.com/wiki/Special:FilePath/LegendaryFireGecko.png

## 12 — Roedores de tamaño poco corriente (Rodents of unusual size) · rata gigante, Yermo Salvaje
- **ES:** «Roedor de tamaño poco corriente» (Nukapedia ES, lista de criaturas); la página «Yermo salvaje» de Nukapedia los llama «R.D.T.I. (roedores de tamaño inusual)» → las dos fuentes difieren. EN: Rodent of unusual size.
- **Dónde:** cueva Broc Flower (al este del campamento de asalto de la Legión y al suroeste del campamento de buscadores Snyder), alcantarillas de New Vegas y a veces Refugio 11.
- **Condición:** SOLO con el rasgo **Yermo Salvaje** (Wild Wasteland). Sin él, ratas normales. Lady Jane, con el rasgo, dice «But what about the R.O.U.S.'s?» (sin él dice «bichos asquerosos»).
- **Datos:** nivel 12 · 125 PV · mordisco 50 · 1,5-2 veces más grandes que una rata gigante · ID 00162b3d. Referencia a *La princesa prometida*. (No confundir con el «roedor inusualmente grande»: solo existen 2, en las alcantarillas centro-este junto a «Sweet» Jill, nivel 6, 70 PV, sin rasgo.)
- **Fuente:** https://fallout.fandom.com/wiki/Giant_rat_(Fallout:_New_Vegas)#Rodent_of_unusual_size · https://fallout.fandom.com/wiki/Wild_Wasteland
- **Clips:** https://www.youtube.com/watch?v=c4Qcjfp1gFc **@0** («Killing Rodents Of Unusual Size», 131 s; cuadro real: VATS con «Rodent of Unusual Size»; @30 la rata de cerca) — ⚠ GRABADO CON EL CELULAR A UNA TELE (imagen torcida y borrosa): solo como último recurso.
- **Imagen:** https://fallout.fandom.com/wiki/Special:FilePath/Giant_rat.png (genérica de rata gigante; la wiki no tiene foto propia)

## 11 — Hormiga gigante reina (Giant/Fire ant queen) · base
- **ES:** «Hormiga gigante reina» (Nukapedia ES). EN: Giant ant queen = Fire ant queen (la wiki inglesa la lista en dos páginas, pero es el mismo ID 0015e908).
- **Dónde:** Ant mound (hormiguero), al sur de las oficinas de Allied Technologies y del campamento McCarran, al noroeste de la sede de REPCONN. Exterior = granja en ruinas, celda `Wilderness (-3,11)`; interior `SouthVegasAntMound`.
- **Filtro:** solo hay UNA en todo el juego, bajo tierra, a 5 minutos de la Franja… y casi nadie entra.
- **Datos:** «la criatura más grande del Mojave» (wiki) · nivel 17 · 450 PV · mordisco 55 · aliento de fuego 8 + 2 de fuego durante 5 s · suelta 20 % huevo de hormiga y 8 % feromonas de hormiga reina. Nukapedia ES: tiene menos PV que la reina de Fallout 3.
- **Fuente:** https://fallout.fandom.com/wiki/Giant_ant_(Fallout:_New_Vegas)#Giant_ant_queen · https://fallout.fandom.com/wiki/Ant_mound
- **Clips:** https://www.youtube.com/watch?v=BCxTOwnI5_k **@150** (Ray Dhimitri, «Ant Mount (Giant Ant Queen) (VERY HARD)», 161 s; cuadro real: hormiga enorme de cerca a 150-160 s, viva: confirmar en el cuadro que es la reina) · https://www.youtube.com/watch?v=QlmjBQjj7Qo **@70** (Twothless, 72 s; cuadro real: su abdomen gigante con «Search Giant Ant Queen»; viva solo a oscuras de 20 a 35 s).
- **Imagen:** https://fallout.fandom.com/wiki/Special:FilePath/Giant_ant_queen.png

## 10 — Espécimen 73 · cazador único, Old World Blues
- **ES:** «Espécimen 73» (Nukapedia ES). EN: Specimen 73.
- **Dónde:** Big MT, laboratorio de empalme de ADN Pepsinae Z-14 (al nor-noroeste del túnel este de Big MT, al sur de la planta de desmontaje de securitrones), detrás de las puertas dobles del fondo. Celdas `NVDLC03SLCazador(INT)`.
- **Filtro:** laboratorio opcional; y tiene MÁS vida que el cazador legendario que ya contamos.
- **Datos:** nivel 50 · **675 PV** (el legendario: 400) · 70 de daño + veneno 8/s durante 30 s · más rápido · guarda la **Mejora de autodoc: implante M-5** · suelta el «oscilador triradial de valencia atómica» y 2 glándulas de veneno · ID DLC 01445d.
- **Fuente:** https://fallout.fandom.com/wiki/Cazador#Specimen_73 · https://fallout.fandom.com/wiki/Z-14_Pepsinae_DNA_splicing_lab
- **Clips:** https://www.youtube.com/watch?v=WvQ6eGsrCHU **@30** («"Specimen 73" Unique Cazador (VERY HARD)», 92 s, Twothless; cuadro real: el cazador enorme con alas naranjas en VATS y el nombre «Specimen 73»; @35 atacando) · https://www.youtube.com/watch?v=OTWHA0o9Ktg @666 (capítulo «Specimen 73», That Vault Guy).
- **Imagen:** https://fallout.fandom.com/wiki/Special:FilePath/Cazador.png (genérica; la ficha no tiene foto propia)

## 9 — Reina excarvadora (Tunneler queen) · Lonesome Road
- **ES:** «Reina excarvadora» (Nukapedia ES). EN: Tunneler queen.
- **Dónde:** La Fractura (The Divide), Cueva del Abaddon (Cave of the Abaddon), al noroeste del tejado de la torre Sunstone. Celdas `NVDLC04DivideCave`, `NVDLC04DivideCaveBldg`.
- **Filtro:** solo hay una, en una cueva lateral de un DLC que mucha gente no terminó.
- **Datos:** nivel 45 · 475 PV («solo 25 menos que un sanguinario») · **175 de daño por golpe** («suficiente para matar incluso a un sanguinario») · suelta piel de excarvador · ID DLC 0086dc.
- **Fuente:** https://fallout.fandom.com/wiki/Tunneler#Tunneler_queen · https://fallout.fandom.com/wiki/Cave_of_the_Abaddon
- **Clips:** https://www.youtube.com/watch?v=QsYA3yFqwjs **@54** («TUNNELLER QUEEN Boss Fight (VERY HARD)», 75 s, Twothless; cuadro real: aviso «Tunneler Queen Right Arm Crippled» y @60 disparándole; cueva muy oscura, la reina se distingue poco: mirar antes de usar).
- **Imagen:** https://fallout.fandom.com/wiki/Special:FilePath/Tunneler.png (genérica)

## 8 — Acechador nocturno legendario (Legendary night stalker) · base
- **ES:** «Acechador Nocturno Legendario» (página de Nukapedia ES) / «Nocturno legendario» (lista de Nukapedia ES): difieren. EN: Legendary night stalker.
- **Dónde:** Bloodborne Cave, al este del refugio de la Hermandad del Acero y al noroeste de Bitter Springs, entre rocas rojas. Está en la sala del fondo, junto a una hoguera con una llave que abre una reja «Muy difícil». Celdas `SLSulfurCave01(INT)`.
- **Filtro:** uno de los 5 legendarios; cueva sin misión al norte del mapa.
- **Datos:** nivel 15 · 250 PV (el legendario con MENOS vida) · mordisco 100 · veneno 5/s y −2 RES durante 60 s · **el único legendario que puede ser amistoso** (con el beneficio Amigo de los animales) · del tamaño de un muflón · ID 00167efe.
- **Fuente:** https://fallout.fandom.com/wiki/Night_stalker#Legendary_night_stalker · https://fallout.fandom.com/wiki/Bloodborne_Cave
- **Clips:** https://www.youtube.com/watch?v=vEaKpRzBnCk **@16** (ConvolutedGaming, «Legendary Night Stalker», 59 s; cuadro real: VATS sobre el bicho con «Legendary Night Stalker: Head»; @28 de frente; HUD en color azul = opción de color del propio juego, comprobar que no sea mod) · https://www.youtube.com/watch?v=daW4y-Lb4jI **@25** (Twothless, 70 s; aviso «Legendary Night Stalker Left Legs Crippled», pero el bicho se ve poco; @55 su cadáver).
- **Imagen:** https://fallout.fandom.com/wiki/Special:FilePath/LegendaryNightstalker.png

## 7 — Mutascorpius reina (Radscorpion queen) — EL NIDO GIGANTE (comentario) · base
- **ES:** «Mutascorpius reina» (Nukapedia ES). EN: Radscorpion queen.
- **Dónde:** (1) **Scorpion burrow** (madriguera de escorpiones), lugar SIN marcador al sur de la parada de la carretera de Nipton, en el lecho seco; marcador más cercano: Crescent Canyon west. Celda `SLscorpionBurrowINT`. La reina está en una caverna grande con otros mutascorpius. (2) Dentro del parque de bomberos de Searchlight, solo durante la misión «Wheel of Fortune», al recibir la llave.
- **Filtro:** «solo se conocen dos en todo el Mojave»; la madriguera no aparece en el Pip-Boy.
- **Datos:** «más grande que un Corvega» (wiki) · nivel 9 · 200 PV · umbral de daño 18 · picadura 60 + 8/s durante 10 s · suelta 100 % glándula de veneno · IDs 0013fe86 y 001532fe.
- **Fuente:** https://fallout.fandom.com/wiki/Radscorpion_(Fallout:_New_Vegas)#Radscorpion_queen · https://fallout.fandom.com/wiki/Scorpion_burrow
- **Clips:** https://www.youtube.com/watch?v=nOp9hPARgbY **@240** (Ray Dhimitri, «Radscorpion Queen - LOCATION #1», 368 s; cuadro real: Pip-Boy con «Scorpion Burrow» en el mapa = la ubicación) y **@330** (aviso «Radscorpion Queen Left Claw Crippled» dentro de la madriguera; cueva oscura) · https://www.youtube.com/watch?v=PK_BQgftTXU **@232** (Samdinavian, 311 s; la pelea con «Radscorpion Queen» en la barra; @268 su cuerpo de cerca; ⚠ es la del parque de bomberos de Searchlight, no la madriguera, y lleva HUD azul).
- **Imagen:** https://fallout.fandom.com/wiki/Special:FilePath/Giant_radscorpion.png (la wiki usa la del mutascorpius gigante)

## 6 — Ironbelly · Señor Agallas único, Old World Blues
- **ES:** «Ironbelly» — ES sin confirmar (Nukapedia ES no tiene página).
- **Dónde:** Big MT, estación meteorológica X-17 (entre la obra en construcción al oeste y el transmisor de Signal Hills al sureste, noroeste de Big MT). Celdas `NVDLC03SLWeatherStation(INT)`.
- **Filtro:** edificio opcional; un Señor Agallas con nombre que nadie te anuncia.
- **Datos:** nivel 50 · 675 PV · umbral de daño 25 · lanzallamas + pistola de plasma · **el único enemigo del juego que suelta seguro el raro «hacha arrojadiza de inversión protónica» (×5)**.
- **Fuente:** https://fallout.fandom.com/wiki/Ironbelly
- **Clips:** https://www.youtube.com/watch?v=CXQvSCj_hiM **@45** («"Iron Belly" Unique Mr Gutsy (VERY HARD)», 116 s, Twothless; cuadro real: el Señor Agallas en el almacén con aviso de miembro lisiado; @40 explotando) · https://www.youtube.com/watch?v=OTWHA0o9Ktg @189 (inicio del capítulo «Ironbelly», sin cuadro comprobado).
- **Imagen:** https://fallout.fandom.com/wiki/Special:FilePath/Ironbelly.jpg

## 5 — Arnés de lesiones maestro del Y-17 (el señor Harris) · Old World Blues
- **ES:** «Arnés de lesiones maestro del Y-17» (Nukapedia ES). EN: Y-17 master trauma harness («Mr. Harris»).
- **Dónde:** Big MT, centro de investigación X-12, al oeste del Think Tank; los pisos de abajo solo se abren con el emisor sónico mejorado del X-8. Celdas `NVDLC03SLX12(INT)`.
- **Filtro:** pide una mejora previa para entrar; es un cadáver de antes de la guerra que sigue caminando.
- **Datos:** nivel 50 · 261 PV · umbral de daño 20 · lleva la **pistola ciberperro K9000** (dispara ladridos) · historia: Harris **se atragantó con una semilla de calabaza silvestre**, el arnés tomó el control y atacó a sus compañeros; el que traía la K9000 para detenerlo se resbaló y la soltó.
- **Fuente:** https://fallout.fandom.com/wiki/Y-17_master_trauma_harness · Nukapedia ES: https://fallout.fandom.com/es/wiki/Arnés_de_lesiones_maestro_del_Y-17
- **Clips:** https://www.youtube.com/watch?v=OTWHA0o9Ktg **@1017** (That Vault Guy; cuadro real: el arnés de cerca con su nombre en rojo, de 1013 a 1021 s; el capítulo empieza en 988 con un rótulo negro propio del canal) · https://www.youtube.com/watch?v=1UVHys7-874 @77 (capítulo, Nyxus Gaming: probablemente con voz).
- **Imagen:** https://fallout.fandom.com/wiki/Special:FilePath/Y-17_master_trauma_harness.jpg

## 4 — Las atracadoras de Maud (Maud's Muggers) · pandilla de abuelitas, Yermo Salvaje
- **ES:** «Las atracadoras de Maud» (Nukapedia ES, página Yermo salvaje: «La rencorosa Ruth», «El malvado Maude» [sic], «La colérica Ida»); el enlace entre idiomas dice «Atracadoras de Maude» → difieren. EN: Maud's Muggers (Malefic Maud, Rancorous Ruth, Irate Ida).
- **Dónde:** Freeside, a la salida de Cerulean Robotics (normalmente tras reclutar a Fisto en «Wang Dang Atomic Tango»).
- **Condición:** SOLO con **Yermo Salvaje** y solo la primera vez que sales de Cerulean Robotics.
- **Datos:** 3 abuelas con vestidos rosas de primavera y **rodillos de amasar** o navajas · llevan chapas de atracos anteriores · existe una 4.ª en los archivos, «Catty Clara», recortada · los borrachos de Freeside avisan de ellas solo con el rasgo · referencia al sketch «Hell's Grannies» de Monty Python.
- **Fuente:** https://fallout.fandom.com/wiki/Maud%27s_Muggers · https://fallout.fandom.com/wiki/Wild_Wasteland
- **Clips:** https://www.youtube.com/watch?v=WsLYQZrz_dE **@12** (46 s; cuadro real: Malefic Maud de cerca; @20 una abuela corriendo con el rodillo; ⚠ el canal quemó SUBTÍTULOS propios en inglés en todo el clip: usar recortado o buscar otro) · https://www.youtube.com/watch?v=lx6gUOlYsEs (43 s) · https://www.youtube.com/watch?v=FbMyjnNB8Tg (89 s).
- **Imagen:** https://fallout.fandom.com/wiki/Special:FilePath/Mauds_Muggers.jpg

## 3 — El fantasma de Ella (Ghost of She) — EL YAO GUAI EN LLAMAS (comentario) · Honest Hearts
- **ES:** «El fantasma de Ella» (Nukapedia ES). EN: Ghost of She.
- **Dónde:** Cañón Zion, Ghost Den (guarida del fantasma), al oeste del campamento de guardia de los moradores del Refugio 22 y al nor-noreste del campamento Sorrows Fork. Celda `Wilderness (3,4)`.
- **Condición:** solo en la misión secundaria «Rite of Passage» (Rito de iniciación) de Waking Cloud / White Bird, tras beber el té de datura sagrada.
- **Datos:** nivel 35 · 550 PV · resistencia a veneno 25 · cuerpo en llamas · al recibir daño **se divide en varias copias** · **Josh Sawyer** (director): «La datura es una droga tremenda» y «El oso es real, pero todo lo que ves del oso puede que no» → las llamas y los clones son una alucinación · leyenda: una niña de los Sorrows murió en su cueva antes de su día del nombre, y la tribu cree que niña y oso son uno. ID DLC 0094ba. Premio de la misión (según la descripción del clip): el guantelete único «She's Embrace» — sin cotejar con la wiki.
- **Fuente:** https://fallout.fandom.com/wiki/Ghost_of_She · Sawyer (formspring, archivado): http://web.archive.org/web/20130209011941/formspring.me/JESawyer/q/198145642315408652 y …/198454329089234693
- **Clips:** https://www.youtube.com/watch?v=EsS-lLRnqy8 **@231** (Charred, «Rite Of Passage (Ghost Of She bossfight)», 337 s; cuadro real: el oso envuelto en llamas a 231 s; llamas en pantalla de 231 a ~253 s; capítulo «Entering the lair» @217) · https://www.youtube.com/watch?v=moNrLQpE15g (Twothless, 259 s).
- **Imagen:** https://fallout.fandom.com/wiki/Special:FilePath/GhostofShe.jpg

## 2 — Coronel Royez convertido en hombre marcado · Lonesome Road (final con misiles)
- **ES:** «Royez» / «coronel Royez» (Nukapedia ES); su armadura: «Servoarmadura Sierra Abrasada». EN: Colonel Royez.
- **Dónde:** Long 15 (el tramo de la carretera 15 de la RNC), por la «Gate to Long 15»; entre los restos de **tres vertibirds** estrellados. Celdas `NVDLC04NukeNCREntrance/Impact/PointOfImpact`.
- **Condición:** SOLO si al final de Lonesome Road lanzas los misiles de Ulises contra la RNC. Él y su unidad se vuelven hombres marcados.
- **Datos:** nivel 50 · **790 PV** · umbral de daño 24 · fatiga 1200 · lleva la **servoarmadura Sierra Abrasada** (con cabeza de oso disecada) y un **lanzaplasma** · se regenera con la radiación del cráter.
- **Fuente:** https://fallout.fandom.com/wiki/Royez · https://fallout.fandom.com/wiki/Long_15
- **Clips:** https://www.youtube.com/watch?v=jYYw8I0OZkE **@86** («COLONEL ROYEZ (Long 15) Boss Fight», 162 s, Twothless; cuadro real: VATS sobre «Colonel Royez»; @37-58 el tiroteo en el cráter) · https://www.youtube.com/watch?v=WKEoQpGoZRI (Ray Dhimitri, 697 s).
- **Imagen:** https://fallout.fandom.com/wiki/Special:FilePath/Royez.png

## 1 — Los alienígenas del Mojave (y su capitán) · Yermo Salvaje
- **ES:** «Alienígena» (Nukapedia ES; «bláster alienígena» en la página Yermo salvaje). EN: Alien / Alien captain.
- **Dónde:** al norte de la granja Horowitz y al este del rancho Brooks tumbleweed, en una colina; el lugar es el «Mercenary camp» (sin marcador). Celda `Wilderness (-11,34)`. Un platillo estrellado igual a la nave de «Mothership Zeta».
- **Condición:** SOLO con **Yermo Salvaje**. Sin el rasgo, ahí hay 4 mercenarios y uno lleva el rifle Gauss único **YCS/186**: no puedes tener las dos cosas.
- **Datos:** 3 alienígenas: 2 de nivel 15 y 250 PV con rifle láser de triple haz; el **capitán**, nivel 20 y 400 PV, lleva el **bláster alienígena** y más de 100 células de energía alienígenas, **pero no lo usa**: pelea con pistola láser. Son los únicos aliens de NV, sin voz ni sonido de pasos; si matas al capitán sin que lo vean, los otros dos se quedan mirándote en silencio. IDs 001690ac y 001690e9.
- **Fuente:** https://fallout.fandom.com/wiki/Alien_(Fallout:_New_Vegas) · https://fallout.fandom.com/wiki/Wild_Wasteland · https://fallout.fandom.com/wiki/Mercenary_camp
- **Clips:** https://www.youtube.com/watch?v=HbTBlnw9Uus **@96** («Killing aliens (wild wasteland perk encounter)», 190 s; cuadro real: dos alienígenas en VATS, «Alien Captain Head»; @48 el capitán solo en VATS; @108 rayos láser rojos; mucho Pip-Boy entre medias) · https://www.youtube.com/watch?v=ENYWyTEaTSU («Wild Wasteland Aliens Up-Close ALIVE», 122 s).
- **Imagen:** https://fallout.fandom.com/wiki/Special:FilePath/Alien.png

---

## Reservas (16-20)

### R16 — Gaius Magnus · centurión marcado, Lonesome Road (final con misiles)
- **ES:** «Gaius Magnus» (Nukapedia ES). **Dónde:** Dry Wells (territorio de la Legión). Celdas `NVDLC04NukeLegion01/02`. **Condición:** solo si lanzas los misiles contra la Legión al final de LR (gemelo de Royez). **Datos:** nivel 50 · 545 PV · umbral de daño 27 · **armadura de la Tribu 87** (única) y casco de centurión · minigun y machete · suelta denarios y un áureo. Nombre = Cayo Julio César + Cneo Pompeyo Magno (Nukapedia ES).
- **Fuente:** https://fallout.fandom.com/wiki/Gaius_Magnus · **Clip:** https://www.youtube.com/watch?v=9qcLx2p7K5U **@92** (Twothless, 174 s; cuadro real: el centurión con armadura en el cráter de Dry Wells, nombre al pie; @20-56 el tiroteo) · versus con Royez: https://www.youtube.com/watch?v=HgJC5BPeppY (Twothless). **Imagen:** https://fallout.fandom.com/wiki/Special:FilePath/Gaius_Magnus.jpg
- Idea: fusionarlo con el puesto 2 («los dos enemigos que solo existen si tiras la bomba»).

### R17 — Shadis · acechador nocturno único, OWB
- **ES:** «Shadis» (Nukapedia ES). **Dónde:** laboratorio de conservación de ADN Crotalus Z-9, Big MT. **Datos:** nivel 50 · 675 PV · 70 de daño · suelta 2 «Nightstalker squeezin's» · puede detectarte nada más entrar aunque tengas Sigilo 100; con Amigo de los animales no ataca, solo guarda su nido. ID DLC 014459.
- **Fuente:** https://fallout.fandom.com/wiki/Shadis · **Clips:** https://www.youtube.com/watch?v=xjHJltWh_ic **@32** (Twothless, 46 s; cuadro real: Shadis de cerca contra el jugador; @8 en VATS) · https://www.youtube.com/watch?v=OTWHA0o9Ktg @488 (capítulo). **Imagen:** https://fallout.fandom.com/wiki/Special:FilePath/Shadis.jpg

### R18 — Paciente cero (Patient Zero) · portador de esporas único, OWB
- **ES:** «Paciente cero» (Nukapedia ES). **Dónde:** jardín botánico X-22, Big MT. **Datos:** nivel 50 · 300 PV · el primer humano infectado por el hongo *B. mordicana* (el que luego arrasó el Refugio 22); los científicos lo dieron por fallido y cuando volvieron el cuerpo ya no estaba. ID DLC 014454.
- **Fuente:** https://fallout.fandom.com/wiki/Patient_Zero · **Clips:** https://www.youtube.com/watch?v=OTWHA0o9Ktg **@432** (cuadro real: el portador de esporas con «Patient Zero Right Leg Crippled»; @424 rótulo del juego «X-22 Botanical Garden») · https://www.youtube.com/watch?v=DUkWSdJ0PZc (179 s). **Imagen:** https://fallout.fandom.com/wiki/Special:FilePath/Patient_Zero.jpg

### R19 — Sujeto de ensayo 1 (Test subject 1) · lobotomita jefe, OWB
- **ES:** «Sujeto de ensayo 1» (Nukapedia ES). **Dónde:** The Cuckoo's Nest, Big MT. **Datos:** nivel 50 fijo · 261 PV · umbral de daño 4→9 · habilidades Armas cuerpo a cuerpo, Armas de fuego y Sigilo a 100 · editor ID `NVDLC03LobotomiteBoss`.
- **Fuente:** https://fallout.fandom.com/wiki/Test_subject_1 · **Clips:** https://www.youtube.com/watch?v=S85hLLnKG78 **@104** (Twothless, 173 s; cuadro real: VATS sobre un lobotomita en el Cuckoo's Nest; @152 cadáver con «Search Test Subject 1»; muy oscuro) · https://www.youtube.com/watch?v=OTWHA0o9Ktg @858 (capítulo). **Imagen:** https://fallout.fandom.com/wiki/Special:FilePath/Test_Subject_1.jpg

### R20 — RY-589 Ultimo bot · robot centinela único, OWB
- **ES:** ES sin confirmar (sin página en Nukapedia ES). **Dónde:** exterior de la plataforma de artillería X-7a «Left Field», Big MT. **Datos:** nivel 50 · 675 PV · umbral de daño 18 · arma LAER · puede soltar más botín que cualquier otro robot: 2 baterías de fisión, 8 módulos de sensor, 8 de chatarra metálica, 3 de chatarra electrónica.
- **Fuente:** https://fallout.fandom.com/wiki/RY-589_Ultimo_bot · **Clips:** https://www.youtube.com/watch?v=OTWHA0o9Ktg **@472** (cuadro real: el robot centinela en VATS en Left Field; @456 de lejos en la explanada) · https://www.youtube.com/watch?v=hSjywmLsQbM (ToughGamingGuy, 1143 s). **Imagen:** https://fallout.fandom.com/wiki/Special:FilePath/RY589_ultimo_bot.jpg

---

## Tabla resumen
| # | Nombre ES (Nukapedia) | Lugar | Clip url@segundo (cuadro comprobado) | Fuente |
|---|---|---|---|---|
| 15 | Rey acechador del lago | Camp Guardian caves (Guardian Peak, lago Mead) | youtube.com/watch?v=bAzYOZTieRI @180 | fallout.fandom.com/wiki/Lakelurk#Lakelurk_king |
| 14 | Supervisora (Refugio 34) | Refugio 34, despacho del supervisor | youtube.com/watch?v=qyAXDCMgOnM @45 | fallout.fandom.com/wiki/Feral_ghoul_(Fallout:_New_Vegas)#Overseer |
| 13 | Geco de fuego legendario | Fire Root Cavern | youtube.com/watch?v=kCjd_CTybcM @42 | fallout.fandom.com/wiki/Gecko_(Fallout:_New_Vegas)#Legendary_fire_gecko |
| 12 | Roedor de tamaño poco corriente (Yermo Salvaje) | cueva Broc Flower / alcantarillas | youtube.com/watch?v=c4Qcjfp1gFc @0 (⚠ grabado de una tele) | fallout.fandom.com/wiki/Giant_rat_(Fallout:_New_Vegas)#Rodent_of_unusual_size |
| 11 | Hormiga gigante reina | Ant mound (sur de Camp McCarran) | youtube.com/watch?v=BCxTOwnI5_k @150 · QlmjBQjj7Qo @70 | fallout.fandom.com/wiki/Giant_ant_(Fallout:_New_Vegas)#Giant_ant_queen |
| 10 | Espécimen 73 | Big MT, lab. Pepsinae Z-14 | youtube.com/watch?v=WvQ6eGsrCHU @30 | fallout.fandom.com/wiki/Cazador#Specimen_73 |
| 9 | Reina excarvadora | La Fractura, Cueva del Abaddon | youtube.com/watch?v=QsYA3yFqwjs @54 | fallout.fandom.com/wiki/Tunneler#Tunneler_queen |
| 8 | Acechador nocturno legendario | Bloodborne Cave (NO de Bitter Springs) | youtube.com/watch?v=vEaKpRzBnCk @16 | fallout.fandom.com/wiki/Night_stalker#Legendary_night_stalker |
| 7 | Mutascorpius reina (nido) | Scorpion burrow, sin marcador, sur de Nipton Road pit stop | youtube.com/watch?v=nOp9hPARgbY @240 (mapa) / @330 | fallout.fandom.com/wiki/Radscorpion_(Fallout:_New_Vegas)#Radscorpion_queen |
| 6 | Ironbelly (ES sin confirmar) | Big MT, estación meteorológica X-17 | youtube.com/watch?v=CXQvSCj_hiM @45 | fallout.fandom.com/wiki/Ironbelly |
| 5 | Arnés de lesiones maestro del Y-17 | Big MT, centro de investigación X-12 | youtube.com/watch?v=OTWHA0o9Ktg @1017 | fallout.fandom.com/wiki/Y-17_master_trauma_harness |
| 4 | Las atracadoras de Maud (Yermo Salvaje) | Freeside, salida de Cerulean Robotics | youtube.com/watch?v=WsLYQZrz_dE @12 (⚠ subtítulos quemados) | fallout.fandom.com/wiki/Maud%27s_Muggers |
| 3 | El fantasma de Ella | Zion, Ghost Den («Rite of Passage») | youtube.com/watch?v=EsS-lLRnqy8 @231 | fallout.fandom.com/wiki/Ghost_of_She |
| 2 | Coronel Royez (hombre marcado) | Long 15, tras nuclear a la RNC | youtube.com/watch?v=jYYw8I0OZkE @86 | fallout.fandom.com/wiki/Royez |
| 1 | Alienígenas + capitán (Yermo Salvaje) | Mercenary camp, norte de la granja Horowitz | youtube.com/watch?v=HbTBlnw9Uus @96 | fallout.fandom.com/wiki/Alien_(Fallout:_New_Vegas) |
| R16 | Gaius Magnus | Dry Wells, tras nuclear a la Legión | youtube.com/watch?v=9qcLx2p7K5U @92 | fallout.fandom.com/wiki/Gaius_Magnus |
| R17 | Shadis | Big MT, lab. Crotalus Z-9 | youtube.com/watch?v=xjHJltWh_ic @32 | fallout.fandom.com/wiki/Shadis |
| R18 | Paciente cero | Big MT, jardín botánico X-22 | youtube.com/watch?v=OTWHA0o9Ktg @432 | fallout.fandom.com/wiki/Patient_Zero |
| R19 | Sujeto de ensayo 1 | Big MT, Cuckoo's Nest | youtube.com/watch?v=S85hLLnKG78 @104 | fallout.fandom.com/wiki/Test_subject_1 |
| R20 | RY-589 Ultimo bot (ES sin confirmar) | Big MT, X-7a «Left Field» | youtube.com/watch?v=OTWHA0o9Ktg @472 | fallout.fandom.com/wiki/RY-589_Ultimo_bot |

Todos los segundos de la tabla se comprobaron sacando el cuadro real del video (ffmpeg sobre la URL, sin bajar el video). Lo que NO se comprobó: si hay voz encima (audio no escuchado), y si los HUD azules de vEaKpRzBnCk/PK_BQgftTXU son la opción de color del juego o un mod. Canales que más se repiten: Twothless (8 clips) y That Vault Guy (3 cortes del mismo video): reparte o recorta para no depender de un solo creador (riesgo de «contenido reutilizado»).

## 3 ideas de GANCHO (primer minuto, todo mostrable)
1. **«Hay un coronel de la RNC con una cabeza de oso en la armadura… y solo existe si TÚ lanzas una bomba nuclear sobre California.»** Royez entre tres vertibirds caídos (clip jYYw8I0OZkE) + Gaius Magnus como espejo de la Legión. Es lo que casi nadie vio: hace falta terminar Lonesome Road Y elegir el final de los misiles.
2. **«Tres alienígenas aterrizaron en el Mojave. El capitán trae un bláster alienígena… y no sabe usarlo.»** Solo con Yermo Salvaje; sin el rasgo, en ese mismo cerro hay mercenarios con el rifle Gauss YCS/186: o uno o el otro.
3. **«Un oso en llamas que se multiplica. Y el director del juego admitió que no todo lo que ves es real.»** El fantasma de Ella + cita de Josh Sawyer («la datura es una droga tremenda»). Además conecta con el comentario del público → gancho de comunidad.

## Los 3 comentarios y cómo encajan
1. **El fantasma de Ella / «yao guai en llamas» (Honest Hearts)** → **puesto 3**. Dato de respuesta: es real (nivel 35, 550 PV) y solo aparece en «Rite of Passage» tras beber el té de datura; las llamas y las copias pueden ser alucinación según Josh Sawyer. Agradecer al que lo pidió con remate: «tenías razón, el oso existe… lo del fuego ya es cosa tuya y de la datura».
   - Comentario real: **@mekatemeoperoteamo**, 4-dic-2026, id `Ugx_UVJAi5Z4QYwcjDp4AaABAg` (en el video anterior): «hermano te falto uno muy destacado. el fantasma de ella de honest hearts. es un yao guai en llamas». 6 días → entra (≤ 10). Comprobar con `fab.py yt repetidos` antes de la voz (§R46).
2. **«El nido de mutascorpio gigante»** → **puesto 7** (mutascorpius reina). Comentario real: **@belmont4559**, 1-dic-2026, id `UgzH_LTdRAncC6s7GW54AaABAg`: «…al sur, algo cerca del acantilado. hay un agujero del suelo que recuerda un nido de hormiga pero son de mutaescorpio, es uno gigantesco… casi nadie sabe de la existencia…». 9 días → entra justo (≤ 10; si el video sale después del 11-dic queda fuera de plazo). Dato: la madriguera de escorpiones NO tiene marcador en el Pip-Boy (al sur de la parada de Nipton Road, cerca de Crescent Canyon west); la reina es más grande que un Corvega y solo hay dos en el juego (la otra, en el parque de bomberos de Searchlight durante «Wheel of Fortune»). Ojo de rigor: la reina de NV es débil para su tamaño (nivel 9, 200 PV, umbral 18): el chiste se escribe solo.
3. **@joeljosuelopezchanaga7047: «los mutascorpio albinos creo que no se deberían considerar raros»** (id `UgxQGm7PnB2lGdprCjd4AaABAg`, en `_comentarios.txt`) → **crítica con burla en la intro o antes del puesto 7** (no es puesto). Datos (Fallout Wiki, *Radscorpion (Fallout 3)*): el albino **solo existe con Broken Steel**; sale en cualquier punto donde salga un mutascorpio gigante y, a nivel alto, «puedes encontrar más albinos que normales»; la wiki **no da un número fijo** (es aparición por nivel, no un bicho colocado): nivel 13, 1500 PV, 100 de daño + 25 de veneno/s durante 4 s, suelta 4 glándulas de veneno. Y en New Vegas **no hay ni uno**. Respuesta: «Tienes razón a medias: a nivel alto te salen hasta en la sopa… si compraste Broken Steel. Sin el DLC hay cero. Y en New Vegas, cero también. Raro no es; exclusivo, sí.» (el video anterior ya dijo lo de «más albinos que normales»: no repetir la frase, contestar con el «cero sin DLC»).
   - Fuente: https://fallout.fandom.com/wiki/Radscorpion_(Fallout_3)#Albino_radscorpion
