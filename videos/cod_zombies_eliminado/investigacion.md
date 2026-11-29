# Investigación: «Las 20 cosas ELIMINADAS de los Zombies de Call of Duty» (Expediente 141)

Fecha: 29-nov-2026 · Formato: cuenta regresiva de 20, ~15-16 min · Base: `videos/cod_mandela_zombies/investigacion.md` (formato) y la lista de excluidos del encargo. **No repite** nada de lo que ya salió: Thundergun en la taquilla de Five, Ray Gun en Little Resistance, Thundergun en Numbers, intro de Nacht, Ascension en blanco y negro, Quick Revive ×3, Tombstone en solitario, puente de TranZit, y todo lo de `cod_mandela_zombies`, `cod_misterios`, `cod_mandela`, `cod_mandela2` y `cod_mandela3` (por eso fuera: la «carne» y los modos Meat/Race, los chicles cortados de BO3 / Private Eye, el cambio de voz de Samantha en el tráiler de Origins, Extinction).
Variable del episodio: **«lo que nunca llegaste a ver»** (R46: secretos DE VERDAD). Cada puesto es algo que el jugador normal no vio jugando: está en archivos, builds filtradas, entrevistas o código.

**Cómo verifiqué:** wiki de CoD por su API (`callofduty.fandom.com/api.php?action=parse&page=Cut_Content/Call_of_Duty:_<juego>&prop=wikitext`) para las páginas de contenido cortado de WaW, BO1, BO2, BO3, BO4, Cold War, MW2019 y BO7, y las fichas de cada cosa (Amm-O-Matic, Juggernog, Sabertooth, Hellhound, Wunderwaffe DG-2, Engineer Zombie, Map Pack 4, Moon, Der Riese). **Código:** volcado de scripts y playlists de BO4 en GitHub (`ate47/bo4-source`) para el n.º 5. Reddit con el archivo **arctic-shift** (búsqueda por título, votos). Dos repasos largos en inglés como cruce: **Stanley557** «The COMPLETE History of Cut Content» (`qSaSUCzCA0c`, 414 k) y **MrDalekJD** «10 CANCELLED… Maps» (`B2JaUaY6ZyU`, 131 k). Frases con subtítulos automáticos (`yt-dlp --write-auto-subs`) y faster-whisper `small.en`. Cuadros en hojas de contacto a 320 px (ffmpeg sobre el flujo de `yt-dlp -g`).
**Confianza:** **ALTA** = fuente primaria (wiki con referencia, código, video oficial o un cuadro/audio del juego que revisé) · **MEDIA** = una fuente secundaria fiable o varias coincidentes · **BAJA** = un solo testimonio o sin comprobar.
**Clips:** «✔ cuadro» = miré el fotograma · «✔ audio» = segundo confirmado con subtítulos o Whisper · «≈» = video candidato con el segundo aproximado: confirmarlo en `bajar`.
**Violencia y tono:** nada de suicidio ni niños: «The Brat» (zombi niña cortado) queda FUERA. El Troll Zombie y el bosque de WWII (The Final Reich) solo con arte que no lleve símbolos nazis; ninguna bandera ni esvástica de Verrückt/WWII en pantalla.

---

## A. RANKING RECOMENDADO DE 20 (n.º 1 = el más impactante y demostrable)

### 20. La Amm-O-Matic: la máquina de munición que nunca se instaló
- **Qué era:** una quinta Perk-a-Cola para **Shi No Numa y Der Riese** (WaW): en vez de bebida, te rellenaba la munición, como un Max Ammo de pago.
- **Qué quedó en el juego final:** nada en el mapa. En los archivos sobreviven su textura («Fresh Lead») y las frases de los personajes al comprarla.
- **El dato que nadie sabe:** ni el propio Jason Blundell sabía de ella cuando se lo preguntaron; y Nikolai tiene grabada su reacción entusiasmada a una máquina que nunca vio.
- **Prueba:** https://callofduty.fandom.com/wiki/Amm-O-Matic («Amm-O-Matic is a cut Perk-A-Cola machine that was supposed to appear in Shi No Numa and Der Riese»; cita de Nikolai «An ammo machine! What a brilliant idea!») · Reddit https://www.reddit.com/comments/1nxy0ck/ (**612 votos**) · **Confianza: ALTA.**
- **Clip:** `sfi2-Egrhs8` **0:03-0:10** ✔ cuadro (la textura de la Amm-O-Matic; el video lleva texto superpuesto: recortar) · respaldo `6WVeDJSurGs` **0:12-0:28** ✔ audio.
- **Pegatinas:** la textura «Fresh Lead», silueta de Perk-a-Cola con interrogación, Nikolai, mapa de Shi No Numa y Der Riese, caja de munición.
- **Cita de audio:** «Max ammo machine… Genius… an ammo machine, what a brilliant idea!» / «Ah, this is a blessing from the Emperor» (`sfi2-Egrhs8` **0:06-0:15** ✔ audio Whisper) · «Ammo machine? What a wonderful idea!» (`6WVeDJSurGs` **0:12-0:28** ✔ audio).

