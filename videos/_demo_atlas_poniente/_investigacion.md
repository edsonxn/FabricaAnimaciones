# Investigación verificada: Páramos de Poniente (Westfall), versión clásica / Forever

Fecha: 3-dic-2026. Todo dato lleva su fuente. Versión del juego = clásica (antes de Cataclysm, parche 4.0.3a); lo que viene de Cataclysm, del juego de rol (RPG, no canónico) o de fuentes de comunidad va marcado.

Fuentes base:
- WW = warcraft.wiki.gg
- WH = wowhead.com/classic (en inglés), `/classic/es/` = cliente español de España (esES), `/classic/mx/` = cliente español de Latinoamérica (esMX)
- TT = API de tooltips de Wowhead (`https://nether.wowhead.com/classic/{es|mx}/tooltip/{npc|quest|item|object}/<id>`): nombre oficial por idioma y coordenadas de aparición
- DB2 = tablas del CLIENTE Classic Era 1.15.9.70576 vía wago.tools (`AreaTable` en enUS/esES/esMX y `WorldMapOverlay`)

---

## 0. HALLAZGO IMPORTANTE PARA EL GUION: España vs Latinoamérica

Los nombres de LUGARES son iguales en esES y esMX (DB2 AreaTable), pero varios NOMBRES DE PERSONAJES cambian entre el cliente de España y el de Latinoamérica. Si la voz es para público mexicano, usar la columna **esMX**.

