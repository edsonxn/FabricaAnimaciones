# Investigación: «Los 20 MITOS de los Zombies de Call of Duty» (Expediente 141)

Fecha: 12-dic-2026 · Formato: cuenta regresiva de 20, ~14:30-15:00 min (~100 frases) · Base de formato: `videos/cod_bo3_cortado/investigacion.md`.
Variable del episodio: **«lo que la comunidad se creyó… y lo que de verdad pasaba»** (R46). Cada puesto es un rumor que el jugador normal SÍ se tragó (patio, foros, YouTube 2008-2016) con su verdad comprobada: en el juego, por pruebas de myth busting, por el código/archivos o por la wiki con referencia. Hay mitos FALSOS y mitos que resultaron VERDAD (o se volvieron verdad años después): eso da los giros.

**No repite** nada de los videos anteriores del canal (comprobado con grep sobre todas las frases de `cod_mandela`, `cod_mandela2`, `cod_mandela3`, `cod_misterios`, `cod_mandela_zombies`, `cod_zombies_eliminado`, `cod_bo3_cortado`, `cod_villanos_zombies`). Excluidos por repetidos aunque salían en las fuentes de mitos:
- `cod_mandela_zombies`: escudo de Richtofen (más vida si lo arma él), Thundergun que «no mata siempre» / alcance, puntos por tirarse frente a las máquinas (y su versión Cold War con Double Points), arrastrarse no desangra más rápido, Ray Gun en la campaña de WaW, Tombstone, golpes de Jugg, M1911 en la caja de Mob of the Dead (MrJzM `leTmjJhOU2M` lo desmiente con 1.051 tiradas: ya estaba en su cabecera), Stamin-Up (aguantar la respiración bajo el agua), Ray Gun Mark II (sin el DLC), Double Tap en Origins/Ascension (ubicación de la máquina), Quick Revive ×3, truco del cuchillo en la caja como puesto propio, Hitler de la ronda 100.
- `cod_zombies_eliminado`: DLC 5 de BO2 (la «teoría titán» de JuggerWicho), Zombies Chronicles 2 / colección de mapas (no son del juego), el Apothicon Servant mejorado (también en `cod_bo3_cortado`).
- `cod_misterios`: teléfonos del búnker de Verdansk (por eso el teléfono de Ascension se cuenta como Five al aparato, no como «teléfonos que abren un búnker»).
- Perk «Cash Back» de BO2 (persistente por tirarse al suelo): roza «puntos por tirarse».

**Cómo verifiqué:**
- **Videos de myth busting** (transcritos con faster-whisper `small.en` / `small` sobre la pista ORIGINAL; YouTube bloquea subtítulos con 429):
  - ttzach123 «I Busted 40 Myths In Cod Zombies» `lr-qA28Mz9Y` (la fuente con más cuadros ✔; segundos = los de la hoja de contacto);
  - MrTLexify «Busting 40 Call of Duty Zombie Myths» `dT1JZ5-LBc4` (300 k);
  - The Rabbit Hole «35 OG Zombies Myths We ALL Believed» `PUoDc57ZLdw`;
  - Shoumei (ES) `MFZqT1O93r4` · MrJzM `leTmjJhOU2M` y `LJLXM0TQ8UQ` (ronda 163) · JuggerWicho (ES) `tqcOOZ_wU-s` · «Zombie hoaxes» de 1 h `f8dzOFPCLpQ` · CodeNamePizza top 5 `iQdbgtdrhe0` · Type 99 de Der Riese `gqKW0Vakgbk` (2008) · ronda 163 de Luke `gwPPLEMZM-g`.