### 19. El jingle ORIGINAL de Juggernog
- **Qué era:** una primera versión de la canción de Juggernog, guardada en los archivos de **Verrückt** (WaW), con otra letra y otra melodía (sobre la base de «Wending My Way»).
- **Qué quedó en el juego final:** el jingle que todos conocemos; el viejo nunca sonó en ninguna máquina.
- **El dato que nadie sabe:** la letra era casi un anuncio de autoayuda: «la vida es dura, a veces cruel… endurécete».
- **Prueba:** https://callofduty.fandom.com/wiki/Juggernog (letra del jingle cortado: «Life is hard, sometimes cruel, what to do? Toughen up, you know you should, but how to?… Jugger, Jugger, Jugger, Jugger, Jugger, Juggernog!») · **Confianza: ALTA.**
- **Clip:** `3VYstCbPr3M` (Black Ops Archivist, 45 k) **0:00-0:38** ✔ audio (el jingle entero) · **0:05-0:20** ✔ cuadro (la máquina roja en la sala).
- **Pegatinas:** máquina de Juggernog, notas musicales, rótulo con la letra traducida, Verrückt.
- **Cita de audio:** «Life is hard, sometimes cruel…» (`3VYstCbPr3M` **0:00-0:38** ✔ audio). Es música del juego: 3-5 s con la voz callada.

### 18. Sabertooth: la motosierra de Black Ops 1
- **Qué era:** un arma cuerpo a cuerpo de zombis de BO1, una **motosierra** con «cargador» de **999** y **999 000** de reserva, y una versión mejorada (Sabertooth 360).
- **Qué quedó en el juego final:** solo el modelo (sin textura) y sus animaciones en los archivos.
- **El dato que nadie sabe:** tenía hasta nombre para su versión del Pack-a-Punch, aunque nunca llegó a la caja.
- **Prueba:** https://callofduty.fandom.com/wiki/Sabertooth (arma cortada de BO1; munición 999 / 999 000; Sabertooth 360) · **Confianza: ALTA.**
- **Clip:** `nQOTiWkOmAY` (MrJaRni, mod) **0:40-1:40** ✔ cuadro (la motosierra verde en primera persona). **Cortar** el aviso legal (0:20) y el «SUBSCRIBE» (2:40). `9YalqqUbhyw` revisado: no se ve bien, no usar.
- **Pegatinas:** Sabertooth, «999» gigante, logo de BO1, Pack-a-Punch con interrogación.

### 17. La Fire Sale explicada por Samantha
- **Qué era:** un jingle de **Kino der Toten** (BO1) en el que Samantha explicaba qué hacía el power-up Fire Sale, como un anuncio de grandes almacenes.
- **Qué quedó en el juego final:** la Fire Sale con su musiquita, sin la explicación.
- **El dato que nadie sabe:** la caja «a diez dólares» y la risa con «Bye-bye!» al final.
- **Prueba:** https://callofduty.fandom.com/wiki/Cut_Content/Call_of_Duty:_Black_Ops («An unused Fire Sale jingle… had Samantha explain to the players what the power-up would do») · **Confianza: ALTA.**
- **Clip:** `oQ6Sf_TbQIY` **0:00-0:13** ✔ audio (la imagen es una estática del grupo de Five: poner encima la caja de Kino con Fire Sale).
- **Pegatinas:** icono de Fire Sale, caja misteriosa con etiqueta «$10», Samantha (modelo del juego), Kino.
- **Cita de audio:** «Attention zombie shoppers! Time for a fire sale until the music stops. Box rolls ten dollars at a convenient location near you.» (`oQ6Sf_TbQIY` **0:00-0:13** ✔ audio; risa 0:13-0:24 y «Bye-bye!»).

### 16. Blackout: el Avogadro, Brutus y el autobús de TranZit
- **Qué era:** el mapa de **Blackout** (BR de BO4) iba a tener enemigos de zombis más allá de los zombis normales: el **Avogadro** (el ente eléctrico de TranZit), **Brutus** (el guardia de Mob) en la zona de Alcatraz y el **autobús de TranZit** recorriendo el mapa.
- **Qué quedó en el juego final:** zombis comunes en zonas concretas; el Avogadro y Brutus quedaron en los archivos y solo se ven cargándolos con herramientas.
- **El dato que nadie sabe:** el propio David Vonderhaar (Treyarch) habló de ello en Twitter después del lanzamiento.
- **Prueba:** https://callofduty.fandom.com/wiki/Cut_Content/Call_of_Duty:_Black_Ops_4 (sección de Blackout) · tweet de Vonderhaar https://twitter.com/i/status/1269188798694354944 · **Confianza: MEDIA-ALTA** (wiki con referencia; el clip es de un datamine con pocas vistas).
- **Clip:** `tUzdoK6g1V4` (ate48, 302 vistas) **0:05** y **0:45** ✔ cuadro (el Avogadro eléctrico en el mapa de Blackout). Brutus y el autobús: sin clip; pegatina.
- **Pegatinas:** Avogadro, Brutus (modelo del juego), Tessie, mapa de Blackout con Alcatraz marcado.

### 15. Revelations: el cohete y la Llave de Invocación
- **Qué era:** un paso de Easter egg de **Revelations** (BO3) en el que había que **reparar un cohete** y **meter la Llave de Invocación** dentro.
- **Qué quedó en el juego final:** nada; solo cadenas de texto en el código: `rocket_panel_opened`, `rocket_repaired`, `summoning_key_packed`, `summoning_key_in_rocket`.
- **El dato que nadie sabe:** el final de la saga pudo incluir mandar la Llave en un cohete; las fuentes no coinciden en de qué mapa salía ese cohete (Stanley557 dice Ascension, COD Zombies HQ sugiere Der Eisendrache): **no afirmar cuál**.
- **Prueba:** COD Zombies HQ `DafBOYQ2bUI` (50 k), las cadenas en pantalla · Stanley557 `qSaSUCzCA0c` **32:20-33:00** lo confirma · **Confianza: MEDIA** (código visto en video, sin fuente oficial).
- **Clip:** `DafBOYQ2bUI` **1:20** ✔ cuadro (`rocket_panel_opened` / `rocket_repaired`) · **2:20** ✔ cuadro (`summoning_key_packed` / `summoning_key_in_rocket`). Lleva logo y voz: usar el cuadro del código, sin audio.
- **Pegatinas:** Llave de Invocación, cohete, las cuatro cadenas de código escritas como MG, logo de Revelations.