| Inglés | esES (España) | esMX (Latinoamérica) | Fuente |
|---|---|---|---|
| Mr. Smite | Sr. Golpin `<El segundo de a bordo del barco>` | **Don Mamporro** `<El contramaestre del barco>` | TT npc/646 · https://www.wowhead.com/classic/es/npc=646 · https://www.wowhead.com/classic/mx/npc=646 |
| Captain Greenskin | Capitán Verdepel | **Capitán Verdetez** | TT npc/647 (https://nether.wowhead.com/classic/es/tooltip/npc/647 · https://nether.wowhead.com/classic/mx/tooltip/npc/647) |
| Cookie | El Chef `<El cocinero del barco>` | **Cocinitas** `<El cocinero del barco>` | TT npc/645 · https://www.wowhead.com/classic/mx/npc=645 |
| Sneed's Shredder | Machacador de Sneed | **Trituradora de Sneed** | TT npc/642 |
| Harvest Watcher | Vigilante de la cosecha | **Vigía de la cosecha** | TT npc/114 |
| Foe Reaper 4000 | Revientaenemigos 4000 | **Siegaenemigos 4000** | TT npc/573 |
| People's Militia (misiones) | Las Milicias del Pueblo | **La Milicia Popular** | TT quest/12, quest/109 · https://www.wowhead.com/classic/mx/quest=109 |
| Edwin VanCleef (título) | `<Cerebro de los Defias>` | `<Principal de los Defias>` | https://www.wowhead.com/classic/es/npc=639 · https://www.wowhead.com/classic/mx/npc=639 |
| Brainwashed Noble | Noble aducido | Noble con lavado de cerebro | TT npc/596 |

---

## 1. Lore

### Poniente, el granero de Ventormenta
- Con el crecimiento de Ventormenta surgieron pueblos en la región, «notably Westfall, which became the breadbasket of the kingdom» (= el granero del reino). — https://warcraft.wiki.gg/wiki/Westfall (Historia)
- Antecedente: los gnolls quemaron granjas de Poniente en la Guerra de los Gnolls, **75 BDP** (antes de la apertura del Portal Oscuro). — https://warcraft.wiki.gg/wiki/Westfall
- Página de zona clásica (texto del juego de rol, NO canónico, citado como RPG pág. 16): «Once a rich agricultural center, much of Westfall now lies fallow and forgotten.» — https://warcraft.wiki.gg/wiki/Westfall_(Classic)

### Por qué se abandonaron las granjas (lo que dice el juego clásico)
- Granjero Saldean (misión «Campos de la muerte», Classic): «These lands were once occupied by good farm folk. But the damned thieves have driven them all off. Not me, though!» — https://www.wowhead.com/classic/quest=9
- Informe de Baros Alexston al rey (objeto de misión de Classic «Informe sobre la hermandad Defias»): VanCleef «took advantage of the relatively unprotected state of Westfall, and used his considerable manpower to run many of the farmers off, and take over the handful of gold mines». — https://classicdb.ch/?item=2956 · https://warcraft.wiki.gg/wiki/Report_on_the_Defias_Brotherhood
- Gryan (misión «Habla con Gryan Mantorrecio», Classic): «Well the Stormwind Monarchy has abandoned our cause.» / mx: «Bien, te diré que la monarquía de Ventormenta nos ha abandonado.» — https://www.wowhead.com/classic/quest=109 · https://www.wowhead.com/classic/mx/quest=109
- La Hermandad quemó los campos y saló la tierra para que no se pudiera cultivar; la Guardia de Ventormenta se retiró por el costo. — https://warcraft.wiki.gg/wiki/Westfall (secciones «Rise of the Defias» y «World of Warcraft»)
- Los Cejade (Furlbrow) huyeron de su granja asaltada «por gamberros» y dejaron el reloj de bolsillo: «We left in a rush and I forgot to pack my pocket watch.» — https://www.wowhead.com/classic/quest=64

### Hermandad de los Albañiles (Stonemasons' Guild) → Hermandad Defias
- Edwin VanCleef era el Maestro del gremio, elegido. Tras la Segunda Guerra (6 ADP), la Casa de los Nobles los contrató para reconstruir Ventormenta, arrasada por la Horda en la Primera Guerra. Antes habían construido el Bastión de Nethergarde. — https://warcraft.wiki.gg/wiki/Stonemasons%27_Guild
- Texto del juego (misión «Bazil Thredd», Classic, Baros Alexston): «VanCleef and I were members of the Stonemasons Guild. Our main project was to rebuild Stormwind after the War. When we had finished our duties, we were cheated. The nobles refused to pay us for our work. He led a riot and left the city, swearing revenge.» — https://www.wowhead.com/classic/quest=389
  - mx: «VanCleef y yo fuimos miembros de la Hermandad de los Albañiles.» … «Los nobles se negaron a pagarnos.» … «Él lideró un motín y abandonó la ciudad, jurando venganza.» — https://www.wowhead.com/classic/mx/quest=389
- Informe de Baros (Classic): «the Stormwind House of Nobles ordered the Stonemasons' Guild disbanded, which, understandably, angered VanCleef. Leading a riot, VanCleef led the Stonemasons out of the city.» Y: a Baros le ofrecieron ser arquitecto de la ciudad si no se unía a VanCleef; Bazil Thredd, lugarteniente de VanCleef, fue capturado en los disturbios y quedó «almost forgotten about in the Stockade». — https://classicdb.ch/?item=2956
- Por qué no pagaron: los nobles se endeudaron expandiendo el ejército por Elwynn hasta Tuercespina. — https://warcraft.wiki.gg/wiki/Stonemasons%27_Guild · https://warcraft.wiki.gg/wiki/Defias_Brotherhood

### Muerte de la reina Tiffin (cómo exactamente)
- Murió en el motín de los albañiles en Ventormenta: intentaba calmar a la multitud y la golpeó una piedra lanzada (la piedra sale en *World of Warcraft: The Comic*, números «Blood» y «Flashback»; lo de calmar a la multitud, en *Exploring Azeroth: The Eastern Kingdoms*). El cómic la muestra con el bebé Anduin en brazos. — https://warcraft.wiki.gg/wiki/Tiffin_Wrynn
- Stonemasons: «a projectile killing her instantly while she tried to calm down the rioting stonemasons». — https://warcraft.wiki.gg/wiki/Stonemasons%27_Guild
- Defias Brotherhood: «a thrown stone struck her head» (paráfrasis de la wiki). — https://warcraft.wiki.gg/wiki/Defias_Brotherhood
- OJO: la página de Edwin VanCleef solo dice «brutally murdered» en la confusión, sin detalle. — https://warcraft.wiki.gg/wiki/Edwin_VanCleef
- Fecha: **15 ADP**, el año en que nació Anduin (*Chronicle Vol. 3*; *Stormrage* dice que murió casi 13 años antes de 27 ADP). — https://warcraft.wiki.gg/wiki/Tiffin_Wrynn
- Después: Varian juró castigar a los culpables; los albañiles huyeron a las zonas rurales de Poniente. — https://warcraft.wiki.gg/wiki/Tiffin_Wrynn

### Nace la Hermandad Defias
- VanCleef huyó a Poniente, unió a los exiliados y formó la Hermandad; se volvieron bandidos para cobrar lo que se les debía. — https://warcraft.wiki.gg/wiki/Defias_Brotherhood · https://warcraft.wiki.gg/wiki/Stonemasons%27_Guild («turned to banditry and murder to recover the gold owed to them»)
- Pañuelo rojo: simboliza «la sangre de los oprimidos» frente a los nobles corruptos; también máscaras rojas, el material indica el rango. — https://warcraft.wiki.gg/wiki/Defias_Brotherhood
- En el juego clásico hay misiones de pañuelos: «Pañuelos rojos de cuero» (Red Leather Bandanas) y «Pañuelos rojos de seda» (Red Silk Bandanas), nombres iguales en es y mx. — TT quest/153, quest/214
- Base: las Minas de la Muerte bajo Arroyo de la Luna; desde ahí mandaba fuerzas a Poniente, Elwynn y el Bosque del Ocaso para tener ocupada a la milicia de Ventormenta. En lo hondo construía un enorme «Juggernaut» naval para destruir Ventormenta desde el mar. — https://warcraft.wiki.gg/wiki/Defias_Brotherhood · https://warcraft.wiki.gg/wiki/Moonbrook
- Fecha del juego clásico: los héroes matan a VanCleef en **25 ADP** (línea de tiempo, parche 1.1.0: «They killed VanCleef and took his head as proof of the deed»). — https://warcraft.wiki.gg/wiki/Timeline

### APARTE: Katrana Prestor / Onyxia (marcar como capa extra, no del juego clásico de Poniente)
- *Chronicle Vol. 3* (pág. 36): Lady Katrana Prestor (Onyxia) manipuló a ambos bandos con el Amuleto de Fuego de Draco: los nobles quedaron descontentos con el trabajo del gremio y los obreros, furiosos. — https://warcraft.wiki.gg/wiki/Stonemasons%27_Guild
- Apoyó en secreto a VanCleef y cortó suministros a la región para avivar el enojo. — https://warcraft.wiki.gg/wiki/Defias_Brotherhood · https://warcraft.wiki.gg/wiki/Westfall
- Ni la misión de la carta ni la página de VanCleef la mencionan. — https://warcraft.wiki.gg/wiki/The_Unsent_Letter · https://warcraft.wiki.gg/wiki/Edwin_VanCleef

---

## 2. Poniente en el juego clásico

### La Milicia Popular (People's Militia) y la Colina del Centinela
- Gryan Mantorrecio `<La Milicia Popular>` (paladín de la Mano de Plata, nacido en Poniente) fundó la milicia de voluntarios cuando Ventormenta abandonó la región. Base: la torre de piedra (Sentinel Tower) en la Colina del Centinela. — https://warcraft.wiki.gg/wiki/Gryan_Stoutmantle · https://warcraft.wiki.gg/wiki/People%27s_Militia · https://www.wowhead.com/classic/es/npc=234
- Hacia 25 ADP Gryan reclutaba aventureros para acabar con los Defias. Lakeshire le pidió ayuda y la negó: debía tener la milicia a su lado, «otherwise Westfall would fall». En 27 ADP pasa a llamarse Brigada de Poniente. — https://warcraft.wiki.gg/wiki/People%27s_Militia
- **El famoso arranque** = misión «Habla con Gryan Mantorrecio» (Report to Gryan Stoutmantle). La entregan en Elwynn el mariscal Dughan, el guardia Thomas o el ayudante Rainer, o en Poniente los granjeros Furlbrow y Saldean. — https://warcraft.wiki.gg/wiki/Report_to_Gryan_Stoutmantle
  - en: «You can usually find him in the stone tower on Sentinel Hill, just off the road in the middle of Westfall.» — https://www.wowhead.com/classic/quest=109
  - mx: «Comanda la Milicia Popular que protege las granjas de los Páramos de Poniente.» / «Puedes encontrarlo en la torre de piedra de la Colina del Centinela…» / Gryan: «Ahora es la Milicia Popular la que mantiene la tierra a salvo de la corrupción.» — https://www.wowhead.com/classic/mx/quest=109
- Primera misión «La Milicia Popular» (The People's Militia): matar 15 tramperos y 15 contrabandistas Defias vistos cerca de la Mina de Jango, la Granja de Molsen y la Plantación de Calabazas de Cejade. Frase: «The People's Militia has but one goal: To defend the lands of Westfall and return peace to our surroundings.» — https://www.wowhead.com/classic/quest=12 · https://www.wowhead.com/classic/es/quest=12
- Frase ambiental de Gryan: «Everywhere I look I see thieves. We, The People's Militia, must return this land to the farmers.» — https://warcraft.wiki.gg/wiki/Gryan_Stoutmantle · mx: «Veo ladrones por doquier. Nosotros, las Milicias del Pueblo, debemos devolver esta tierra a los agricultores.» — https://www.wowhead.com/classic/mx/npc=234
- Cadena principal: «La hermandad de los Defias» (5 partes en WH; la wiki cuenta más pasos): Gryan te manda con Wiley, un pícaro en la posada de Villa del Lago; termina escoltando al Traidor de los Defias hasta la «Ladronera Defias» y con «Edwin VanCleef debe ser asesinado» → llevar su cabeza a Gryan. Gryan, al final: «Ahora que VanCleef ha muerto, estamos ante el comienzo del fin de la Hermandad Defias.» — https://www.wowhead.com/classic/quest=65 · https://www.wowhead.com/classic/es/quest=155 · https://www.wowhead.com/classic/es/quest=166

### Gnolls Zarparrío (Riverpaw)
- VanCleef pactó con los Riverpaw, «hiring them as thugs and stationing them throughout Westfall». — https://warcraft.wiki.gg/wiki/Westfall (sección clásica)
- El capitán Danuvin, en la Colina del Centinela, encabeza la lucha contra ellos. — https://warcraft.wiki.gg/wiki/Westfall_(Classic)
- Nombre: «Gnoll Zarparrío», «Tosco Zarparrío», «Capataz Zarparrío», «Minero Zarparrío» (igual en es y mx). — TT npc/117, 124, 98, 1426
- Dónde (datos de aparición WH Classic): gnolls básicos al norte (prom. 48.7, 16.3); brutos en la costa SO (30-33, 65-74) y al sur de la Colina (47-53, 60-64); capataces, supervisores y místicos en el SE (≈ 60-65, 70-78); mineros Zarparrío en la Mina de la Costa del Oro (28.8-31.4, 44.4-51). — TT npc/117, 124, 98, 125, 453, 1426

### Gólems de la cosecha (Harvest Golem / Harvest Watcher / Harvest Reaper)
- Sección clásica de la wiki: el arsenal de la Hermandad sumó gólems de la cosecha cuando se les unieron goblins; construidos para cazar y matar a los ciudadanos de Poniente. — https://warcraft.wiki.gg/wiki/Westfall
- En Poniente están «programmed to hunt down and terminate the human inhabitants»; una teoría dice que los Defias los mandaron hacer para espantar a los granjeros y contrabandear sin estorbo; otra, que solo los goblins podrían hacerlos. — https://warcraft.wiki.gg/wiki/Harvest_golem
- «Reprogramados/saboteados»: la página clásica dice que los Defias se valen de todo «from local superstitions to sabotaging mechanical harvest watchers» y que los vigías «gone rogue» (texto de origen RPG, no canónico). — https://warcraft.wiki.gg/wiki/Westfall_(Classic)
- Espantapájaros: la wiki dice que los gólems «resemble giant scarecrows»; que se hagan pasar por espantapájaros es del RPG (no canónico). — https://warcraft.wiki.gg/wiki/Harvest_golem
- Tipos y zonas (WH Classic): Gólem oxidado de la cosecha (nv 9) en las granjas del norte (52-60, 16-27); Gólem de la cosecha (nv 11); Vigilante/Vigía de la cosecha (nv 14, prom. 46.3, 37.1); Segador de la cosecha (nv 17) en el SE, El Campo Funesto (54-63, 48-69); Revientaenemigos/Siegaenemigos 4000 (nv 20, raro) recorre casi toda la zona. — TT npc/480, 36, 114, 115, 573
- El granjero Saldean pide matar 20: «But it seems some Harvest Watchers have taken over the fields.» — https://www.wowhead.com/classic/quest=9

### Familias y granjas
- **Saldean** (Granjero Saldean y Salma Saldean, en la Finca de Saldean): la única granja que los Defias nunca tomaron del todo; se negaron a irse. — https://warcraft.wiki.gg/wiki/Saldean%27s_Farm · Saldean pensó unirse a los Defias, pero se negó a robar a sus vecinos. — https://warcraft.wiki.gg/wiki/Defias_Brotherhood · Misiones de Salma: «Estofado de los Páramos de Poniente», «Pastel de hígado de dentosangre». — TT quest/36, quest/22
- **Cejade (Furlbrow)**: el Granjero Cejade y Verna Cejade, con la vieja yegua Blanchy, viven junto al camino frente a la Finca de Jansen, con el carro descompuesto; su casa y granero los ocupan los Defias (dentro, el élite Benny Blaanco). Misiones: «La reliquia olvidada» (reloj de bolsillo, regalo de bodas del padre de Verna, escondido en el ropero) y «La pobre y vieja Blanchy» (8 puñados de avena). — https://www.wowhead.com/classic/quest=64 · https://www.wowhead.com/classic/quest=151 · TT npc/237, 238, 582, 502, object/290
- **Molsen**: una de las granjas tomadas por los Defias; quedan los vigías mecánicos. — https://warcraft.wiki.gg/wiki/The_Molsen_Farm
- **Jansen** (La Finca de Jansen): asentamiento menor; los Cejade acampan frente a ella. — https://warcraft.wiki.gg/wiki/Westfall · https://warcraft.wiki.gg/wiki/Furlbrow%27s_Pumpkin_Patch
- **Alexston** (Hacienda de Alexston): sus habitantes fueron echados por los Defias (comentario importado de Allakhazam, 2005, en WH; de comunidad). — https://www.wowhead.com/classic/zone=40 · Hay un objeto «Cofre de Alexston». — TT object/1166
- **El Campo Funesto (The Dead Acre)**: granja en ruinas al SE, junto al puente al Bosque del Ocaso; los Defias quemaron la granja y sus campos («Only the smoking ruins remain»); quedan vigías mecánicos. — https://warcraft.wiki.gg/wiki/The_Dead_Acre
- **Mina de Jango (Jangolode Mine)**: «one of the key sources in Westfall of minerals for Stormwind City»; la tomaron los Defias. — https://warcraft.wiki.gg/wiki/Jangolode_Mine · En Classic: tramperos y contrabandistas Defias con mineros kóbold trabajando para ellos (comentario de 2005, de comunidad) — https://www.wowhead.com/classic/zone=40 · Datos de aparición: Cavador kóbold y Maestro excavador alrededor de 44-47, 18-24. — TT npc/1236, 1424
- **Arroyo de la Luna (Moonbrook)**: antes el pueblo agrícola principal y pueblo minero; «the Defias drove out the citizens and used the Deadmines as their headquarters». Tenía alcalde y su periódico, el *Moonbrook Times*. — https://warcraft.wiki.gg/wiki/Moonbrook
- **Faro de Poniente**: en el extremo sur de la costa (Playa Larga). Fuera está el fantasma del capitán Grisillo (Captain Grayson): el viejo Ojosombrío (Old Murk-Eye) y sus múrlocs mataron a la familia del farero y Grisillo quedó a cargo de la llama. Misiones: «La amenaza costera» y «Guardián de la Llama» («Lleva 5 botellas de aceite al capitán Grisillo en el Faro de los Páramos de Poniente»). — https://warcraft.wiki.gg/wiki/Westfall_Lighthouse · TT quest/103, quest/104, npc/392, npc/391

---

## 3. Las Minas de la Muerte (versión clásica)

- Descripción oficial clásica (sitio de Blizzard): «Once the greatest gold production center in the human lands, the Deadmines were abandoned when the Horde razed Stormwind city during the First War. Now the Defias Brotherhood has taken up residence and turned the dark tunnels into their private sanctum. It is rumored that the thieves have conscripted the clever goblins to help them build something terrible at the bottom of the mines - but what that may be is still uncertain.» — https://warcraft.wiki.gg/wiki/Deadmines_(Classic)
- **Entrada**: en Arroyo de la Luna, edificio «Ladronera Defias» (Defias Hideout). Versiones de las fuentes:
  - «the large building in the southwest corner of Moonbrook around 42, 72» — https://www.warcrafttavern.com/forever/guides/the-deadmines/
  - «Entrance 42.5, 71.7» — https://outof.games/realms/forever/dungeon/the-deadmines/
  - «in a house in the village of Moonbrook … location 42,73» — https://warcraft.wiki.gg/wiki/The_Deadmines_walkthrough
  - Comentario de 2005 (Allakhazam en WH): «face the large building at the south end and look to the right. You'll find the door there»; dentro, unos cuartos vacíos antes de bajar por una escalera de caracol. — https://www.wowhead.com/classic/zone=40
  - CONTRADICCIÓN: Defias Brotherhood dice «beneath a barn» (bajo un granero); la página Defias Hideout dice que la entrada oculta está «upstairs». Ver NO VERIFICADO.
  - La entrada de la casa lleva a la mina NO instanciada (supervisor Cardortiga/Thistlenettle, mineros); el portal está más abajo. — https://warcraft.wiki.gg/wiki/The_Deadmines_walkthrough
- **Recorrido (etiquetas del mapa de la mazmorra)**: Defias Hideout → Mast Room (taller de Sneed) → Goblin Foundry (Gilnid) → Ironclad Cove (el barco). Salida: oeste de las Colinas Afiladas, junto al mar, cerca del faro. — https://warcraft.wiki.gg/wiki/Deadmines_(Classic) · https://warcraft.wiki.gg/wiki/The_Deadmines_walkthrough
- **Jefes en orden** (nombre en; es; mx):
  1. Rhahk'Zor `<El Supervisor>`, ogro capataz, nv 19 élite: «VanCleef pay big for your heads!» / es «¡VanCleef pagará mucho por vuestras cabezas!» / mx «¡VanCleef paga mucho por sus cabezas!». Al morir se abre la puerta. — https://warcraft.wiki.gg/wiki/Rhahk%27Zor · https://www.wowhead.com/classic/es/npc=644 · https://www.wowhead.com/classic/mx/npc=644
  2. Minero Johnson (Miner Johnson): raro y opcional, por el pasillo de la izquierda. — https://warcraft.wiki.gg/wiki/The_Deadmines_walkthrough
  3. Machacador / Trituradora de Sneed y luego Sneed `<Maestro leñador>`, en la Sala del Mástil: al destruir la máquina, Sneed sale y pelea a pie. — https://warcraft.wiki.gg/wiki/Sneed
  4. Gilnid `<El fundidor>`, jefe de fundición: hay que matarlo para cruzar la puerta. Gritos: «Get those parts moving down to the ship!», «The cannons must be finished soon.» / es «Los cañones tienen que estar listos en breve.» — https://warcraft.wiki.gg/wiki/Gilnid · https://www.wowhead.com/classic/es/npc=1763
  5. Sr. Golpin / Don Mamporro (Mr. Smite): tauren, segundo de a bordo del capitán. — https://warcraft.wiki.gg/wiki/Mr._Smite
  6. Capitán Verdepel / Verdetez (Captain Greenskin): goblin, recorre la cubierta superior. — https://warcraft.wiki.gg/wiki/Captain_Greenskin · https://warcraft.wiki.gg/wiki/The_Deadmines_walkthrough
  7. Edwin VanCleef, jefe final, nv 20 élite. — https://warcraft.wiki.gg/wiki/Deadmines_(Classic)
  8. El Chef / Cocinitas (Cookie): múrloc élite `<El cocinero del barco>`, opcional, patrulla el barco. — https://warcraft.wiki.gg/wiki/Cookie
- **La puerta y el cañón**: después de Gilnid está la **Pólvora Defias** (es; mx «Pólvora de los Defias»); quien la recoge activa el **Cañón de los Defias** de la sala siguiente, que vuela la puerta de la cala (Iron Clad Door). Un pícaro puede abrir la cerradura y un ingeniero puede usar cargas de seforio. Si la vuelas, alertas a Mr. Smite («starts shouting orders»); si abres la cerradura, no. — https://warcraft.wiki.gg/wiki/The_Deadmines_walkthrough · https://warcraft.wiki.gg/wiki/Deadmines_(Classic) · https://warcraft.wiki.gg/wiki/Defias_Cannon_(object) · TT item/5397, object/16398
  - Grito de Mr. Smite, mx: «¡Nos atacan! ¡A sus puestos, holgazanes ! ¡Derroten a los invasores!»; es: «¡Nos están atacando! ¡Altoooo, mis valientes! ¡Rechazad a los invasores!»; en: «We're under attack! A vast, ye swabs! Repel the invaders!» — https://www.wowhead.com/classic/mx/npc=646 · https://www.wowhead.com/classic/es/npc=646 · https://warcraft.wiki.gg/wiki/Mr._Smite
- **Cala del Acorazado (Ironclad Cove) y el barco**: una cala amurallada convertida en caverna con el «Defias juggernaught»; la puerta enorme está hecha para que el juggernaut salga cuando esté terminado. El lado opuesto da al norte de la Vega de Tuercespina. — https://warcraft.wiki.gg/wiki/Ironclad_Cove
  - **El barco no tiene nombre** en las fuentes: «the ship», el «juggernaut» a medio construir. Rumor de comunidad: los Bucaneros Velasangre tenían un trato con VanCleef. — https://warcraft.wiki.gg/wiki/Ironclad_Cove · https://warcraft.wiki.gg/wiki/Defias_Brotherhood
  - En la cubierta: Mr. Smite baja del barco por la rampa; Cookie, a la izquierda; Greenskin en la cubierta superior con su escolta; **VanCleef «hiding in the cabin on top of the ship»**: al atacarlo salen 2 guardias y a mitad de vida llama 2 más. — https://warcraft.wiki.gg/wiki/Deadmines_(Classic) · https://warcraft.wiki.gg/wiki/The_Deadmines_walkthrough
- **Gritos de VanCleef**: en «None may challenge the Brotherhood!», «Lapdogs, all of you!», «Fools! Our cause is righteous!», «The Brotherhood shall prevail!», «And stay down!» — https://www.wowhead.com/classic/npc=639 · mx «¡Nadie puede enfrentarse a la Hermandad!», «¡Perritos falderos, todos ustedes!», «¡Locos! ¡Nuestra causa es justa!», «¡La Hermandad prevalecerá!», «¡Y no te levantes!» — https://www.wowhead.com/classic/mx/npc=639 · es «¡Nadie puede desafiar a la Hermandad!», «¡Sois todos unos perritos falderos!», «¡Idiotas! ¡Nuestra causa es recta!», «¡Y quédate abajo!» — https://www.wowhead.com/classic/es/npc=639
- **Lo que suelta**: «Cabeza de VanCleef» (para Gryan) y «Una carta sin enviar» (An Unsent Letter), que inicia «La carta sin enviar»: entregarla a **Baros Alexston, arquitecto de la ciudad**, en el Ayuntamiento de la Plaza de la Catedral (Ventormenta). Baros: «Edwin... I see the years haven't changed you a bit, an idealist as ever, and a romantic.» / «He doesn't care who he hurts, <name>. Revenge has consumed him.» Sigue con «Bazil Thredd»: hablar con el alcaide Thelwater en Las Mazmorras (Stockade), en pleno motín; de ahí arranca la cadena de Lescovar. — https://www.wowhead.com/classic/quest=373 · https://www.wowhead.com/classic/quest=389 · https://warcraft.wiki.gg/wiki/The_Unsent_Letter · TT item/2874, item/3637
  - La carta NO es Bazil Thredd: va dirigida a Baros. Su texto completo no aparece en ninguna fuente consultada (solo «appears to be recently written and sealed»).

---

## 4. NOMBRES EN ESPAÑOL (cliente del juego)

Lugares: tabla `AreaTable` del cliente Classic Era 1.15.9 (esES = esMX en todos estos) — https://wago.tools/db2/AreaTable?product=wow_classic_era&locale=esMX · https://wago.tools/db2/AreaTable?product=wow_classic_era&locale=esES

| Inglés | Español del juego | Nota / fuente extra |
|---|---|---|
| Westfall | **Páramos de Poniente** | DB2 |
| Sentinel Hill | **Colina del Centinela** | DB2; misión 109 «la torre de piedra de la Colina del Centinela» |
| Moonbrook | **Arroyo de la Luna** | DB2 |
| The Deadmines | **Las Minas de la Muerte** | DB2 |
| Ironclad Cove | **Cala del Acorazado** | DB2 (área 1582) |
| Defias Hideout | **Ladronera Defias** | texto de misión 155 es/mx — https://www.wowhead.com/classic/mx/quest=155 |
| Goblin Foundry | NO en el cliente (etiqueta del mapa de la wiki) | ver NO VERIFICADO |
| Mast Room | NO en el cliente (etiqueta del mapa de la wiki) | ver NO VERIFICADO |
| Saldean's Farm | **Finca de Saldean** (no «Granja») | DB2 |
| Furlbrow's Pumpkin Farm | **Plantación de Calabazas de Cejade** | DB2 (Furlbrow = **Cejade**) |
| The Molsen Farm | **La Granja de Molsen** | DB2 |
| The Jansen Stead | **La Finca de Jansen** | DB2 |
| Alexston Farmstead | **Hacienda de Alexston** | DB2 |
| The Dead Acre | **El Campo Funesto** (NO «Acre Muerto») | DB2 |
| Jangolode Mine | **Mina de Jango** | DB2 |
| Gold Coast Quarry | **Mina de la Costa del Oro** | DB2 |
| Westfall Lighthouse | **Faro de Poniente** (y área 26 «Faro»); en la misión 103: «el Faro de los Páramos de Poniente» | DB2 · TT quest/103 |
| Longshore | **Playa Larga** | DB2 |
| The Dagger Hills | **Las Colinas Afiladas** | DB2 |
| The Dust Plains | **Los Yermos Polvorientos** | DB2 |
| Demont's Place | **Paraje de Demont** | DB2 |
| Stendel's Pond | **Estanque de Stendel** | DB2 |
| The Stockade | **Las Mazmorras** | DB2 (área 717) |
| Stormwind / Elwynn / Duskwood / Redridge / Lakeshire / Stranglethorn | Ventormenta / Bosque de Elwynn / Bosque del Ocaso / Montañas Crestagrana / Villa del Lago / Vega de Tuercespina | DB2 |

Organizaciones y personajes:

| Inglés | Español del juego | Fuente |
|---|---|---|
| Defias Brotherhood | **Hermandad Defias** (títulos de misión: «La hermandad de los Defias») | https://www.wowhead.com/classic/es/quest=166 · TT quest/65 |
| Stonemasons' Guild | **Hermandad de los Albañiles** (NO «Gremio de Canteros») | https://www.wowhead.com/classic/mx/quest=389 · https://www.wowhead.com/classic/es/quest=389 |
| House of Nobles | NO VERIFICADO; la misión 389 solo dice «los nobles» | — |
| People's Militia | mx **La Milicia Popular**; es «Las Milicias del Pueblo» (título del PNJ en los dos: `<La Milicia Popular>`) | TT quest/12 · https://www.wowhead.com/classic/es/npc=234 |
| Gryan Stoutmantle | **Gryan Mantorrecio** (confirmado) | TT npc/234 |
| Edwin VanCleef | **Edwin VanCleef** | TT npc/639 |
| Mr. Smite | es Sr. Golpin · mx **Don Mamporro** | TT npc/646 |
| Captain Greenskin | es Capitán Verdepel · mx **Capitán Verdetez** («Pielverde» NO existe) | TT npc/647 |
| Gilnid | **Gilnid** `<El fundidor>` | TT npc/1763 |
| Sneed / Sneed's Shredder | **Sneed** `<Maestro leñador>` / es Machacador de Sneed · mx **Trituradora de Sneed** | TT npc/643, 642 |
| Rhahk'Zor | **Rhahk'Zor** `<El Supervisor>` | TT npc/644 |
| Cookie | es El Chef · mx **Cocinitas** | TT npc/645 |
| Miner Johnson | **Minero Johnson** | TT npc/3586 |
| Harvest Golem | **Gólem de la cosecha** | TT npc/36 |
| Rusty Harvest Golem | es Gólem oxidado de la cosecha · mx Gólem de la cosecha oxidado | TT npc/480 |
| Harvest Watcher | es Vigilante de la cosecha · mx **Vigía de la cosecha** | TT npc/114 |
| Harvest Reaper | **Segador de la cosecha** | TT npc/115 |
| Riverpaw (gnolls) | **Zarparrío** («Gnoll Zarparrío»; NO «Zarpa del Río») | TT npc/117 |
| Farmer Saldean / Salma | **Granjero Saldean** / Salma Saldean | TT npc/233, 235 |
| Farmer Furlbrow / Verna Furlbrow / Old Blanchy | **Granjero Cejade** / **Verna Cejade** / **Vieja Blanchy** (ojo: el texto esES de «La reliquia olvidada» todavía dice «Furlbrow») | TT npc/237, 238, 582 · https://www.wowhead.com/classic/es/quest=64 |
| Captain Grayson / Old Murk-Eye | **Capitán Grisillo** / **Viejo Ojosombrío** | TT npc/392, 391 |
| Foreman / Wilder Thistlenettle | Supervisor / Wilder **Cardortiga** | TT npc/626, 656 |
| The Defias Traitor | El Traidor de los Defias | TT npc/467 |
| Baros Alexston / Bazil Thredd / Lady Katrana Prestor | sin cambio | TT npc/1646, 1716, 1749 |
| An Unsent Letter / quest | **Una carta sin enviar** / misión «La carta sin enviar» | TT item/2874, quest/373 |
| Head of VanCleef | Cabeza de VanCleef | TT item/3637 |
| Defias Gunpowder / Defias Cannon | es Pólvora Defias · mx Pólvora de los Defias / Cañón de los Defias | TT item/5397, object/16398 |

---

## 5. Coordenadas (mapa de zona, formato Wowhead «x, y» de 0 a 100, Classic)

Método:
- (A) = posición de aparición exacta de un PNJ u objeto en Wowhead Classic (TT/WH), o en classicdb.ch cuando se indica.
- (B) = centro CALCULADO del rectángulo de descubrimiento del área en el mapa, a partir de la tabla `WorldMapOverlay` del cliente (UiMapArt 1240, lienzo 1002×668). Validado contra (A): Finca de Saldean (B) = 55.4, 32.6 y Granjero Saldean (A) = 56.0, 31.2. Fuente: https://wago.tools/db2/WorldMapOverlay?product=wow_classic_era

| Lugar | Coordenadas | Tipo y fuente |
|---|---|---|
| Torre de la Colina del Centinela / Gryan Mantorrecio | **56.2, 47.4-47.6** | (A) https://www.wowhead.com/classic/npc=234 (WW da 56.2, 47.6). Junto a él: capitán Danuvin 56.4, 47.5; exploradora Riell 56.6, 47.4 (TT npc/821, 820) |
| Colina del Centinela (área) | 55.9, 49.8 (caja x 51.4-60.4, y 41.9-57.6) | (B). Maestro de grifos Thor 56.5, 52.5 (A, TT npc/523) |
| Finca de Saldean | Granjero Saldean **56.0, 31.2**; Salma 56.4, 30.5 | (A) TT npc/233, 235; área (B) 55.4, 32.6 |
| Plantación de Calabazas de Cejade (casa) | ropero del reloj **49.3-49.5, 19.2-19.5**; Benny Blaanco 49.5, 19.4 | (A) TT object/290, npc/502; área (B) 50.9, 21.3 |
| Los Cejade y su carro (junto al camino, frente a la Finca de Jansen) | **60.0, 19.4** (Verna 59.8-60.0, 19.4-19.6; Blanchy 59.4-59.8, 19.4-19.6) | (A) TT npc/237, 238, 582 |
| La Finca de Jansen | 56.6, 17.6 | (B) |
| La Granja de Molsen | **44.9, 36.3** (caja x 39.4-50.4, y 29.9-42.7) | (B); sin PNJ fijo |
| Hacienda de Alexston | 38.2, 52.4; Cofre de Alexston 36.3, 54.5 | (B); (A) TT object/1166 |
| El Campo Funesto (Dead Acre) | **62.4, 61.4** (caja x 57.4-67.4, y 55.4-67.4) | (B); los Segadores de la cosecha se concentran en 62.6, 60.2 (A, TT npc/115) |
| Mina de Jango | área 44.7, 24.3; kóbolds dentro/en la boca 44.4-46.6, 18.2-24 (Maestro excavador 45.6, 18.8) | (B) + (A) TT npc/1236, 1424. Boca exacta: NO VERIFICADA |
| Arroyo de la Luna (centro aprox.) | **≈ 43.4, 66.8** (Defias Profiteer, mercader Defias del pueblo); área (B) caja x 38.9-49.4, y 55.4-75.6, centro 44.2, 65.5 (incluye el Estanque de Stendel) | (A) TT npc/1669; (B) |
| Entrada a las Minas de la Muerte (Ladronera Defias) | **42.5, 71.7** (otras: 42, 72 · 42, 73) | guías: https://outof.games/realms/forever/dungeon/the-deadmines/ · https://www.warcrafttavern.com/forever/guides/the-deadmines/ · https://warcraft.wiki.gg/wiki/The_Deadmines_walkthrough |
| Mina no instanciada bajo Arroyo (proyectada en el mapa) | Supervisor Cardortiga 42.2, 82.6; Marisa du'Paige 42.2, 79.9; Noble aducido 44.0, 78.3 | (A) classicdb.ch: https://classicdb.ch/?npc=626 · ?npc=599 · ?npc=596 |
| Mina de la Costa del Oro | área 31.4, 41.5 (caja x 25.4-37.4, y 34.4-48.7); mineros Zarparrío 28.8-31.4, 44.4-51 | (B) + (A) TT npc/1426 |
| Faro de Poniente | capitán Grisillo (afuera del faro) **30.0, 86.0**; área 31.9, 86.1 | (A) TT npc/392 · https://warcraft.wiki.gg/wiki/Westfall_Lighthouse; (B) |
| Molino solitario del NO (en los acantilados) | **≈ 40.6, 17.1** (la «Jarra antigua» que está «next to the lone windmill on the sea bluffs») | (A) TT object/34 + texto de https://warcraft.wiki.gg/wiki/Captain_Sanders%27_Hidden_Treasure_(Classic_3). Los demás molinos: NO VERIFICADO |
| Torre de Mortwake (Los Yermos Polvorientos) | Klaven Mortoalerta 70.6, 74.4 | (A) TT npc/7053 |

---

## 6. Datos curiosos verificables (para el remate)

1. **El barco no tiene nombre.** En el juego clásico no se llama de ninguna forma: es «el juggernaut» que los Defias construían, con una puerta gigante hecha para que zarpe cuando esté terminado. En la alfa, la Cala del Acorazado estaba al aire libre. — https://warcraft.wiki.gg/wiki/Ironclad_Cove
2. **El cañón de los Defias apunta a su propia puerta.** Con la Pólvora Defias lo disparas contra la puerta de la cala («Aimed at the door, that's okay right?», pie de foto de la wiki). Un pícaro puede abrir la cerradura en silencio y así Mr. Smite no se entera. — https://warcraft.wiki.gg/wiki/Defias_Cannon_(object) · https://warcraft.wiki.gg/wiki/Deadmines_(Classic)
3. **Poniente se iba a llamar «Westwood».** Nombre de desarrollo; muchas carpetas de texturas todavía lo usan. Y los desarrolladores probaban jefes haciéndolos aparecer frente a la torre de la Colina del Centinela. — https://warcraft.wiki.gg/wiki/Westfall (Trivia)
4. **El tesoro escondido del capitán Sanders.** Búsqueda de 4 pistas que casi nadie terminó: baúl del capitán semienterrado junto al ancla del naufragio (26.0, 47.8) → barril roto junto a las ruinas de una chimenea (40.5, 47.9) → jarra junto al molino solitario de los acantilados (40.6, 17.1) → nadar al oeste hasta una isla con el cofre (26.0, 17.0). Premio: la camisa y la faja del capitán Sanders. — https://warcraft.wiki.gg/wiki/Captain_Sanders%27_Hidden_Treasure_(Classic_1) · (Classic_2), (Classic_3), (Classic_4) · TT object/35, 36, 34, 33
- Extras:
  - Sneed tiene pelo dentro de la máquina y sale calvo cuando la destruyes. — https://warcraft.wiki.gg/wiki/Sneed
  - El reloj de los Cejade era el regalo de bodas del padre de Verna. — https://www.wowhead.com/classic/quest=64
  - VanCleef y sus albañiles también construyeron el Bastión de Nethergarde, el que vigila el Portal Oscuro. — https://warcraft.wiki.gg/wiki/Stonemasons%27_Guild
  - En el parche 1.3.0 la mazmorra se limitó a 10 jugadores; antes se entraba con más. — https://warcraft.wiki.gg/wiki/Deadmines_(Classic)
  - «Una carta sin enviar» puede caer solo la primera vez que matas a VanCleef (aviso de la wiki basado en reportes de jugadores). — https://warcraft.wiki.gg/wiki/The_Unsent_Letter
  - El nombre de VanCleef viene «probablemente» del actor Lee Van Cleef (la wiki no lo da como dato oficial). — https://warcraft.wiki.gg/wiki/Edwin_VanCleef

---

## NO VERIFICADO / contradicciones

- **Qué edificio exacto es la entrada.** Las guías dicen «el edificio grande del rincón suroeste / extremo sur de Arroyo de la Luna» (Ladronera Defias). La página de la Hermandad Defias dice «beneath a barn» (granero) y la de Defias Hideout dice que la entrada oculta está «upstairs», mientras un comentario de 2005 habla de bajar por una escalera de caracol. Confirmar con un clip o captura antes de nombrarlo en la voz.
- **Nombre en español de «Goblin Foundry» y «Mast Room»** («Fundición Goblin», «Sala del Mástil»): no existen como áreas en el cliente clásico (`AreaTable`); son etiquetas del mapa de la wiki. No encontré la traducción oficial.
- **«Casa de los Nobles»**: el texto español clásico consultado solo dice «los nobles»; el término propio en español no está confirmado.
- **Texto completo de «Una carta sin enviar»**: ninguna fuente lo transcribe. Lo único seguro es a quién va dirigida (Baros Alexston).
- **Cómo murió Tiffin**: la piedra lanzada sale de los cómics y de *Exploring Azeroth*; en el juego clásico no aparece. Una fuente solo dice «brutally murdered».
- **Gólems «reprogramados» por los Defias**: lo de sabotear a los vigías y que se vuelvan contra los granjeros es texto de origen RPG (no canónico). Lo canónico: los gólems se sumaron al arsenal Defias con los goblins y están programados para cazar humanos. Ninguna misión clásica consultada dice «reprogramados».
- **Espantapájaros**: solo hay el parecido («resemble giant scarecrows»); disfrazarse de espantapájaros es del RPG.
- **Molinos de viento**: solo está ubicado el molino solitario del NO (por la jarra del tesoro). Los molinos de las granjas no tienen coordenadas en ninguna fuente consultada.
- **Fecha de la fundación de los Defias**: no hay año exacto. Sabemos que la reconstrucción fue después de la Segunda Guerra (6 ADP), el motín en 15 ADP (muerte de Tiffin) y la caída de VanCleef en 25 ADP.
- **«Un tercio de las reservas de oro de Ventormenta»** salía de las Minas de la Muerte: la frase está en la página moderna (Cataclysm) de la mazmorra («It is said…»), no en la descripción clásica. — https://warcraft.wiki.gg/wiki/The_Deadmines
- **Quién soltaba el mapa del capitán Sanders en Classic**: la versión de Cataclysm dice que lo sueltan los múrlocs de la costa; la página clásica no lo dice.
- **Gritos en esMX de Gilnid** y frase completa de Gryan en esMX («La Milicia Popular…»): en la ficha mx Gryan sigue diciendo «las Milicias del Pueblo», así que el cliente es inconsistente. Usar el texto de la misión 109 mx («la Milicia Popular»).
- Boca exacta de la Mina de Jango y de la Mina de la Costa del Oro: solo tengo el área (B) y dónde aparecen los PNJ (A).
- Que la Hacienda de Alexston sea de la familia de Baros Alexston: ninguna fuente lo dice.