- **Wiki de CoD por su API** (`callofduty.fandom.com/api.php?action=parse&page=…&prop=wikitext`): Ascension, Moon, Nuketown_Zombies, Alpha_Omega, Mystery_Box, Persistent_Upgrades, Zombies_(Treyarch), Power-Ups, Fly_Trap, Arisaka, Deadshot_Daiquiri, Double_Tap_Root_Beer, Die_Rise, Weapon_Locker, Bus, Exfil, Five, Zombie.
- **Cuadros:** hojas de contacto a 320 px (ffmpeg sobre el flujo de `yt-dlp -g`). Temporales en `C:\Users\jaire\AppData\Local\Temp\claude\s\544625099896\scratchpad\mitos\` (`hojas/`, `txt/`, `wiki/`).

**Confianza:**
- **ALTA** = wiki con referencia o código/archivo, y además prueba grabada en el juego.
- **MEDIA** = pruebas de un youtuber que coinciden con otra fuente, o deducción con hueco.
- **BAJA** = un solo testimonio.

**Clips:** «✔ cuadro» = miré el fotograma · «✔ audio» = segundo confirmado con Whisper · «≈» = candidato, confirmar en `bajar`. Avisos de tramos ajenos en la sección E (casi todos los clips de myth busting llevan rótulo en inglés: recortar o tapar).

**Tono:** sin suicidio, sin niños (OJO: Samantha niña sale en `Qwv09QPEW_I` 3:00-3:12 y en hojas de Der Riese/Moon: no usar), sin símbolos nazis (Kino der Toten y Der Riese tienen banderas: solo los cuadros marcados limpios).

---

## A. RANKING RECOMENDADO DE 20 (n.º 1 = el más impactante y demostrable)

### 20. La Time Bomb abre todo Buried GRATIS (Black Ops 2) — VERDAD
- **El mito:** «saca todo del banco, abre todas las puertas y luego explota la Time Bomb: te devuelve los puntos y las puertas se quedan abiertas». Sonaba a truco inventado.
- **La verdad:** VERDAD. La Time Bomb te devuelve al estado de la ronda en que la pusiste (armas, perks, puntos, posición), pero NO cierra las puertas ni barreras abiertas. Si los puntos salieron del banco, vuelven al banco. La wiki lo recoge tal cual: «The Time Bomb can be used to open all the doors and barriers for free, using the Bank».
- **Prueba:** wiki Time_Bomb, líneas 25 y 63 · ttzach `lr-qA28Mz9Y` 4:02-4:24 · **Confianza: ALTA.**
- **Clips:** `lr-qA28Mz9Y` **4:04** ✔ cuadro (la Time Bomb en la mano, con su reloj) · **4:08** ✔ cuadro (en el banco, 7.450 puntos) · **4:16** ✔ cuadro (puntos de vuelta tras la explosión) · **4:22-4:24** ✔ cuadro (el pueblo sigue abierto).
- **Pegatinas:** reloj que gira hacia atrás, puertas que se quedan abiertas, hucha del banco que se vuelve a llenar.
- **Cruce:** Buried en otros videos solo por la PhD del faro (otro mapa) y nada de la Time Bomb.

### 19. Si matas al CERDO de Five, la partida se pone más difícil (Black Ops 1)
- **El mito:** en la sala inicial de Five (el Pentágono) cuelga un cerdo vivo de una grúa. En el patio se decía que matarlo «enfurecía» al mapa: más zombis, más rápidos.
- **La verdad:** el cerdo se puede matar y no cambia nada. La wiki solo lo describe como parte de una sala de pruebas («a live pig hanging from a crane which can be killed»), sin ningún efecto. ttzach lo mata y juega la ronda: mismo ritmo, mismos zombis («myth busted»). MrTLexify llega a lo mismo (`dT1JZ5-LBc4` ~3:30).
- **Prueba:** wiki Five, línea 85 · ttzach `lr-qA28Mz9Y` 2:02-2:10 · **Confianza: ALTA.**
- **Clips:** `lr-qA28Mz9Y` **2:04** ✔ cuadro (flecha roja al cerdo colgado) · **2:06-2:10** ✔ cuadro (la ronda sigue igual, zombis de bata).
- **Pegatinas:** cerdo colgado de gancho, termómetro de dificultad que NO se mueve.
- **Cruce:** Five salió en `cod_mandela_zombies` (Nixon) y en `cod_zombies_eliminado` (perros), pero el cerdo nunca.

### 18. Un mono en la ventana = Max Ammo garantizado la ronda siguiente (WaW / BO1 / BO3)
- **El mito:** si tiras una Monkey Bomb dentro de una ventana (barricada), la ronda siguiente te «regala» un Max Ammo.
- **La verdad:** los potenciadores NO dependen de eso. Salen de un ciclo: cada potenciador entra en una lista, y hasta que no salen todos no empieza otra («every Power-Up is added to a cycle… making sure the player gets an even spread»). ttzach lanza el mono en la ventana de Shi No Numa y la ronda siguiente no sale ningún Max Ammo.
- **Prueba:** wiki Power-Ups, línea 16 · ttzach `lr-qA28Mz9Y` 5:16-5:26 · MrTLexify `dT1JZ5-LBc4` ~9:14 · **Confianza: ALTA.**
- **Clips:** `lr-qA28Mz9Y` **5:18** ✔ cuadro (el mono en la ventana) · **5:20-5:22** ✔ · **5:24** ✔ cuadro («NEXT ROUND», sin Max Ammo; tapar el letrero en inglés).
- **Pegatinas:** Monkey Bomb, lata de Max Ammo tachada, ruleta de potenciadores.
- **Cruce:** `cod_mandela2` habló del Max Ammo que roba el mono de Shangri-La (otra cosa). Aquí es la regla del ciclo.

### 17. La nevera de la granja hace Pack-a-Punch si le tiras una granada (Black Ops 2, TranZit)
- **El mito:** en la casa de la granja de TranZit hay una nevera. Si le lanzas una granada y metes tu arma, sale mejorada.
- **La verdad:** la nevera es el **Weapon Locker** (casillero de armas) y lo que hace es otra cosa, casi igual de rara: GUARDA un arma y la conserva para otra partida, incluso en OTRO mapa (TranZit, Die Rise y Buried; si el arma no existe en el otro mapa, te la cambia por otra). Y justo las armas con Pack-a-Punch NO se pueden guardar. ttzach lanza la granada: nada.
- **Prueba:** wiki Weapon_Locker («weapons… stored in the Weapon Locker in one map and taken out in another»; «Pack-a-Punched counterparts cannot be stored») · wiki TranZit («Fridge model BOII» = Weapon Locker) · ttzach `lr-qA28Mz9Y` 5:54-6:04 · **Confianza: ALTA.**
- **Clips:** `lr-qA28Mz9Y` **5:56** ✔ cuadro (flecha a la nevera al fondo) · **6:02** ✔ cuadro (la nevera blanca de cerca, con huella de mano) · **6:04** ✔.
- **Pegatinas:** nevera con candado, flecha «TranZit → Die Rise → Buried», icono de PaP tachado.
- **Cruce:** no sale en ningún video. (La Speed Cola de la granja de `cod_mandela3` es otra cosa).

### 16. Existía una «RUTA B» del autobús de TranZit (Black Ops 2)
- **El mito:** el cartel de la estación dice «Routes» con una A y una B. La comunidad juraba que, haciendo algo, el autobús tomaba una segunda ruta a otras zonas.
- **La verdad:** el autobús «repite su ruta en bucle indefinidamente» (wiki Bus): estación → Diner → granja → central eléctrica → Town, y vuelta. No hay ruta B; el cartel es decorado. ttzach y MrTLexify (~9:59) lo dan por desmentido.
- **Prueba:** wiki Bus («It repeats its looped route indefinitely») y TranZit § Bus Route · ttzach `lr-qA28Mz9Y` 5:46-5:54 · **Confianza: ALTA** (no existe) · el origen del cartel: MEDIA.
- **Clips:** `lr-qA28Mz9Y` **5:48** ✔ cuadro (el autobús con faros, de noche) · **5:50** ✔ cuadro (el cartel «Routes» de cerca) · **5:52** ✔ cuadro (el tablero con el mapa en la estación).
- **Pegatinas:** mapa de TranZit con UNA sola ruta en bucle; «RUTA B» tachada.
- **Cruce:** el puente de TranZit (`cod_mandela_zombies`) y el TranZit sin lava (`cod_zombies_eliminado`) son otros datos.

### 15. Los zombis se RÍEN en el game over de Buried… y años después ya no (espectador @Eldelosbonais38)
- **El mito (de un comentario):** al perder en Buried sonaba una risa; ahora, si vuelves a jugar, no está. ¿Lo quitaron en un parche?
- **La verdad (probable):** Buried NUNCA tuvo risa. La risa estaba en los game over de los primeros mapas de BO2 (TranZit: hay subidas que la quitan, «TranZit Game Over No Laugh» `QKDF0kezSkg`), y a partir de Die Rise los game over ya no la llevan. Rissole, que hizo versiones con risa añadida a mano, lo dice en su descripción: son «the game over songs that didn't use a laugh (everything after Die Rise)» (`tK4BfMJC54A`, 345 k). Los videos de «Buried con risas» que circulan son ediciones de fans (S115Br `WqBt9aS9zJY`, 2022). Tu memoria mezcló el game over de TranZit con el de Buried… o viste la versión editada.
- **Prueba:** descripción de Rissole `tK4BfMJC54A` · subidas tempranas del tema de Buried: Louis Harris `LOoNFYwVAnY` (28-jul-2013) y Tommy Gunstone `aumBhwK_a-E` (2014) · edición de fans `WqBt9aS9zJY` · **Confianza: MEDIA** (falta una grabación del game over DENTRO del juego de 2013; ver D: comprobación con Whisper).
- **Clips:** sin cuadro de juego ✔ (todas las subidas son pantalla fija con el audio). Usar pantalla de Buried propia (MG) + audio de `LOoNFYwVAnY` 0:00-0:23 ≈ (sin risa) frente a `WqBt9aS9zJY` ≈ (con risa añadida).
- **Pegatinas:** pantalla «GAME OVER», calavera riéndose tachada, «2013 vs 2022».
- **Cruce:** la risa de Samantha en el anuncio del Fire Sale (`cod_zombies_eliminado`) es otra cosa; no repite.

### 14. Double Tap hacía el DOBLE de daño (World at War / Black Ops 1)
- **El mito:** «Double Tap = doble tiro = doble daño». Por eso era obligatoria.
- **La verdad:** el Double Tap original solo sube la CADENCIA un 33 %: no toca el daño, y gasta el cargador antes (de ahí el otro mito de que «desperdicia munición», Shoumei 3:21). El que duplica las balas es **Double Tap 2.0**, que llegó con Black Ops 2. Y en Black Ops 6 volvió a la versión original de solo cadencia.
- **Prueba:** wiki Double_Tap_Root_Beer, líneas 26, 31 y 36 · Shoumei `MFZqT1O93r4` 3:21 · **Confianza: ALTA.**
- **Clips:** `VLp1bWgBjEY` **1:20** ✔ cuadro (BO1, disparando en Five) · **3:00** ✔ cuadro (Kino der Toten, recibidor limpio) · **0:40** ✔ cuadro (su gráfico «+33% fire rate»: rehacerlo como MG propio, no capturar).
- **Pegatinas:** botella de Double Tap, velocímetro «+33 %», «×2» tachado → «×2 desde BO2».
- **Cruce:** `cod_mandela` y `cod_mandela2` hablaron de DÓNDE estaba la máquina (Origins, Ascension), nunca de lo que hacía.

### 13. Deadshot Daiquiri te da más daño a la cabeza (Black Ops 1-3)
- **El mito:** la perk del «tiro a la cabeza» multiplica el daño de los headshots.
- **La verdad:** no sube el daño (solo en Call of Duty: Mobile). Lo que hace es reducir la dispersión un 35 %, quitar el balanceo al apuntar y mover el AUTO-APUNTADO del pecho a la cabeza. Por eso en PC, donde no hay auto-apuntado con ratón, Black Ops 1 la vendía a **1000 puntos en vez de 1500**: «to compensate for the lack of aim assist». Y el truco de activar y desactivar el auto-apuntado 5 veces para que funcione con ratón: falso (ttzach).
- **Prueba:** wiki Deadshot_Daiquiri, líneas 23 y 25 · ttzach `lr-qA28Mz9Y` 3:10-3:20 · Rabbit Hole `PUoDc57ZLdw` 22:43 · **Confianza: ALTA.**
- **Clips:** `lr-qA28Mz9Y` **3:16** ✔ cuadro (la máquina de Deadshot de cerca, con su reloj y rayo) · **3:18** ✔ · **3:12** ✔ cuadro (menú con «Target Assist»: tiene texto en inglés, solo de fondo).
- **Pegatinas:** retícula sobre cabeza, «1500 → 1000 en PC», imán del auto-apuntado subiendo del pecho a la cabeza.
- **Cruce:** Deadshot no sale en ningún video del canal.

### 12. «No recojas los Max Ammo: guárdalos para después» (todos los Treyarch)
- **El mito:** si dejas que el Max Ammo desaparezca, el juego te lo «guarda» y te lo vuelve a dar cuando lo necesites.
- **La verdad:** los potenciadores van en ciclo y cuentan en cuanto APARECEN, no cuando los recoges. Si no lo coges, lo pierdes; desaparecen a los ~30 s (parpadean desde los 20). Además, en BO2 hay un máximo de 4 potenciadores por ronda (salvo jefes, Origins). En la charla de «hoaxes» `f8dzOFPCLpQ` 4:15-6:14 admiten que se lo creyeron hasta Black Ops 3, «until… some developer who is making custom maps» se lo aclaró.
- **Prueba:** wiki Power-Ups, líneas 10 y 16 · ttzach `lr-qA28Mz9Y` 3:31-3:38 · MrTLexify `dT1JZ5-LBc4` ~5:51 · **Confianza: ALTA.**
- **Clips:** `lr-qA28Mz9Y` **3:32** ✔ cuadro (Max Ammo flotando sobre la lava de Town) · **3:34-3:36** ✔ cuadro (lo deja pasar) · **3:38** ✔.
- **Pegatinas:** lata de Max Ammo con cronómetro «30 s», ruleta con las casillas que se van tachando.
- **Cruce:** `cod_mandela3` usó la imagen de la lata de Max Ammo para otro punto; la regla del ciclo no salió. Comparte fuente con el n.º 18: separarlos en el orden (18 y 12) y no repetir la explicación completa (en el 18 basta «no depende del mono»).

### 11. La escalera de Kino der Toten lleva a una Wunderwaffe escondida (Black Ops 1)
- **El mito:** junto al escenario de Kino hay una escalera que no se puede subir. Arriba, decían, esperaba una Wunderwaffe DG-2 secreta.
- **La verdad:** la escalera es decorado y no sube a ninguna parte. ttzach y MrTLexify vuelan con no-clip hasta la pasarela: vacía, «there's also no Wonder Waff». Rabbit Hole lo cuenta como uno de los grandes mitos del patio (2:28-3:34).
- **Prueba:** ttzach `lr-qA28Mz9Y` 4:42-4:54 · MrTLexify `dT1JZ5-LBc4` 7:29-8:41 · Rabbit Hole `PUoDc57ZLdw` 2:28 · **Confianza: ALTA.**
- **Clips:** `lr-qA28Mz9Y` **4:44** ✔ cuadro (la escalera con flecha roja) · **4:48-4:50** ✔ cuadro (la pasarela de arriba, vacía) · **4:54** ✔ cuadro (pasarela metálica). NO usar **4:46** (una Wunderwaffe pegada encima como montaje).
- **Pegatinas:** Wunderwaffe con signo de interrogación que se borra, escalera con «sin salida».
- **Cruce:** la cámara y la canción de Kino (`cod_mandela_zombies`) son otros puntos.

### 10. PhD Flopper está en Die Rise y se puede conseguir (Black Ops 2)
- **El mito:** desde el ascensor del inicio de Die Rise se ve una máquina de PhD Flopper al fondo de un pasillo. Todo el mundo buscaba la forma de llegar.
- **La verdad:** se ve, pero no se puede comprar: está fuera de alcance y el mapa nunca la habilitó. Los videos de 2013 «Fixing the spawn elevator (getting PhD Flopper?)» terminaban sin ella.
- **Prueba:** wiki Die_Rise, líneas 157 y 333 · Rabbit Hole `PUoDc57ZLdw` 21:32 · KommunityKOD `OsT6urxja6c` (18 k) · **Confianza: ALTA.**
- **Clips:** `wH9SNcCwE14` **2:00** ✔ cuadro (pasillo con la máquina al fondo + recuadro con la PhD de cerca) · **2:10-2:20** ✔ · **1:50** ✔ cuadro (el pasillo). Logo «TGJ» abajo a la derecha: recortar. `OsT6urxja6c` **0:30** ✔ cuadro (el ascensor del inicio).
- **Pegatinas:** botella de PhD con candado, flecha «tan cerca y tan lejos».
- **Cruce:** la PhD salió en `cod_mandela` (zona del faro de Origins), no en Die Rise.

### 9. «FEAR TEDDY»: el mensaje oculto en los nombres de los DLC (Black Ops 1 y 2)
- **El mito:** con la primera letra de los 4 DLC de Black Ops 1 sale **FEAR**: First Strike, Escalation, Annihilation, Rezurrection. Con la ÚLTIMA letra de los mapas de Black Ops 2 (sin contar Nuketown) salía **TEDD…**: TranziT, Die RisE, Mob of the DeaD, BurieD. Faltaba una «Y». La comunidad hispana lo hizo viral (Psichomantis/Yelko, junio 2013) y se esperaba un mapa final terminado en Y: «témele al osito».
- **La verdad:** el último mapa fue **Origins**: termina en S. FEAR TEDDS. JuggerWicho lo cuenta como teoría falsa «titán» (4:36-5:08). El acrónimo de BO1 es real; el mensaje, una casualidad.
- **Prueba:** nombres oficiales de los DLC (wiki: páginas First_Strike, Escalation, Annihilation, Rezurrection) · JuggerWicho `tqcOOZ_wU-s` 4:36 · **Confianza: ALTA.**
- **Clips:** `Qwv09QPEW_I` **0:48** ✔ cuadro (la lámina «FEAR / TEDDY» con los 8 nombres; marca «PsichomantisDark»; mejor rehacerla como MG propia) · **1:36** ✔ cuadro (pared con escritos de Verrückt, de fondo). NO usar **3:00-3:12** (Samantha niña con el osito).
- **Pegatinas:** las letras cayendo una a una, «Y» que se convierte en «S» de Origins, osito.
- **Cruce:** el DLC 5 (otra teoría falsa) ya salió en `cod_zombies_eliminado`; FEAR TEDDY no.

### 8. Der Riese escondía el Type 99 y una escopeta recortada (World at War)
- **El mito:** la lista de armas de Der Riese incluía dos que nadie encontraba (el **Type 99** y la **escopeta recortada**). Se decía que salían al terminar el «escondite» de la Fly Trap: disparar al panel con un arma mejorada y encontrar ositos por el mapa.
- **La verdad:** la Fly Trap solo da un LOGRO («Elevate Your Senses!»); los ositos con Bowie y Juggernog son decorado. El Type 99 nunca estuvo: en los archivos quedó su nombre mejorado, **«The Eviscerator»**, que solo aparece si fuerzas el Arisaka por consola en PC. El machinima de 2008 `gqKW0Vakgbk` lo resume: hizo el escondite «over and over» y «still no type 99 or sawed off shotgun». Bonus: el «osito en la Luna» que juraban ver, tampoco.
- **Prueba:** wiki Fly_Trap (líneas 3-8) y Arisaka (línea 51) · `gqKW0Vakgbk` 0:19-3:47 · **Confianza: ALTA.**
- **Clips:** `gqKW0Vakgbk` **1:36** ✔ cuadro (osito con cuchillo en la ventana) · **1:52-1:56** ✔ cuadro (osito con botella de Juggernog en la jaula) · **2:48** ✔ cuadro (la Luna eclipsada que vigilaban). Cuadros de 2008 en baja calidad.
- **Pegatinas:** Type 99 y recortada en silueta con «?», logro «Elevate Your Senses!», osito.
- **Cruce:** el Wunderwaffe 24 y los Type 100 (suplente) son otros puntos.

### 7. La Olympia de BO2 te daba una RAY GUN (Black Ops 2) — VERDAD
- **El mito:** «hay un truco: compras la Olympia de la pared y te sale una Ray Gun». Sonaba a mentira de patio.
- **La verdad:** ERA VERDAD. Es una perk persistente oculta de TranZit, Die Rise y Buried: mata al menos 5 zombis seguidos sin tiros a la cabeza, sin cuchillo y sin reparar barreras, y no hayas pasado NUNCA de la ronda 10 en un mapa de BO2. La Olympia de la pared te da una Ray Gun por el mismo precio. Se pierde al llegar a la ronda 10. Ni los youtubers sabían cómo iba: NoahJ456 dio requisitos equivocados (`ItgjmNZgxjA`).
- **Prueba:** wiki Persistent_Upgrades, líneas 96-102 · `ItgjmNZgxjA` (463 k) · **Confianza: ALTA.**
- **Clips:** `ItgjmNZgxjA` **1:04** ✔ cuadro (brillo verde y Ray Gun en mano) · **1:12** ✔ · **1:20** ✔. NO usar desde **1:52** (cartel con su cara).
- **Pegatinas:** escopeta Olympia → Ray Gun, contador «5 bajas», «ronda 10» en rojo.
- **Cruce:** la Ray Gun de la campaña de WaW (`cod_mandela_zombies`) es otra; la persistente de Jugg no se usa.

### 6. Los rituales de la caja para sacar la Ray Gun (World at War / Black Ops 1)
- **El mito:** disparar al «?» de la caja, acuchillarla 4 veces, girar, tirarse o «hablar con tu mamá» (bromean en `f8dzOFPCLpQ` 1:48-2:26) para que salga la Ray Gun. Hubo videos de millones: «Ray Gun every time» de cheatlikeachamp `rjxXVBvos7E` (2,1 M, 2011).
- **La verdad:** la caja no mira lo que haces. Lo que sí tiene son reglas que nadie sabía: el **osito nunca sale en los 3 primeros usos** de la caja en un sitio; del 4.º al 7.º hay un 15 % de osito, luego 30 % y 50 %. Y en Shi No Numa la Ray Gun NO puede salir hasta que la caja se mueve. ttzach (7:16-7:23) y MrTLexify (12:18) acuchillan la caja 4 veces: nada.
- **Prueba:** wiki Mystery_Box, líneas 102 y 226 · ttzach `lr-qA28Mz9Y` 7:14 · MrTLexify `dT1JZ5-LBc4` 12:18 · Shoumei `MFZqT1O93r4` 1:28-3:21 · **Confianza: ALTA.**
- **Clips:** `rjxXVBvos7E` **0:20** ✔ cuadro (la caja abierta con el «?» en Ascension) · **0:24** ✔ (marca «GAWLEY HD»: recortar).
- **Pegatinas:** caja con contador «1-2-3: sin osito», porcentajes 15/30/50 %, Ray Gun.
- **Cruce:** el truco del cuchillo fue SUPLENTE no emitido de `cod_mandela_zombies`. Aquí entra con el dato nuevo (regla del osito y Shi No Numa); no repetir la frase de aquel guion.

### 5. Hay un PERRO en la Luna (Black Ops 1 → Black Ops 3)
- **El mito:** «en Moon, si haces algo, aparece un perro astronauta». En Black Ops 1 nunca salió y se dio por falso.
- **La verdad:** en la versión de Moon de Black Ops 3 (Zombies Chronicles) se volvió VERDAD: mata a un perro infernal en Area 51, dispara a todos los ositos de la caja… y aparece el perro del espacio. Treyarch convirtió el bulo en pascua.
- **Prueba:** wiki Moon, línea 244 · Rabbit Hole `PUoDc57ZLdw` 18:28-19:14 · hoaxes `f8dzOFPCLpQ` 35:33 · **Confianza: ALTA.**
- **Clips:** `F38oDZd6DX0` **0:00-0:45** ✔ cuadro · **3:45-5:00** ✔ cuadro (logo «DALEK» arriba a la derecha). NO usar **1:15** (puerta con símbolo de cruz).
- **Pegatinas:** perro con casco, ositos de la caja tachándose uno a uno.
- **Cruce:** los perros de Five y de WaW (otros videos) no tienen que ver.

### 4. Marlton está ENCERRADO en el búnker de Nuketown (Black Ops 2 → Black Ops 4)
- **El mito:** en Nuketown Zombies hay una escotilla de búnker que no se abre. Si la acuchillas, se oye a alguien dentro. Se decía que era Marlton (de TranZit) y que algún día se podría entrar.
- **La verdad:** VERDAD a medias en 2012 y entera en 2018: al acuchillar la puerta se oye a Marlton (wiki), y el búnker no se abrió hasta **Alpha Omega** de Black Ops 4, donde se entra y a Marlton se le oye dentro durante la misión de construir a A.D.A.M.
- **Prueba:** wiki Nuketown_Zombies, línea 144 · wiki Alpha_Omega, línea 31 · Rabbit Hole `PUoDc57ZLdw` 6:13-7:14 · **Confianza: ALTA.**
- **Clips:** `u8XudpKsy4Q` **2:00** ✔ cuadro (la escotilla del búnker) · **2:48** ✔ (lleva subtítulos quemados en inglés: solo si se tapan). Alpha Omega: `l-39eQi0naU` **1:15** ✔ cuadro (escaleras del búnker por dentro, en recuadro con marco y subtítulos en español: recortar al recuadro) · **2:30** ✔.
- **Pegatinas:** escotilla con candado → abierta, «2012 → 2018», ondas de voz saliendo de la puerta.
- **Cruce:** `cod_mandela3` usó Alpha Omega por los maniquíes y las casas de colores, no por el búnker.

### 3. En Ascension había teléfonos en los que se OÍA algo (espectador) — VERDAD
- **El mito (de un comentario):** «en Ascension había un teléfono rojo donde se podía escuchar…». Mucha gente lo recuerda a medias y otros lo daban por inventado.
- **La verdad:** VERDAD. En el Ascension de Black Ops 1 hay 3 teléfonos rojos que suenan cada 2-5 minutos (120-300 s). Si contestas, oyes a los personajes de **Five** desde el Pentágono: Kennedy pidiendo frijoles para la sopa («Need some beans for the chowder here!»), Nixon disparando y aullando, Castro: «Come to me, the revolution dies without Fidel Castro». El giro: en la versión de Black Ops 3 las llamadas cambian y se oye a los Ultimis atrapados en Call of the Dead (Nikolai, Dempsey); y los teléfonos sirven para encender la canción «Not Ready to Die».
- **Prueba:** wiki Ascension, líneas 240 y 252-255 · JohnyJ25 `Vd6eEvV2vXM` (111 k) · **Confianza: ALTA.**
- **Clips:** `6twqOolwhTA` (BO1, Syndicate, 315 k) **0:06** ✔ cuadro y **0:30** ✔ cuadro (el teléfono rojo) · `Vd6eEvV2vXM` (BO3) **4:00** ✔ cuadro (teléfono) · **3:00** ✔ (pequeño).
- **Pegatinas:** teléfono rojo sonando, retratos de Five (sin caras reales en pantalla grande: usar ilustración del juego), mapa de Ascension con los 3 teléfonos.
- **Audio:** ver D (llamada original y versión BO3).
- **Cruce:** los teléfonos de Verdansk (`cod_misterios`) abrían un búnker; estos son una llamada de otro mapa. Five en otros videos: Nixon desmayado y los perros, nunca el teléfono.

### 2. La SALIDA SECRETA de Kino der Toten en la ronda 50 (Black Ops 1 → Cold War)
- **El mito:** el video «Black Ops Zombie Lvl50 with the Secret Exit!!!!!!» de Asyali80 (20-ene-2011) tiene **5,1 millones de vistas**. Prometía que, al llegar a la ronda 50 de Kino y seguir unos pasos, escapabas del mapa. JuggerWicho lo llama la teoría falsa «con más víctimas» (1:07-2:23).
- **La verdad:** la «salida» era morir en el fuego: en el video, en la ronda 50, se mete en las llamas y sale **«GAME OVER – You Survived 50 Rounds»**. Ningún mapa de aquella época tenía salida. El giro: Treyarch la hizo real nueve años después. En Black Ops Cold War existe **Exfil**: en Die Maschine se activa desde la ronda 10 y un helicóptero te saca.
- **Prueba:** `ICGVewBx0xU` (5.135.747 vistas; descripción: «Kino der toten my highest level») · JuggerWicho `tqcOOZ_wU-s` 1:07 · wiki Exfil, línea 19 · **Confianza: ALTA.**
- **Clips:**
  - `ICGVewBx0xU` **4:40** ✔ cuadro (Kino en ronda 49) · **11:16** ✔ cuadro (las llamas, ronda 50) · **11:28-11:40** ✔ cuadro («GAME OVER You Survived 50 Rounds»), PERO con una bandera nazi arriba a la derecha: recortar o tapar.
  - Exfil: `4VFugZ9kSOA` **0:20** ✔ cuadro (el helicóptero) · **1:20** ✔ (cuenta atrás del exfil); marca «ULTERIOR COVERT» arriba al centro.
- **Pegatinas:** contador de vistas «5.135.747», puerta «EXIT» que se convierte en «GAME OVER», helicóptero.
- **Cruce:** ninguno de los videos tocó la salida de Kino ni el Exfil.

### 1. Ronda 163: los zombis «se curan» y vuelven a morir de un tiro (World at War / Black Ops 1 → Black Ops 4)
- **El mito:** «si llegas a la ronda 160 y pico, hay rondas insta-kill». Sonaba a cuento de foro.
- **La verdad:** VERDAD, y por un error de código. La vida de los zombis sube **×1,1 por ronda** desde la ronda 10 (ronda 10 = 1.045; ronda 58 = más de 100.000; ronda 83 = más de un millón; ronda 162 = más de 2.000 millones). En la ronda 163 la vida de los zombis supera el tope de 2.147.483.647, se vuelve negativa (−2.055.760.018) y el juego, que no deja nacer zombis con vida negativa, los saca con la vida de la ronda 1. Las rondas fáciles alternan hasta la 185 y luego cambia el patrón. Black Ops 2 y 3 lo «arreglaron» poniendo un tope en la ronda 162. En World at War las rondas de perros retrasan la cuenta y llega más tarde (~220-230 en Shi No Numa y Der Riese, MEDIA). Y Black Ops 4 lo recupera en modo hardcore, con efectos aún más raros: con vida negativa la Thundergun vuelve invisibles a los zombis y la nuke no los mata.
- **Prueba:** MrJzM `LJLXM0TQ8UQ` (81 k) 0:24-2:52 (todas las cifras dichas en voz, 0:38-2:06) · Luke `gwPPLEMZM-g` 0:08-1:16 (la lista de rondas insta-kill de Jaybird) · wiki Zombies_(Treyarch), línea 81 · **Confianza: ALTA.**
- **Clips:** `LJLXM0TQ8UQ` **0:12** ✔ cuadro (Moon, ronda 162) · **0:36** ✔ cuadro (ronda 163) · **1:48** ✔ cuadro (gráfico «2,147,483,647») · **2:24** ✔ cuadro (horda en la ronda 163 cayendo de un tiro). Lleva chat de Twitch encima: recortar.
- **Pegatinas:** contador de vida que gira como un cuentakilómetros y se pasa a negativo, «163» enorme, M1911 matando de un tiro.
- **Cruce:** no sale en ningún video.

---

### Orden final (el que va al guion, 20 → 1)
| Puesto | Mito | Juego / mapa | Veredicto | Confianza | Clip principal | Cita audio |
|---|---|---|---|---|---|---|
| 20 | La Time Bomb abre Buried gratis | BO2 Buried | VERDAD | ALTA | `lr-qA28Mz9Y` 4:04 ✔ | no |
| 19 | Matar al cerdo sube la dificultad | BO1 Five | FALSO | ALTA | `lr-qA28Mz9Y` 2:04 ✔ | no |
| 18 | Mono en la ventana = Max Ammo | WaW/BO3 Shi No Numa | FALSO | ALTA | `lr-qA28Mz9Y` 5:18 ✔ | no |
| 17 | Nevera de la granja = PaP | BO2 TranZit | FALSO (era casillero entre mapas) | ALTA | `lr-qA28Mz9Y` 6:02 ✔ | no |
| 16 | Ruta B del autobús | BO2 TranZit | FALSO | ALTA | `lr-qA28Mz9Y` 5:50 ✔ | no |
| 15 | Risa del game over de Buried (espectador) | BO2 Buried | FALSO (probable) | MEDIA | MG + audio `LOoNFYwVAnY` ≈ | sí (sin risa) |
| 14 | Double Tap = doble daño | WaW/BO1 | FALSO (+33 % cadencia; ×2 desde BO2) | ALTA | `VLp1bWgBjEY` 3:00 ✔ | no |
| 13 | Deadshot = más daño a la cabeza | BO1-BO3 | FALSO (auto-apuntado; 1000 en PC) | ALTA | `lr-qA28Mz9Y` 3:16 ✔ | no |
| 12 | Guardar los Max Ammo | todos | FALSO (ciclo) | ALTA | `lr-qA28Mz9Y` 3:32 ✔ | no |
| 11 | Wunderwaffe sobre la escalera | BO1 Kino | FALSO | ALTA | `lr-qA28Mz9Y` 4:44 ✔ | no |
| 10 | PhD Flopper conseguible | BO2 Die Rise | FALSO (se ve, no se compra) | ALTA | `wH9SNcCwE14` 2:00 ✔ | no |
| 9 | FEAR TEDDY | BO1/BO2 | FALSO (Origins) | ALTA | `Qwv09QPEW_I` 0:48 ✔ | no |
| 8 | Type 99 y recortada en Der Riese | WaW Der Riese | FALSO (solo logro; «Eviscerator» en archivos) | ALTA | `gqKW0Vakgbk` 1:52 ✔ | no |
| 7 | Olympia → Ray Gun | BO2 | VERDAD | ALTA | `ItgjmNZgxjA` 1:04 ✔ | no |
| 6 | Rituales de la caja | WaW/BO1 | FALSO (regla del osito) | ALTA | `rjxXVBvos7E` 0:20 ✔ | no |
| 5 | Perro en la Luna | BO1 → BO3 | SE VOLVIÓ VERDAD | ALTA | `F38oDZd6DX0` 0:30 ✔ | no |
| 4 | Marlton en el búnker | BO2 → BO4 | VERDAD | ALTA | `u8XudpKsy4Q` 2:00 ✔ | sí (≈, ver D) |
| 3 | Teléfonos de Ascension (espectador) | BO1/BO3 | VERDAD | ALTA | `6twqOolwhTA` 0:06 ✔ | sí (ver D) |
| 2 | Salida secreta de Kino (5,1 M vistas) | BO1 → Cold War | FALSO → real con Exfil | ALTA | `ICGVewBx0xU` 11:16 ✔ | no |
| 1 | Ronda 163 insta-kill (tope de 32 bits) | WaW/BO1 → BO4 | VERDAD | ALTA | `LJLXM0TQ8UQ` 2:24 ✔ | no |

Juegos: WaW (18, 14, 8, 6, 1) · BO1 (19, 14, 13, 11, 9, 6, 5, 3, 2, 1) · BO2 (20, 17, 16, 15, 10, 9, 7, 4) · BO3 (18, 5, 3) · BO4 (4, 1) · Cold War (2) · BO6 (dato en el 14). Mapas: Five, Shi No Numa, TranZit, Buried, Kino der Toten, Die Rise, Der Riese, Moon, Nuketown/Alpha Omega, Ascension, Die Maschine.
19 de 20 con al menos un ✔ cuadro; el n.º 15 va con MG propio (la prueba es de audio). Alternan FALSO y VERDAD: 20, 7, 5, 4, 3 y 1 son verdad (o se volvieron verdad).

### Suplentes (por si alguno no cuaja)
1. **Los zombis gritan «Sam»** (WaW/BO1/BO2) — VERDAD: la wiki Zombie (línea 408) dice que gritan «Sam» al atacar y «Monkey» ante la Monkey Bomb; Rabbit Hole 19:22. Falta clip con audio ✔ (buscar con Whisper sobre una partida limpia). ALTA (dato) / clip ≈.
2. **Speed Cola reconstruye barreras más rápido** (BO1/BO3) — DISPUTADO: la wiki dice que sí; MrJzM `leTmjJhOU2M` 2:20-4:40 mide ~6 s con y sin ella (solo acelera la animación de la tabla); ttzach (6:38) lo da por «parcialmente confirmado». MEDIA.
3. **MARS** (BO2): Marlton, Abigail (Misty), Russman y Samuel = «MARS», así que habría un mapa en Marte. Falso (JuggerWicho 2:38-3:19). ALTA, sin clip de juego útil.
4. **La puerta secreta de la bolera de Town** (BO2): no se abre en el juego oficial; solo en un mapa custom de BO3 (ttzach 5:26-5:36 ≈; MrTLexify ~9:26). OJO: no usar cuadros del mapa custom. ALTA.
5. **El Hacker va más rápido si saltas** (BO1, Five/Ascension/Moon): falso; lo que sí lo acelera es Speed Cola (Rabbit Hole `PUoDc57ZLdw` 28:30). MEDIA, sin clip ✔.

### Descartados (con motivo)
- **M1911 en la caja de Mob of the Dead** (MrJzM, 1.051 tiradas): ya en la cabecera de `cod_mandela_zombies`.
- **Escudo de Richtofen, Thundergun, puntos por tirarse (y Double Points en Cold War), arrastrarse, Stamin-Up bajo el agua, Ray Gun Mark II sin DLC:** todo repetido (ver cabecera).
- **DLC 5 de BO2, Zombies Chronicles 2, «colección de zombis», Facciones de BO3:** repetido o no es del juego.
- **Hitler en la ronda 100 / pared de Der Riese** (hoaxes 22:12): suplente previo y símbolos.
- **Misty hija de Dempsey, Richtofen padre de Samantha:** lore sin prueba en el juego.
- **Viales rojos de Der Riese = «Super Jugg»** y **interruptor de Kino acuchillado = suerte** (Rabbit Hole): no encontré fuente que los desmienta con prueba grabada.
- **Peter McCain en la ronda 100 de Shi No Numa** (hoaxes 21:29): glitch de nicho.
- **Nombres del Apothicon Servant según el personaje** (MrJzM): error de la wiki, de nicho y BO3 ya cubierto.
- **Nombres sueltos confirmados de nicho** (Leroy en la jaula, diana de Buried, claymores infinitas, bastones de Origins, Sliquifier y el letrero de Die Rise, Jet Gun que atrae potenciadores): ciertos, pero glitches que el jugador normal no se creyó como mito.
- **Excavadora que mata al astronauta en Moon** (CodeNamePizza): confirmado, de nicho.
- **Ray Gun dorada / bulos de pascuas falsas** (Shoumei 5:18-6:35): sin prueba concreta citable.

---

## C. IDEAS PARA EL GANCHO (~25 s)
1. **«Cinco millones de personas cayeron»** (la mejor): contador de vistas subiendo hasta «5.135.747» sobre Kino en ronda 49 (`ICGVewBx0xU` 4:40). Voz: «En 2011, cinco millones de personas vieron cómo escapar de Kino der Toten en la ronda 50. Así terminaba». Corte seco a las llamas (11:16) y a «GAME OVER» (11:28, recortado sin la bandera). Remate rápido de 1 s por plano: el teléfono rojo de Ascension (`6twqOolwhTA` 0:06), el perro de la Luna (`F38oDZd6DX0`), el gráfico «2,147,483,647» (`LJLXM0TQ8UQ` 1:48). Cierre: «Veinte mitos de los Zombies que te creíste. Y algunos… eran verdad».
2. **«El número que rompe el juego»:** cuentakilómetros de vida de zombi (MG nueva) subiendo ×1,1 por ronda hasta 2.147.483.647 y dando la vuelta a negativo; horda de la ronda 163 cayendo con la pistola. «Lo arreglaron… y en Black Ops 4 lo devolvieron».

## D. SONIDOS QUE HAY QUE OÍR CON LA VOZ CALLADA
**Whisper `medium.en` sin VAD (12-dic, 09:11; salida en `C:\Users\jaire\AppData\Local\Temp\claude\s\544625099896\scratchpad\mitos\citas.txt`):**
- `Vd6eEvV2vXM`: la narración del youtuber marca los tramos de juego. Termina de presentar la grabación original a los 0:30 («this is what it sounded like») y vuelve a hablar en 0:43. Nikolai suena entre 2:50 y 3:09 («you can hear Nikolai on the other end»). Dempsey suena entre 3:43 y 4:10. Whisper NO transcribe las voces del auricular (calidad muy baja): los tramos están ✔, pero la frase hay que oírla antes de citarla.
- `6twqOolwhTA`: Whisper no saca frases del teléfono en 0:00-1:24 (solo la despedida del youtuber en 1:00). Usar el cuadro, no la cita.
- Buried (`LOoNFYwVAnY`, `aumBhwK_a-E`, `3F2F-hN0DeM`) y TranZit/edición (`QKDF0kezSkg`, `WqBt9aS9zJY`): Whisper no detecta risa en ninguno, son alucinaciones tipo «Thanks for watching». NO concluyente: el n.º 15 sigue en MEDIA y hay que oír los dos tramos.
- Falta pasar `mNG5N0Rcfss:0-48` (Marlton desde el búnker; el audio ya está en `aud/`).

| N.º | Qué se oye | Video | Segundo |
|---|---|---|---|
| 3 | Llamada del teléfono rojo de Ascension (BO1): Five al aparato | `6twqOolwhTA` | ≈ 0:00-1:24 (Whisper no saca frase: solo imagen) |
| 3 | Llamada original grabada / Nikolai / Dempsey (BO3) | `Vd6eEvV2vXM` | 0:30-0:43 · 2:50-3:09 · 3:43-4:10 ✔ tramo (la frase hay que oírla) |
| 4 | Marlton desde el búnker de Nuketown | `mNG5N0Rcfss` (48 s) | ≈ (pendiente) |
| 15 | Tema del game over de Buried sin risa (2013) frente a la edición con risa (2022) | `LOoNFYwVAnY` / `WqBt9aS9zJY` | ≈ 0:00-0:23 (Whisper no concluyente: oír) |

## E. Notas para producción
- **Voz de youtuber (usar solo la imagen):** todos los videos de myth busting (`lr-qA28Mz9Y`, `dT1JZ5-LBc4`, `PUoDc57ZLdw`, `leTmjJhOU2M`, `LJLXM0TQ8UQ`, `VLp1bWgBjEY`), y los españoles (`tqcOOZ_wU-s`, `MFZqT1O93r4`, `Qwv09QPEW_I`, `l-39eQi0naU`).
- **Texto grande en inglés que hay que recortar o tapar:**
  - `lr-qA28Mz9Y`: rótulo blanco arriba a la izquierda en TODOS los cuadros («MYTH… CONFIRMED/BUSTED», «NEXT ROUND»), más flechas rojas de edición;
  - `VLp1bWgBjEY` 0:40 («+33% fire rate») y 2:00 (captura de Reddit);
  - `u8XudpKsy4Q` 0:48, 1:24 y 2:48 (subtítulos quemados).
- **Facecam, logos y overlays:**
  - `u8XudpKsy4Q`: facecam 0:00-0:12 y desde 3:12;
  - `LJLXM0TQ8UQ`: chat de Twitch;
  - `F38oDZd6DX0`: logo «DALEK»;
  - `rjxXVBvos7E`: «GAWLEY HD»;
  - `wH9SNcCwE14`: logo «TGJ»;
  - `4VFugZ9kSOA`: «ULTERIOR COVERT»;
  - `Qwv09QPEW_I`: marca «PsichomantisDark»;
  - `l-39eQi0naU`: juego en recuadro con marco verde y subtítulos en español.
- **Tramos que NO se usan:**
  - `ICGVewBx0xU` **0:40** (bandera nazi grande), **11:28-11:40** (bandera pequeña arriba a la derecha: solo recortado), **10:00** y **11:46** (imágenes de imagen real / otro juego), desde **12:22** (rótulos verdes);
  - `Qwv09QPEW_I` **3:00-3:12** (Samantha niña) y **3:48** (osito de imagen ajena);
  - `l-39eQi0naU` **1:45-2:00** y **2:45** (figuras de otra escena), **3:15** (meme con cara);
  - `F38oDZd6DX0` **1:15** (puerta con cruz);
  - `ItgjmNZgxjA` desde **1:52** (cartel con cara del youtuber);
  - `lr-qA28Mz9Y` **4:46** (Wunderwaffe pegada con montaje), **1:58-2:02** (Cold War, puntos por tirarse: repetido);
  - `_HDZqb3YhTI` entero (cámara de móvil filmando la tele).
- **Mapas custom:** el interior de la bolera de Town (suplente 4) solo existe en un mapa custom de BO3: no usar esos cuadros.
- **Personajes reales de Five (Kennedy, Nixon, Castro, McNamara):** solo como modelos del juego y su voz de juego; nunca fotos reales.
- **Del espectador:** n.º 3 (teléfono de Ascension) y n.º 15 (risa de Buried, @Eldelosbonais38). Agradecer en pantalla con su nombre y SIN reutilizar ese comentario en otro punto (§R46).