### 14. Perros infernales (y la Wunderwaffe) en «Five»
- **Qué era:** «Five» (BO1) iba a tener **rondas de perros** y probablemente la **Wunderwaffe DG-2**.
- **Qué quedó en el juego final:** ninguno de los dos; pero los cuatro personajes tienen grabadas frases matando perros.
- **El dato que nadie sabe:** JFK odia a los perros… y Nixon habla de su perro **Checkers**.
- **Prueba:** https://callofduty.fandom.com/wiki/Hellhound («Hellhounds were set to appear in "Five", since there are character response quotes… Nixon… refers to his dog Checkers») · https://callofduty.fandom.com/wiki/Wunderwaffe_DG-2 («There are also cut quotes for "Five" that hint that the Wunderwaffe DG-2 was going to be included») · la página de contenido cortado de BO1 cita el mismo video con `?t=213` · **Confianza: ALTA.**
- **Clip:** `XkMoingR1p0` (Zombies Library, 201 k) **3:36-3:40** ✔ cuadro (los archivos `vox_plr_0_kill_hellhound_0/2.wav` en pantalla) + audio.
- **Pegatinas:** perro infernal, JFK y Nixon (modelos del juego, nunca fotos reales), Wunderwaffe con interrogación, el Pentágono de Five.
- **Cita de audio:** JFK: «I hate dogs! That's for making me sneeze! Defecate in your own yard, ya ugly mutt! Now, play dead!» (`XkMoingR1p0` **≈3:35-3:44** ✔ audio Whisper, ±2 s).

### 13. Monty y el Hombre Sombra como anunciadores
- **Qué era:** en **Revelations** (BO3), el Doctor Monty y el Hombre Sombra grabaron las frases de los power-ups («Max ammo», «Insta-kill»…) como anunciadores.
- **Qué quedó en el juego final:** el anunciador demoníaco de siempre; sus versiones nunca sonaron.
- **El dato que nadie sabe:** los dos villanos del final de la saga tienen su propio «Ka-boom».
- **Prueba:** https://callofduty.fandom.com/wiki/Cut_Content/Call_of_Duty:_Black_Ops_III («both Doctor Monty and the Shadowman have lines as the Demonic Announcer. However, these files went unused») · **Confianza: ALTA.**
- **Clip:** `9_xkRjniIOk` (Shrimp, 29 s) **0:00-0:14** ✔ audio (una voz: Ka-boom, Bonus points, Carpenter, Double points, Fire sale, Insta-kill, Mini-gun, Max ammo) · **0:14-0:28** ✔ audio (la otra). Cuál es cuál **≈** (por el orden del título «Shadow Man & Dr. Monty», la primera sería el Hombre Sombra). La imagen es un rótulo: poner encima iconos de power-ups.
- **Pegatinas:** Monty y el Hombre Sombra (modelos del juego), iconos de power-ups, Revelations.
- **Cita de audio:** «Ka-boom» / «Max ammo» de cada uno (`9_xkRjniIOk` 0:00-0:28 ✔ audio).

### 12. El Ingeniero: el jefe que acabó siendo George Romero
- **Qué era:** un zombi enorme con una **llave inglesa**, el **Ingeniero**, pensado como jefe de un mapa de BO1 (Call of the Dead).
- **Qué quedó en el juego final:** el jefe de Call of the Dead fue George Romero con su lámpara; el Ingeniero solo aparece como jefe en **Dead Ops Arcade** (desde la ronda 22) y su modelo y sonidos siguen en los archivos.
- **El dato que nadie sabe:** el motivo del cambio nunca se confirmó oficialmente (no decir uno).
- **Prueba:** https://callofduty.fandom.com/wiki/Engineer_Zombie · https://callofduty.fandom.com/wiki/Cut_Content/Call_of_Duty:_Black_Ops · **Confianza: ALTA.**
- **Clip:** `_kH1SUFoCEI` (VsLon, 643 k) **0:18-0:56** ✔ cuadro (el Ingeniero en primera persona con su llave; subtítulos quemados arriba: recortar) · sonidos `EnL3ksp_KCk` **0:00-0:11** ≈ («engineer spawn»).
- **Pegatinas:** el Ingeniero, la llave inglesa, Romero de Call of the Dead (modelo del juego), Dead Ops Arcade.

### 11. Tessie se iba a estrellar DENTRO de la pirámide
- **Qué era:** en **Ashes of the Damned** (BO7), el autobús Tessie iba a chocar contra la pirámide.
- **Qué quedó en el juego final:** no ocurre; lo cortaron por memoria («pushing the limits») y porque habría que rehacer Lakewood Cabin.
- **El dato que nadie sabe:** lo contó **Kevin Drew** en un directo de preguntas antes del Easter egg de Rex Infernus.
- **Prueba:** https://callofduty.fandom.com/wiki/Cut_Content/Call_of_Duty:_Black_Ops_7 (referencia https://www.twitch.tv/videos/2851481583 @00:39:55) · **Confianza: MEDIA-ALTA** (una sola fuente, pero es el desarrollador en directo).
- **Clip:** `XGc-_4sT9dE` (MrRoflWaffles, guía, 1,4 M, con voz) **38:20** ✔ cuadro (la pirámide en el cielo con el vórtice) · **42:10** ✔ cuadro (Tessie). Sin audio.
- **Pegatinas:** Tessie, la pirámide, flecha de choque, «RECREACIÓN» si se arma el impacto con Flow.

### 10. «Zombie Defense»: un modo tower defense escondido en Black Ops 1
- **Qué era:** un modo de zombis **tipo tower defense** (vista desde arriba, torretas) encontrado en los archivos del port de BO1 a PS4.
- **Qué quedó en el juego final:** nada jugable; salió a la luz en **julio de 2026**.
- **El dato que nadie sabe:** tiene su menú de «Turret Selection» terminado.
- **Prueba:** https://callofduty.fandom.com/wiki/Cut_Content/Call_of_Duty:_Black_Ops («When Black Ops was ported to the PS4, a cut game mode was found… akin to the Tower Defense game types») · **Confianza: ALTA.**
- **Clip:** `H74et7hjJl4` (JTAG, 22 k, 26-jul-2026, sin cámara) **0:40** ✔ cuadro (el cementerio desde arriba con zombis) · **1:10** ✔ cuadro (rayo) · **3:40** ✔ cuadro («Turret Selection») · **4:10** ✔ cuadro (torreta). Respaldo: `ku9H4r71Fkw` (MrDalekJD, 34 k, con voz) ≈.
- **Pegatinas:** torreta, rejilla de tower defense, logo de BO1, «PS4».

### 9. TranZit original: sin lava
- **Qué era:** un **TranZit** (BO2) casi **sin lava**, con menos niebla, un mapa más grande, una ruta alternativa con casas y una Power Station tipo fábrica.
- **Qué quedó en el juego final:** la versión condensada, con lava y niebla.
- **El dato que nadie sabe:** se ve en el **making-of oficial** de GameSpot: Town de noche, sin lava, en el editor. (El rumor de que TranZit cambiaba según el final de Moon: **sin confirmar**, no decirlo como hecho).
- **Prueba:** https://callofduty.fandom.com/wiki/Cut_Content/Call_of_Duty:_Black_Ops_II («The original version of TranZit included almost zero lava… larger playable area that had to be condensed»; referencia `xkmCnZE5hHI?t=217`) · Reddit https://www.reddit.com/comments/1w7goa3/ (**437 votos**) · **Confianza: ALTA.**
- **Clip:** `xkmCnZE5hHI` (GameSpot, oficial) **3:42** ✔ cuadro (Town de noche sin lava) · **3:50** ✔ cuadro (desarrollador con el mapa). **3:46-3:48 = Jimmy Zielinski entrevistado (persona real): saltarlo.** · `B2JaUaY6ZyU` **3:25-3:45** ✔ cuadro (mapa de desarrollo «TRANZIT» con la ruta).
- **Pegatinas:** Tessie, lava tachada, mapa de la ruta, Town.

### 8. Mob of the Dead original: balsa, tiburones y vagonetas
- **Qué era:** un Alcatraz mucho más grande (BO2): fuga en **balsa**, una zona de agua con **tiburones** que se espantaban con un arpón, un sistema de **vagonetas de mina** («Sallyport»), una **góndola al tejado**, y armas de concepto (una «Uber Tesla», una escopeta de cadena, un cebo con cabeza de zombi).
- **Qué quedó en el juego final:** el Mob que conocemos; **New Industries** y la **Power House** se rescataron años después en **Blood of the Dead** (BO4).
- **El dato que nadie sabe:** la build alfa conserva una sala de silla eléctrica y túneles de mina que nunca salieron.
- **Prueba:** https://callofduty.fandom.com/wiki/Cut_Content/Call_of_Duty:_Black_Ops_II («They have also envisioned a swimming area that would be infested with sharks, through which the players would have to fend off with a speargun»; «a mine cart travel system… "Sallyport"») · **Confianza: ALTA** (los hechos); balsa y tiburones son solo concepto.
- **Clip:** `EMzVlky-U-s` (ThatWasAwesome, alfa, 73 k, con voz y rótulos «#n») **6:40** ✔ cuadro (la sala de la silla eléctrica cortada) · **20:10** ✔ cuadro (túneles de mina) · **25:00** ✔ cuadro (New Industries en la alfa) · **23:40** ✔ cuadro (New Industries en BO4). Sin audio. Balsa y tiburones: Flow con el estilo del juego, marcado «BETA / RECREACIÓN».
- **Pegatinas:** Alcatraz, aleta de tiburón, arpón, vagoneta, góndola, Blundergat.

### 7. El modo Zombies de Modern Warfare 2019 que Activision vetó
- **Qué era:** Infinity Ward prototipó zombis para **MW2019**, con cientos de zombis con IA.
- **Qué quedó en el juego final:** ganó **Spec Ops**; los zombis llegaron a la serie MW años después, con **MWIII**.
- **El dato que nadie sabe:** un desarrollador lo dijo sin filtro: «nos dijeron que los zombis no pertenecen a MW».
- **Prueba:** https://callofduty.fandom.com/wiki/Cut_Content/Call_of_Duty:_Modern_Warfare_(2019) (Brian Bright: «Too bad we were told zombies do not belong in MW games. (Now they are in MW3, lol)»; Jacob Minkoff: «We don't have the flexibility to do something like put zombies in the game») · **Confianza: ALTA.**
- **Clip:** `B2JaUaY6ZyU` **1:06-1:14** ✔ cuadro (arte conceptual: soldados con perros-robot y zombis con correa). Sin audio (voz de MrDalekJD).
- **Pegatinas:** logo de MW2019, sello «VETADO», la cita de Brian Bright como rótulo, logo de MWIII.

### 6. Las habitaciones secretas de BO4
- **Qué era:** en casi todos los mapas de **BO4** hay salas escondidas («lore_room» / «narrative_room») a las que no se puede entrar.
- **Qué quedó en el juego final:** las salas existen y se cargan con mods; los bots tienen rutas dentro. La comunidad las asocia a un súper Easter egg nunca terminado.
- **El dato que nadie sabe:** la de Blood of the Dead se puede pisar… en el Alcatraz de **Blackout**; la última apareció en Alpha Omega.
- **Prueba:** https://callofduty.fandom.com/wiki/Cut_Content/Call_of_Duty:_Black_Ops_4 (sección «Narrative Rooms») · **Confianza: ALTA** (las salas); el súper Easter egg es teoría.
- **Clip:** `DMGEkh8KedE` (Glitching Queen, 37 k, con voz) **0:15-0:40** ✔ cuadro (puerta y pasillo de la sala de Voyage abiertos por modders) · **2:10-2:40** ✔ cuadro (el libro de símbolos) · respaldo `O6SrkW-h28M` (ThatWasAwesome) ≈.
- **Pegatinas:** puerta con candado, plano de cada mapa con un punto rojo, logo de BO4.

### 5. zm_blue: el mapa de Caos que nunca salió
- **Qué era:** un mapa de la historia de Caos (BO4) después de Ancient Evil, con el nombre interno **zm_blue**, una sala del trono con cascada (`earth_throne_room_waterfall`) y, probablemente, el **Ojo de Apofis** como arma.
- **Qué quedó en el juego final:** el índice en las playlists y cadenas de texto; el Ojo de Apofis acabó en Blackout y multijugador.
- **El dato que nadie sabe:** Blundell dijo que Ancient Evil era el último «for this season»; Marruecos y Rusia estaban en el calendario de 2017.
- **Prueba:** https://callofduty.fandom.com/wiki/Cut_Content/Call_of_Duty:_Black_Ops_4 · https://github.com/ate47/bo4-source (`playlists.json`, índice 47; `zm_orange.txt`) · **Confianza: MEDIA-ALTA.**
- **Clip:** `o8CwdQjtSAM` (Monstaa, Blackout, HUD de streamer: recortar) **1:00** y **2:00** ✔ cuadro (el amuleto morado) · `B2JaUaY6ZyU` **9:35** ✔ cuadro (el Ojo de Apofis en multijugador) · captura propia del código en GitHub con «zm_blue» resaltado · `ZNDYv1oDORQ` (TheGamingRevolution) ≈.
- **Pegatinas:** «zm_blue» como código, Ojo de Apofis, mapa con Marruecos y Rusia, logo de Caos.

### 4. Operation Requiem: Outbreak en un solo mapa gigante
- **Qué era:** la primera versión de **Outbreak** (Cold War), llamada internamente **«Operation Requiem»**: un único mapa enorme de los **Urales** (del Battle Royale «Operation Ascension») cuyas zonas cambiaban tras cada exfiltración.
- **Qué quedó en el juego final:** lo trocearon en Golova, Ruka, Duga, Sanatorium y Alpine.
- **El dato que nadie sabe:** en la build se ve el menú «Operation Requiem» y un **Der Wunderfizz** puesto en el mapa.
- **Prueba:** https://callofduty.fandom.com/wiki/Cut_Content/Call_of_Duty:_Black_Ops_Cold_War («An earlier iteration of Outbreak… internally titled "Operation Requiem"… The playable area would change after every successful exfil») · MrDalekJD `B2JaUaY6ZyU` 12:10-13:40 lo explica · **Confianza: ALTA.**
- **Clip:** `I9ml6icJ0dM` (Dealio, webcam en la esquina: recortar) **2:00** ✔ cuadro (menú «Operation Requiem») · **9:10** ✔ cuadro (Der Wunderfizz en el mapa) · `zwl1vMWvlTQ` (elixss, 21 k, sin cámara, rótulos de zona) **7:30** ✔ cuadro (Soviet Viewpoint) · **1:02:30** ✔ cuadro (paisaje con iglesia) · **1:04:10** ✔ cuadro (Golova).
- **Pegatinas:** mapa de los Urales partido en cinco piezas, helicóptero de exfil, Der Wunderfizz, logo de Cold War.

### 3. París: el mapa de World at War que se convirtió en Moon
- **Qué era:** el **Map Pack 4** de WaW iba a traer **París** (`zombie_paris`): la **Torre Eiffel** con un **teletransportador** debajo, las **catacumbas** y el Pack-a-Punch en una tierra de nadie sin cobertura. El pack completo era París, Costa (→ Call of the Dead) y Teatro (→ Kino).
- **Qué quedó en el juego final:** la idea de la tierra de nadie y el teletransporte pasó a **Moon**; en Der Riese queda una pista: una foto de un zombi ante la Torre Eiffel en el tablón.
- **El dato que nadie sabe:** según la wiki, se canceló para terminar la campaña de BO1 y porque WaW competía con MW2.
- **Prueba:** https://callofduty.fandom.com/wiki/Map_Pack_4 · https://callofduty.fandom.com/wiki/Moon · https://callofduty.fandom.com/wiki/Der_Riese (curiosidades: «The final one shows Paris with the Eiffel Tower clearly in view») · Reddit https://www.reddit.com/comments/1v42xb9/ (**253 votos**), https://www.reddit.com/comments/6b04nj/ (**251**) · **Confianza: ALTA.**
- **Clip:** `SkRHVSx7Jyw` **0:01-0:07** ✔ cuadro (la foto del tablón de Der Riese; borrosa) · `B2JaUaY6ZyU` **2:05-2:12** ✔ cuadro (imagen de desarrollo: el biodomo de Moon bajo la Torre Eiffel) · `AjhS3jFWELk` (TheGamingRevolution) ≈ · `HzGYl6yHM2o` ≈.
- **Pegatinas:** Torre Eiffel con zombis, teletransportador de Der Riese, catacumbas, mapa de Francia, logo de Moon.
- **Cita de audio:** Blundell: «Paris had the idea of a no man's land and it had the Eiffel Tower and then underneath that was a teleporter and then there was the catacombs of Paris underneath that» (`8yGX6P242fg`, JohnyJ25, 331 k, **7:40-8:20** ✔ audio con subtítulos). Persona real: **solo audio**, imagen del mapa encima.

### 2. El Origins original: un pueblo francés y un traje Panzer
- **Qué era:** el **Origins** temprano (BO2): un **pueblo francés**, un cementerio con el Flogger, **cámaras subterráneas inundadas** que se cruzaban con un **traje de Panzer**, teletransporte al zepelín, Jugg en zona común y el generador dentro de la iglesia. Tenía otra intro, tipo animática.
- **Qué quedó en el juego final:** la excavación con robots gigantes; el pueblo desapareció.
- **El dato que nadie sabe:** la build se puede recorrer: casas del pueblo bajo la tormenta y escombros que nunca viste.
- **Prueba:** https://callofduty.fandom.com/wiki/Cut_Content/Call_of_Duty:_Black_Ops_II · **Confianza: ALTA.**
- **Clip:** `IZRsEogv-ts` (JuggerV2, 706 k, sin voz, con capítulos) **12:20** ✔ cuadro (casas del pueblo bajo la tormenta) · **11:40** ✔ cuadro (escombros) · **1:30-3:20** ✔ cuadro (la intro temprana tipo animática). Ojo: a **0:40** sale el rótulo del uploader «Origins (aka "Le Tombeau")»: es suyo, no afirmar ese nombre. · `NT8ODSvOd68` ✔ cuadro (intro pre-alfa contra la final en pantalla partida, con banner) · `kuu9R7vktmg` (Rushin, 109 k) **5:13-7:17** ≈ («Excavation site and village»).
- **Pegatinas:** Origins, casa francesa, traje Panzer, zepelín, iglesia con generador.

### 1. El DLC 5 de Black Ops 2: Zombies Chronicles antes de Zombies Chronicles
- **Qué era:** un quinto pack de mapas de BO2 con **nueve remasters** de los clásicos en el motor de BO2: Nacht (`zm_prototype`), Verrückt (`zm_asylum`), Shi No Numa (`zm_sumpf`), Der Riese (`zm_factory`), Kino (`zm_theater`), Five (`zm_pentagon`), Ascension (`zm_cosmodrome`), Shangri-La (`zm_temple`) y Moon (`zm_moon`).
- **Qué quedó en el juego final:** se canceló; la idea se rescató en BO3 como Zombies Chronicles. La build (10-jul-2013) se filtró y se pudo jugar el **18-19 de diciembre de 2024**.
- **El dato que nadie sabe:** durante años se creyó un mito; existe Verrückt con la **Jet Gun** y Nacht con la **Ballista** en la pared.
- **Prueba:** https://callofduty.fandom.com/wiki/Cut_Content/Call_of_Duty:_Black_Ops_II («Nine remastered maps were developed for a DLC5 Map Pack that was cancelled during development») · Reddit https://www.reddit.com/comments/1hhcouy/ (**2 463 votos**, «The Black Ops 2 cancelled DLC 5 was real…»), https://www.reddit.com/comments/1hhu41i/ (**1 600**, Kino), https://www.reddit.com/comments/1hhnk88/ (**742**), https://www.reddit.com/comments/11zhavr/ (**699**) · Stanley557 `qSaSUCzCA0c` lo cuenta como mito que resultó real · **Confianza: ALTA.**
- **Clip:** `IZRsEogv-ts` **20:00** ✔ cuadro (Moon/Área 51 con el HUD de BO2) · **31:40** ✔ cuadro (Verrückt, «Berlin, Germany») · **35:00** ✔ cuadro (Verrückt con la Jet Gun) · **37:30-40:00** ✔ cuadro (Shi No Numa) · **48:20** ✔ cuadro (la caja de Der Riese) · **54:10** ✔ cuadro (Nacht con la Ballista en la pared) · **56:40** ✔ cuadro (Ascension) · **1:05:50** ✔ cuadro (Kino, «turn on the Power») · **1:13:20** ✔ cuadro (Five, arma de tiza). Capítulos: Moon 19:22, Verrückt 31:06, Shi No Numa 36:48, Der Riese 45:37, Nacht 52:45, Ascension 56:07 (sin audio), Kino 1:03:12 (sin audio), Five 1:10:58 (sin audio). · `B2JaUaY6ZyU` **6:24-6:36** ✔ cuadro (Der Riese en la build de BO2, con rótulos).
- **Pegatinas:** los nueve logos de mapa en rejilla, la portada de BO2, fecha «10-JUL-2013» y «DIC-2024», Jet Gun y Ballista.
- **Por qué es el n.º 1:** es el que más se ve (nueve mapas jugables en pantalla), tiene la mayor reacción de la comunidad (2 463 votos) y el giro perfecto para el cierre: «lo que creías un mito estaba terminado en un disco desde 2013».

---

### Orden final (el que va al guion, 20 → 1)
| Puesto | Cosa | Juego | Confianza | Clip principal |
|---|---|---|---|---|
| 20 | Amm-O-Matic | WaW | ALTA | `sfi2-Egrhs8` ✔ |
| 19 | Jingle original de Juggernog | WaW | ALTA | `3VYstCbPr3M` ✔ |
| 18 | Sabertooth (motosierra) | BO1 | ALTA | `nQOTiWkOmAY` ✔ |
| 17 | Fire Sale explicada por Samantha | BO1 | ALTA | `oQ6Sf_TbQIY` ✔ |
| 16 | Avogadro, Brutus y el autobús en Blackout | BO4 | MEDIA-ALTA | `tUzdoK6g1V4` ✔ |
| 15 | Cohete y Llave de Invocación | BO3 | MEDIA | `DafBOYQ2bUI` ✔ |
| 14 | Perros (y Wunderwaffe) en Five | BO1 | ALTA | `XkMoingR1p0` ✔ |
| 13 | Monty y el Hombre Sombra anunciadores | BO3 | ALTA | `9_xkRjniIOk` ✔ |
| 12 | El Ingeniero → Romero | BO1 | ALTA | `_kH1SUFoCEI` ✔ |
| 11 | Tessie dentro de la pirámide | BO7 | MEDIA-ALTA | `XGc-_4sT9dE` ✔ |
| 10 | Zombie Defense (tower defense) | BO1 | ALTA | `H74et7hjJl4` ✔ |
| 9 | TranZit sin lava | BO2 | ALTA | `xkmCnZE5hHI` ✔ |
| 8 | Mob of the Dead original | BO2 | ALTA | `EMzVlky-U-s` ✔ |
| 7 | Zombies de MW2019 vetados | MW2019 | ALTA | `B2JaUaY6ZyU` ✔ |
| 6 | Habitaciones secretas | BO4 | ALTA | `DMGEkh8KedE` ✔ |
| 5 | zm_blue, el mapa de Caos | BO4 | MEDIA-ALTA | `o8CwdQjtSAM` ✔ |
| 4 | Operation Requiem | Cold War | ALTA | `I9ml6icJ0dM` ✔ |
| 3 | París (Map Pack 4) | WaW | ALTA | `B2JaUaY6ZyU` ✔ |
| 2 | Origins original | BO2 | ALTA | `IZRsEogv-ts` ✔ |
| 1 | DLC 5: los nueve remasters | BO2 | ALTA | `IZRsEogv-ts` ✔ |
Los 20 tienen al menos un clip ✔ (cuadro o audio). Quedan «≈» solo detalles secundarios: cuál voz es Monty y cuál el Hombre Sombra (n.º 13), los sonidos del Ingeniero (n.º 12), el audio de los perros (±2 s, n.º 14) y los respaldos marcados.

### Suplentes (por si alguno no cuaja en el montaje)
- **El Troll Zombie de tres cabezas** (WWII, The Final Reich): jefe previo al Panzermörder, visto en un tráiler de un evento en Latinoamérica. https://callofduty.fandom.com/wiki/The_Final_Reich («The map was originally going to feature a boss nicknamed "Troll Zombies"… Footage… in a trailer shown during an event in Latin America») · arte en ArtStation (`zAYbG2`) · video en Facebook (VesKx/videos/910495862460302). Sin clip en YouTube: arte conceptual sin símbolos. MEDIA.
- **El mapa de Vietnam y el «Temple of Doom» de Raven** (BO1): buey zombi, zombi de kung-fu, zombi de humo; arte conceptual. https://callofduty.fandom.com/wiki/Cut_Content/Call_of_Duty:_Black_Ops · `B2JaUaY6ZyU` 4:20-5:40 ≈. MEDIA-ALTA.
- **Juggernog y Speed Cola en la pre-alfa de BO4:** Blundell lo enseñó (`z98p4elhvH8`, 629 k); la wiki dice que seguían en una build de principios de 2018; Reddit `sgy735` (**1 068 votos**). Clip `bosCM_PoAeQ` (GregFPS, VoD temprano) ≈. ALTA (hecho), clip ≈.
- **Vanguard: la Mule Kick gratis de Terra Maledicta, quitada por parche** (Spesh `L7uVuooCGUA`, mar-2022) + líneas sin usar de Kortifex para Cranked, Gun Game y Jingle Hells (wiki de contenido cortado de Vanguard). ≈. MEDIA.
- **El bosque cortado de WWII:** `B2JaUaY6ZyU` **14:10** ✔ cuadro, pero una sola fuente secundaria (MrDalekJD). Vigilar que no salga ningún símbolo nazi. MEDIA-BAJA.

### Descartados (con motivo)
- **«The Brat»** (zombi niña): regla de niños.
- **Ronda de fantasmas de Buried:** la ficha del Ghost dice que sí hay ronda especial; contradictorio.
- **Mapa de la Gran Guerra de BO4:** TheGamingRevolution (`G5C5bZDdB6I`) lo desmiente.
- **Meat / Race / Grief de TranZit:** la «carne» ya salió en `cod_mandela3`.
- **Thundergun de Five:** excluida en el encargo.
- **Chicles cortados de BO3 / Private Eye:** ya en `cod_misterios`.
- **Zombies Chronicles 2:** sin código, solo rumor.
- **Factions y Newton's Cookbook (BO4):** se anunciaron en público; el jugador ya lo sabía.
- **Honey Business (AAT):** solo sonidos, nada que enseñar.
- **Extinction 2:** no es de zombis y Extinction ya salió.
- **Canciones cortadas de TranZit (Carry On, Skrillex):** derechos.
- **Perk 50/50:** una sola fuente.
- **Wunderwaffe en Tag der Toten:** solo imágenes de la wiki, sin clip (se puede citar de pasada en el n.º 14).
- **Perks del pantano de Shi No Numa y trampas cortadas de WaW** (torreta, guillotina): sin clip o poco visual.
- **Payload, jugadores zombificados de WaW, killstreaks en zombis de BO1** (`qkhhOdhdmB0`, 1 k vistas), **precios de la caja/PaP a 1500:** flojos o sin prueba buena.

---

## C. IDEAS PARA EL GANCHO (~25 s)
1. **«Lo que nunca llegaste a ver»** (promesa + imagen): Verrückt con la Jet Gun en el HUD de BO2 (`IZRsEogv-ts` 35:00). La voz: «Esto es Verrückt… en Black Ops 2. Nunca lo jugaste, porque lo cancelaron. Y no es lo único». Cortes rápidos de 1 s: la Torre Eiffel sobre el biodomo de Moon (`B2JaUaY6ZyU` 2:05), el menú «Operation Requiem» (`I9ml6icJ0dM` 2:00), la motosierra (`nQOTiWkOmAY` 0:50). Voz callada 2 s con «Attention zombie shoppers!» de Samantha (`oQ6Sf_TbQIY` 0:00-0:04). Remate: «Veinte cosas que Treyarch terminó… y tiró a la basura».
2. **«La frase prohibida»** (polémica): rótulo negro con la cita de Brian Bright, «nos dijeron que los zombis no pertenecen a Modern Warfare». Corte al arte de los zombis con correa (`B2JaUaY6ZyU` 1:06). «Lo vetaron. Cuatro años después, Modern Warfare tenía zombis. Esta es la lista de todo lo que borraron».

## D. SONIDOS QUE HAY QUE OÍR CON LA VOZ CALLADA
| N.º | Qué se oye | Video | Segundo |
|---|---|---|---|
| 20 | Nikolai: «Genius… an ammo machine, what a brilliant idea!» | `sfi2-Egrhs8` | 0:06-0:15 ✔ audio (Whisper) |
| 19 | El jingle original de Juggernog («Life is hard, sometimes cruel…») | `3VYstCbPr3M` | 0:00-0:10 ✔ audio (3-5 s) |
| 17 | Samantha: «Attention zombie shoppers! Time for a fire sale…» | `oQ6Sf_TbQIY` | 0:00-0:13 ✔ audio |
| 14 | JFK: «I hate dogs!… Now, play dead!» | `XkMoingR1p0` | ≈ 3:35-3:44 ✔ audio (Whisper, ±2 s) |
| 13 | «Ka-boom» / «Max ammo» de Monty y del Hombre Sombra | `9_xkRjniIOk` | 0:00-0:28 ✔ audio (cuál es cuál ≈) |
| 3 | Blundell: «…the Eiffel Tower and then underneath that was a teleporter…» | `8yGX6P242fg` | 7:40-8:20 ✔ audio (subtítulos) |

## E. Notas para producción
- **Clips con el segundo confirmado:** los 20 puestos tienen al menos un ✔ (cuadro o audio). Los ≈ son respaldos o detalles (n.º 12 sonidos del Ingeniero, n.º 13 orden de voces, n.º 14 audio ±2 s, suplentes).
- **Clips con voz de youtuber (usar solo la imagen):** `B2JaUaY6ZyU` (MrDalekJD), `EMzVlky-U-s` (ThatWasAwesome), `DMGEkh8KedE` (Glitching Queen), `XGc-_4sT9dE` (MrRoflWaffles), `DafBOYQ2bUI` (COD Zombies HQ, con logo), `qSaSUCzCA0c` (Stanley557). Con cámara u overlay: `I9ml6icJ0dM` (webcam en esquina), `o8CwdQjtSAM` (HUD de streamer), `_kH1SUFoCEI` (subtítulos quemados), `sfi2-Egrhs8` (texto superpuesto), `nQOTiWkOmAY` (aviso legal y «SUBSCRIBE»): recortar.
- **Personas reales:** Jimmy Zielinski (`xkmCnZE5hHI` 3:46-3:48) y Jason Blundell (`8yGX6P242fg`): no enseñar su cara; de Blundell solo el audio. Nixon, JFK, Monty, Romero: siempre como modelos del juego.
- **Recreaciones:** la balsa y los tiburones de Mob (n.º 8) y el choque de Tessie (n.º 11), si se hacen con Flow, marcados «BETA / RECREACIÓN».
- **Derechos:** jingles y voces del juego, 3-5 s con la voz callada; ninguna canción licenciada.
- **Código en pantalla:** «zm_blue» (n.º 5) y las cadenas del cohete (n.º 15) como MG propios escritos, no capturas del video ajeno.
- **Temporales de esta investigación** (wiki, subtítulos, audio, hojas de cuadros, Reddit): `C:\Users\jaire\AppData\Local\Temp\claude\8a99d70413068c64\59060568-f513-476a-8c8c-436914f0a8f4\scratchpad\inv\` (carpetas `wiki\`, `yt\`, `subs\`, `frames\`, `aud\`, `reddit\`, `tools\`).
