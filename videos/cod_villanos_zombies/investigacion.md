# Investigación: «Los 20 VILLANOS de los Zombies de Call of Duty y cómo MURIERON» (Expediente 141)

Fecha: 3-dic-2026 · Formato: cuenta regresiva 20 → 1, ~15 min (~40 s por puesto) · Versión Zombies de `videos/cod_villanos/` («cómo murió REALMENTE»). Base de formato: `videos/cod_zombies_eliminado/investigacion.md`.
Variable del episodio: **«el final que no viste»** (R46: secretos DE VERDAD). En cada puesto, el final real que el jugador normal no conocía: intel y audios escondidos, la cinemática de un Easter egg, otro juego que cierra su historia, finales alternativos o «murió, pero volvió». Siempre digo **qué versión** muere (multiverso).

**No repite** lo ya contado: la muerte de Edward Richtofen (The Giant / Tag der Toten, solo como contexto), Kravchenko y Victor Zakhaev del CoD4 original (cod_villanos), las últimas palabras de Nikolai en Gorod Krovi (cod_mandela_zombies), la voz de Samantha en Origins y el nombre/anagrama del Hombre Sombra (cod_misterios), Monty y el Hombre Sombra como anunciadores de potenciadores (cod_zombies_eliminado). Repasé los cuatro `guion.py` con grep.

**Cómo verifiqué:** wiki de CoD por su API (`callofduty.fandom.com/api.php?action=parse&page=<P>&prop=wikitext`) para cada personaje, mapa, intel y transcripción de cinemáticas; archivos de audio originales del juego alojados en la wiki (`File:…ogg/mp3`), transcritos con Whisper; clips de YouTube con `yt-dlp -g` (nunca bajados enteros): hojas de cuadros de 320 px con ffmpeg y audio con subtítulos automáticos o faster-whisper `small.en`. Hojas y descargas temporales en `videos/cod_villanos_zombies/_inv/` (hojas `hoja_*.jpg`, caras en `_inv/caras/`, mapas en `_inv/mapas/`, audios del juego en `_inv/audio/`).
**Confianza:** **ALTA** = fuente primaria (wiki con transcripción o archivo del juego, o un cuadro/audio que revisé) · **MEDIA** = una fuente secundaria fiable o deducción de varias · **BAJA** = sin comprobar o fuente dudosa.
**Clips:** «✔ cuadro» = miré el fotograma · «✔ audio» = segundo confirmado con subtítulos o Whisper · «≈» = candidato con segundo aproximado: confirmarlo en `bajar`.
**Violencia y tono (monetizable):** muertes contadas sin regodeo. Marco en cada clip **⚠ GORE** / **⚠ SUICIDIO** con el segundo donde hay que cortar ANTES. Nada de símbolos nazis: WWII, Vanguard, Mauer der Toten, Der Eisendrache y el Richtofen del Éter Oscuro (gorra de oficial) se revisan cuadro a cuadro; si aparece una esvástica, una runa SS o una bandera, se recorta o se tapa. Samantha niña queda FUERA (nada de niños muriendo). El Alcaide de BO7 fue desertor confederado: su ficha de la wiki lleva bandera confederada → no usar esa imagen.
**Personas reales:** Romero (director), Oz (parecido de John Malkovich) y Wyler (parecido de Paul Reubens) = solo los modelos del juego; no se habla de las personas reales ni de sus muertes.

---

## A. RANKING RECOMENDADO DE 20 (n.º 1 = el más impactante/odiado)

Reparto de juegos (en orden de aparición): MWIII · BO1→BO4 · AW · IW · WWII · BO7 · Vanguard · BO1/BO4 · BO6 · CW · BO1/BO3 · BO6 · WaW/BO2/BO4 · BO2/BO4 · BO3 · BO7 · BO2/BO4 · CW/BO6 · CW/BO6/BO7 · BO3/BO4. Nunca más de dos seguidos del mismo juego.

### 20. Victor Zakhaev (el del reinicio, MWIII Zombies): el único que sigue vivo
- **Quién es:** el líder ultranacionalista de *Modern Warfare III* (2023), NO el de CoD4. En Operation Deadbolt (Zaravan, Urzikstan) desata el brote zombi lanzando un vial de Aetherium a la policía.
- **Cómo murió de verdad / su final:** **no murió**. La wiki lo da por **vivo** («status = Alive»). Es el único villano de la lista que sigue suelto.
- **El dato que nadie sabe:** los viales los sacó de un sótano de Zaravan donde encontró **el cadáver de Grigori Weaver y otros tres** alrededor de un aparato: el héroe de Cold War murió ahí, y Zakhaev le robó el arma. Y contrató a la doctora **Ava Jansen**, la misma Ava que años después aparece en el final de BO7.
- **Prueba:** https://callofduty.fandom.com/wiki/Victor_Zakhaev_(Reboot) («they discovered the remains of Grigori Weaver and three other corpses around a device placed on a table»; «He also hired Dr. Ava Jansen») · **Confianza: ALTA** (sótano y Ava) / **MEDIA** (que siga vivo en 2026: es lo que dice la ficha hoy).
- **Clip:** `rO5sRpf4zRM` (MrDalekJD, todas las cinemáticas de MW3 Zombies, 20:26) **10:38-10:44** ✔ audio (subtítulos: «he may be bloodied, he's still breathing… next time he sticks his head up I'll take it off») · cuadro ≈ · la cinemática del sótano (intro de MW3 Zombies) ≈ al inicio del mismo video. ⚠ 10:59 palabrota: cortar antes.
- **Cita de audio:** «He may be bloodied… he's still breathing.» (`rO5sRpf4zRM` 10:38-10:42 ✔ audio, subtítulos automáticos; confirmar con Whisper).
- **Imagen de la CARA:** https://static.wikia.nocookie.net/callofduty/images/b/b8/Victor_Zakhaev_Zombies_Cinematic_MWIII.png (✔ `_inv/caras/zakhaev_c.jpg`).
- **Lugar en el mapa:** Zaravan, Urzikstan (MWIII). Mapa original no descargado (≈).
- **Pegatinas:** vial de Aetherium morado, ficha «VIVO» sellada, foto de Weaver con «†», Ava Jansen, logo de Terminus Outcomes.

### 19. George A. Romero (Call of the Dead, BO1): el jefe que nadie pudo matar
- **Quién es:** el jefe de *Call of the Dead* (BO1, 2011), un director de cine zombi con una lámpara de rodaje, en el faro de Siberia.
- **Cómo murió de verdad / su final:** **nunca murió**. Si lo «matas», se mete al agua y vuelve rondas después; su destino quedó sin explicar.
- **El dato que nadie sabe:** ocho años después, *Tag der Toten* (BO4) rehízo ese mismo faro… y en una mesa, junto a un farol, están **sus gafas**. Si las miras, Richtofen dice: «Un gran hombre, Sammy. Iluminó los rincones más oscuros de nuestras almas.» Además, **Brutus ruge con el mismo rugido que Romero** (wiki).
- **Prueba:** https://callofduty.fandom.com/wiki/George_A._Romero · https://callofduty.fandom.com/wiki/Brutus_(Zombies) («emitting a loud roar (the same roar George A. Romero had in Call of the Dead)») · **Confianza: ALTA.**
- **Clip:** `I3qHCKnYF8w` (xzeuii, 1080p) **0:12-0:48** ✔ cuadro (las gafas en la mesa con el farol, Tag der Toten) · **0:44-0:50** ✔ audio. Respaldo `7m3dwATBjK4` ≈. Romero vivo en Call of the Dead: clip ≈ (no buscado; cualquier «Call of the Dead Romero boss»).
- **Cita de audio:** «A great man, Sammy. He shined a light in the darkest corners of our souls.» (`I3qHCKnYF8w` 0:44-0:50 ✔ cuadro con subtítulo del juego).
- **Imagen de la CARA:** https://static.wikia.nocookie.net/callofduty/images/a/a4/George_A._Romero.png (`romero_c.jpg`; cara pequeña: recortar desde arriba).
- **Lugar en el mapa:** el faro (Call of the Dead ↔ Tag der Toten, mismo lugar). El mapa de la wiki es un **diagrama de fans**, no original → no sirve para toma de mapa.
- **Pegatinas:** gafas, lámpara de rodaje, faro, claqueta, «MISMO RUGIDO» con Brutus.

### 18. Oz (Exo Zombies, Advanced Warfare): el conserje era el paciente cero
- **Quién es:** el conserje de Atlas en *Exo Zombies* (AW, 2015), con el parecido de John Malkovich; jefe final en *Descent*.
- **Cómo murió de verdad / su final:** murió **dos veces**: Lennox lo ejecuta como humano en la azotea de Burger Town; ya mutado, en Descent, **Lilith lo quema con el lanzallamas**.
- **El dato que nadie sabe:** él era el **paciente cero**: Atlas planeó el brote con él. Y en la última cinemática se ve que bajo la base hay **miles de cápsulas con clones de Oz**… y uno abre los ojos.
- **Prueba:** https://callofduty.fandom.com/wiki/Oz («killedby = Lennox (as Human), Lilith Swann (as Zombie)»; «there are thousands of pods that contain clones of Oz beneath the facility. One of the Oz clones is then seen opening his eyes») · **Confianza: ALTA.**
- **Clip:** `UsUwBBTsz6g` (ItsRedFusion, 1080p) **0:40-0:46** ✔ cuadro (Oz mutado en el suelo) · **1:04** ✔ cuadro (lanzallamas; fuego sin sangre, corte rápido) · **2:16-2:22** ✔ cuadro (el pasillo de cápsulas y el clon) · ⚠ 0:00-0:33 voz del youtuber; ⚠ **0:34-0:47 Oz dice que «debe ser borrado de este mundo» (intención de quitarse la vida) → NO usar**; ⚠ 1:03 y 2:28 palabrotas. Respaldo `huLifapYuMI` (NoahJ456, con comentario) ≈.
- **Cita de audio:** «Wait, I'll do it. Besides, there's only room for one monster in this world.» (Lilith, `UsUwBBTsz6g` 0:51-0:58 ✔ audio, subtítulos).
- **Imagen de la CARA:** https://static.wikia.nocookie.net/callofduty/images/0/0b/Oz_infobox_AW.png (✔ `oz_c.jpg`) · el clon: `UsUwBBTsz6g` 2:22 (cara de frente ✔).
- **Lugar en el mapa:** Trident Retreat (Descent), base submarina de Atlas; sin mapa original descargado.
- **Pegatinas:** escoba de conserje, etiqueta «PACIENTE CERO», cápsula de clon, logo de Atlas, lanzallamas.

### 17. Willard Wyler y Mefistófeles (Infinite Warfare): el director que vendió su alma
- **Quién es:** el director de cine de *Zombies in Spaceland* (IW, 2016) que atrapa a cuatro actores dentro de sus películas; detrás está **Mefistófeles**, a quien le vendió el alma.
- **Cómo murió de verdad / su final:** en *The Beast From Beyond* los actores lo encierran en la sala de proyección y **la película se lo traga**. Pero tras derrotar a Mefistófeles **Wyler vuelve** a su cine: «hay mucho trabajo por hacer».
- **El dato que nadie sabe:** los cuatro **nunca salieron**: siguen dentro de un **frasco de almas en el cine original**; el cine del último mapa solo existe en su memoria.
- **Prueba:** https://callofduty.fandom.com/wiki/Willard_Wyler («he was able to escape the film and return to his theater… saying there is much work to be done») · https://callofduty.fandom.com/wiki/Mephistopheles («the four actors cannot escape due to the fact that they are stuck in a Soul Jar at the original theater») · **Confianza: ALTA.**
- **Clip:** `_1Gqx5Nt1Xg` (MrDalekJD, 636 k) **0:20-0:25** ✔ cuadro (lo arrastran) · **0:55** ✔ cuadro (la película lo absorbe) · **1:25** ✔ cuadro (los actores golpean las puertas: atrapados) · ⚠ 0:27 «you sick bastard»: cortar. Final secreto (Wyler regresa): `DcskmAHSrTQ` (MrDalekJD, 252 k) ≈ (Whisper no terminó).
- **Cita de audio:** «You have no idea the magnitude of what you're dealing with. You must listen, or all hope will be lost!» (`_1Gqx5Nt1Xg` 0:30-0:40 ✔ audio, subtítulos).
- **Imagen de la CARA:** Wyler https://static.wikia.nocookie.net/callofduty/images/3/33/WillardWyler_Zombies_IW.jpg (✔) · Mefistófeles https://static.wikia.nocookie.net/callofduty/images/c/cd/Mephestopheles_True_Form_IW.jpg (✔).
- **Lugar en el mapa:** el cine (Zombies in Spaceland / The Beast From Beyond); sin mapa.
- **Pegatinas:** rollo de película, contrato firmado, frasco de almas, butaca de cine, «FIN».

### 16. Peter Straub (WWII): devorado por sus propios hijos
- **Quién es:** el científico de *Call of Duty: WWII* Zombies (2017) que fabrica a los zombis («mis hijos»).
- **Cómo murió de verdad / su final:** en *The Shadowed Throne*, en su laboratorio del zepelín sobre Berlín, los zombis que estaba creando se sueltan y **lo despedazan** mientras grita «¡yo los creé!».
- **El dato que nadie sabe:** en el mapa siguiente, *The Tortured Path*, aparece una aparición de su muerte… que **se levanta y se va riendo**; la wiki lo deja como posible señal de que sigue vivo. Su segundo nombre, Glücksbringer, significa «amuleto de la suerte».
- **Prueba:** https://callofduty.fandom.com/wiki/Peter_Straub («the zombies Straub was working on in the lab broke free, ironically cornering and tearing Straub apart»; «Straub gets up and walks away while laughing manically») · **Confianza: ALTA** (muerte y aparición) / **BAJA** (que en *The Frozen Dawn* solo salga su cabeza: está en la ficha, no lo vi).
- **Clip:** `K31WqBmTdcw` (720p) **0:00-0:06** ✔ cuadro (el laboratorio rojo, los zombis entran) · ⚠ **GORE desde 0:09: cortar en 0:08** · subtítulo del juego en cuadro. La aparición de *The Tortured Path* ≈ (no buscada). Ojo: `7YN77CxkNLA` NO es su muerte (es el escape final).
- **Cita de audio:** «Stay away! Do you hear me?! I created you!» (`K31WqBmTdcw` 0:03-0:07 ✔ cuadro con subtítulo; sonido ≈, comprobar con Whisper).
- **Imagen de la CARA:** https://static.wikia.nocookie.net/callofduty/images/0/06/Straub_WWII.jpg (✔ `straub_c.jpg`; revisar insignias del uniforme).
- **Lugar en el mapa:** zepelín sobre Berlín; sin mapa original.
- **Pegatinas:** zepelín, frasco de laboratorio, «MIS HIJOS», trébol de la suerte tachado, risa.

### 15. Takeshi y Mitsuhime (Kowakujō, BO7): el asesino no era Takeo
- **Quién es:** el gemelo de Takeo Masaki y su esposa, en *Kowakujō* (BO7, 2026). Takeo fue desterrado por matar a su padre, el shogun.
- **Cómo murió de verdad / su final:** años después, Takeo vuelve y **mata a su gemelo Takeshi en combate**. El destino de Mitsuhime: **desconocido**.
- **El dato que nadie sabe:** Takeo era inocente. Al shogun lo **envenenó Mitsuhime**, convencida por el espíritu (onryo) de la espada maldita, y el onryo clavó la espada en el cadáver para culpar a Takeo. El samurái de los Zombies vivió con una culpa que no era suya.
- **Prueba:** https://callofduty.fandom.com/wiki/Kowakuj%C5%8D («Mitsuhime poisoned the Shogun, and the onryo stabbed his body with the sword, implicating Takeo in the murder») · https://callofduty.fandom.com/wiki/Takeshi_Masaki («killedby = Takeo Masaki with Path of Sorrows») · **Confianza: ALTA** (hechos) · clip sin comprobar.
- **Clip:** ≈ (buscar «Kowakujo Echoes of the Damned cutscene» / ilusión del día de la muerte de Takeshi). Respaldo de audio: `MU2L2RcGSsI` (Talam, 12 radios de Kowakujō) ≈.
- **Cita de audio:** no comprobada.
- **Imagen de la CARA:** ≈ (pedir `pageimages` de Takeshi_Masaki y Mitsuhime en la wiki).
- **Lugar en el mapa:** castillo Masaki (Kowakujō); sin mapa descargado.
- **Pegatinas:** katana «Senda de los pesares», copa de té con veneno, máscara de onryo, dos gemelos, sello del shogun.

### 14. Wolfram Von List (Vanguard): las cartas de amor falsas
- **Quién es:** el oficial que comanda a los muertos en *Vanguard* Zombies (2021) con el poder del demonio Kortifex.
- **Cómo murió de verdad / su final:** los aliados le arrancan a Kortifex con el Espejo de Reliquia y el demonio le dice que **«nunca importó»**. Desarmado, el profesor Krafft le pregunta por su esposa, Sasha: Von List confiesa que **murió hace meses** y que él **escribía las cartas de amor** para que Krafft siguiera trabajando. Krafft **le dispara**.
- **El dato que nadie sabe:** Krafft se quedó **tres días encerrado con el cadáver**. Todo se cuenta en un intel de audio de *The Archon*, no en una cinemática.
- **Prueba:** https://callofduty.fandom.com/wiki/Wolfram_Von_List («Sasha was killed months ago, and Von List had been writing the "love letters"… Krafft would shoot and kill Von List in anger… Krafft stayed trapped in the same room as Von List's corpse for 3 days») · **Confianza: ALTA.**
- **Clip:** `yoxKN0o1KLY` (Zombie's OG, 1080p) **0:18-1:12** ✔ cuadro (pantalla de intel del juego con los subtítulos) · ⚠ **0:00-0:12 intro del canal con un zombi apuntándose con un revólver (imagen de suicidio): NO usar** · el fondo «THE ARCHON» es arte del canal: recortar al panel del intel.
- **Cita de audio:** «Sasha died months ago, and I am glad we can stop pretending. Writing all those love letters sickened me.» (0:37-0:48 ✔ audio + cuadro) · Krafft: «I… I shot him. Von List… is dead.» (1:06 ✔ cuadro).
- **Imagen de la CARA:** https://static.wikia.nocookie.net/callofduty/images/a/a0/WolframVonList_Trailer_Zombies_CODV.png (✔ `vonlist_c.jpg`; ⚠ uniforme: recortar a la cara, revisar runas/insignias).
- **Lugar en el mapa:** Stalingrado (Der Anfang); sin mapa.
- **Pegatinas:** sobre con cartas, espejo, máscara de Kortifex, «NUNCA IMPORTASTE», reloj «3 DÍAS».

### 13. Yuri Zavoyski, el Ladrón del Pentágono (BO1 → BO4): la profecía
- **Quién es:** el científico de Ascension que en «Five» (BO1) te robaba las armas por el Pentágono.
- **Cómo murió de verdad / su final:** arrestado, en 1965 lo llevan a Camp Edward como sujeto IDENT K-642 del proyecto MKAlpha, y el director **Cornelius Pernell lo tortura hasta matarlo** (electrocución; sin detalles en pantalla).
- **El dato que nadie sabe:** en las cintas de *Alpha Omega* (BO4), antes de morir, Yuri le suelta: **«Ella me dice que tú también estarás ahí, Pernell.»** Pernell acabó dentro de la pirámide convertido en el Avogadro (n.º 8). Gancho para el n.º 8.
- **Prueba:** https://callofduty.fandom.com/wiki/Yuri_Zavoyski_(Aether) («killedby = Cornelius Pernell via electrocution torture»; cita «She tell me you will be there too, Pernell.») · **Confianza: ALTA.**
- **Clip:** `uYDm6uAuIkg` (BlackOpsAmazing, 139 k) **5:20-5:40** ✔ cuadro (proyector del juego con el logo de Broken Arrow, sin webcam) · ⚠ **8:41+ gritos de tortura: NO usar**; el resto del video lleva voz del youtuber.
- **Cita de audio:** «I tell you what she tell me. She tell me you will be there too, Pernell.» (5:26-5:34 ✔ audio Whisper) · «How does she know my name? Terminate the session.» (5:35-5:41 ✔ audio).
- **Imagen de la CARA:** https://static.wikia.nocookie.net/callofduty/images/e/e0/Pentagon_Thief_BO.jpg (`yuri_c.jpg`: cuerpo entero, recortar la cara desde arriba).
- **Lugar en el mapa:** Camp Edward, sala de interrogatorio de la A.P.D. (ver mapas).
- **Pegatinas:** gafas bifocales, expediente «K-642», pirámide A.P.D., cinta de audio, «ELLA».

### 12. S.A.M. (Black Ops 6): la IA que se quedó con el cuerpo de Samantha
- **Quién es:** el Synaptic Algorithm Module, la IA de Project Janus hecha con la esencia de Samantha (BO6, 2024-2025), que traiciona al equipo.
- **Cómo murió de verdad / su final:** depende de tu elección en *Reckoning*: por el camino de Richtofen **la destruyes** como jefe en la azotea de la Torre 3; por el de S.A.M., **ocupa un cuerpo recreado de Samantha**, se mira las manos y sonríe.
- **El dato que nadie sabe:** según BO7, S.A.M. estuvo **manipulada sin saberlo por el Alcaide** (n.º 6), y los recuerdos de Samantha acabaron convertidos en **las Gemelas** de BO7.
- **Prueba:** https://callofduty.fandom.com/wiki/Synaptic_Algorithm_Module · **Confianza: ALTA** (los dos finales, vistos) / **MEDIA** (Alcaide y Gemelas: ficha de la wiki).
- **Clip:** final Richtofen: `IWLs0-6pshU` (DETONATED, 1440p) **0:45-0:51** ✔ cuadro (la esfera de S.A.M. con su subtítulo) · final S.A.M.: `u9XRwdjK9HI` (TheGamingRevolution, 113 k) **0:30-0:50** ✔ cuadro (el cuerpo, las manos, la sonrisa) · ⚠ 1:15 Richtofen del Éter Oscuro con gorra de oficial: revisar insignias.
- **Cita de audio:** «I shall be glorious. I wish you could have seen it.» (`IWLs0-6pshU` 0:44-0:48 ✔ audio + cuadro).
- **Imagen de la CARA:** Samantha adulta de Cold War https://static.wikia.nocookie.net/callofduty/images/1/1f/SamanthaMaxis_HUD_Outbreak_Zombies_BOCW.png (✔) · el cuerpo de S.A.M.: `u9XRwdjK9HI` 0:40 (de frente ✔).
- **Lugar en el mapa:** Reckoning, azotea de la Torre 3; sin minimapa específico descargado.
- **Pegatinas:** esfera dorada de S.A.M., dos caminos («RICHTOFEN / S.A.M.»), circuito, ojos morados, muñecas de las Gemelas.

### 11. Aleksandra Valentina (Cold War, Mauer der Toten): el «padre» era el Forsaken
- **Quién es:** la científica de Omega que en *Mauer der Toten* (CW, 2021) abre un portal en Berlín y se proclama reina de un ejército de muertos.
- **Cómo murió de verdad / su final:** derrotada, el equipo de Requiem **la ata a la Máquina de Conversión** para refinar los cristales de la ojiva de inversión; muere en el proceso (2-feb-1985).
- **El dato que nadie sabe:** el «padre» que la visitaba desde los 5 años **era el Forsaken disfrazado**; a los 16 **envenenó el té** de su padre adoptivo, Kurtz, porque no la dejaba estudiar; y la máquina donde murió **la había diseñado su padre de verdad**.
- **Prueba:** https://callofduty.fandom.com/wiki/Aleksandra_Valentina («strapped her to the Conversion Machine… Valentina was killed in the process»; «Valentina poisoned his tea and he died shortly after») · **Confianza: ALTA.**
- **Clip:** `gYgvOnBzaF4` (TheGamingRevolution, 43 k) **0:02-0:22** ✔ cuadro (cristalizada y atada en la máquina; la energía la vacía; sin sangre) · ⚠ el mapa tiene soldados nazis no muertos: en estos 40 s no vi símbolos, revisar el resto.
- **Cita de audio:** «You cannot stop the Forsaken. He will consume this world.» (0:03-0:10 ✔ audio + cuadro con subtítulo).
- **Imagen de la CARA:** https://static.wikia.nocookie.net/callofduty/images/b/b4/Valentina_FirebaseZ_BOCW.png (✔ `valentina_c.jpg`).
- **Lugar en el mapa:** laboratorio secreto bajo Berlín, Checkpoint Charlie (Mauer der Toten); sin mapa original.
- **Pegatinas:** taza de té, Máquina de Conversión, cristal rojo, ojiva de inversión, foto familiar rota.

### 10. Doctor Groph (BO1 → BO3): lo mató la Luna
- **Quién es:** científico del Grupo 935 que oíste por la radio en *Moon* (BO1), en la base Griffin.
- **Cómo murió de verdad / su final:** en *Der Eisendrache* (BO3), el equipo Primis lanza los cohetes del castillo contra la Luna. Groph sigue en Griffin Station y **muere cuando la Luna estalla** (wiki: «killedby = Rockets launched by Primis»; sin fecha exacta).
- **El dato que nadie sabe:** es **el final de Moon al revés**: en BO1 **Maxis** disparó cohetes desde la Luna contra la Tierra (wiki «Moon»: «Ludvig Maxis… ultimately sending three rockets to the earth»; corregido el 3-dic, antes decía Richtofen); en BO3 los disparan desde la Tierra contra la Luna, y Groph lo narra en directo hasta el impacto: «¡No has detenido nada!».
- **Prueba:** https://callofduty.fandom.com/wiki/Groph (últimas palabras: «Launch protocol initiated. Thirty seconds to impact?!… You are a fool Richtofen!… You have stopped nothing!») · **Confianza: ALTA.**
- **Clip:** `Q9-FIr48d7Y` (Boredom Defense Network, 4K, partida con HUD y tono gris) **0:29-0:38** ✔ cuadro (los cohetes) · **0:59-1:02** ✔ cuadro (la Luna estalla) · **0:27-0:50** ✔ audio (Groph por radio) · comparación Moon vs Der Eisendrache: `cY51HIrkKeE` ≈. ⚠ Der Eisendrache es un castillo del 935: revisar estandartes.
- **Cita de audio:** «Even the destruction of this facility and my own death will not prevent the advancement of our cause… You have stopped nothing!» (0:40-0:52 ✔ audio, subtítulos automáticos; afinar con Whisper) · Takeo: «We don't need the Moon» (0:56).
- **Imagen de la CARA:** https://static.wikia.nocookie.net/callofduty/images/8/8e/Groph_DerEisendrache_BO3.PNG (✔ `groph_c.jpg`, oscura: subir brillo). ⚠ la ficha de la wiki lleva bandera nazi: no usarla.
- **Lugar en el mapa:** Der Eisendrache (plataformas de cohetes) → Griffin Station; la wiki no tiene mapa original (solo ícono).
- **Pegatinas:** cohete, Luna partida, cuenta atrás «30», radio, «MOON al revés».

### 9. Revati Modi (Terminus, BO6): se la comió su propio paciente
- **Quién es:** la directora del sitio negro de Terminus (BO6, 2024), que experimentaba con personas para Project Janus.
- **Cómo murió de verdad / su final:** huye en un minisubmarino con las ojivas de Peck; S.A.M. le hackea el rumbo y la devuelve al muelle; abre la escotilla para insultarlos y **el Paciente 13 se traga el submarino entero** con ella dentro (19-feb-1991).
- **El dato que nadie sabe:** el Paciente 13 era **Owen Guthrie**, el científico que intentó denunciarla y al que ella convirtió en sujeto de pruebas. Y **18 días antes** la habían nombrado **Empleada del Mes** (febrero de 1991).
- **Prueba:** https://callofduty.fandom.com/wiki/Revati_Modi («killedby = Patient 13»; «she became the Employee of the Month») · https://callofduty.fandom.com/wiki/Owen_Guthrie («Patient 13 detected her presence, and swallowed her entire submarine») · **Confianza: ALTA.**
- **Clip:** `jXpaDHLfZK0` (ANDYANATOR, 1080p, 53 s) **0:06-0:18** ✔ cuadro (Modi en la escotilla) · **0:21** ✔ cuadro (el submarino arrastrado) · **0:36-0:51** ✔ cuadro (el Paciente 13 emerge) · ⚠ **grito 0:16-0:20: cortar en 0:15** (no se ve sangre). Su burla en el final de Terminus: `_CqeQsEOYK8` (MrDalekJD) **1:24-1:48** ✔ cuadro (en el monitor del submarino).
- **Cita de audio:** «None of you can begin to appreciate the things I accomplished here!» (`jXpaDHLfZK0` 0:10-0:14 ✔ audio Whisper) · «I'm just counting the minutes till you're all torn apart.» (`_CqeQsEOYK8` 1:44-1:49 ✔ cuadro con subtítulo).
- **Imagen de la CARA:** https://static.wikia.nocookie.net/callofduty/images/d/d9/RevatiModi_HUD_Terminus_Zombies_BO6.png (✔ `modi_c.jpg`).
- **Lugar en el mapa:** Terminus, muelle del submarino (**MAPA ORIGINAL** disponible, ver C).
- **Pegatinas:** placa «EMPLEADA DEL MES», minisubmarino, tentáculo, expediente de Guthrie, ojivas moradas.

### 8. El Avogadro / Cornelius Pernell (WaW → BO2 → BO4): el de la radio de Shi No Numa
- **Quién es:** el ente eléctrico de *TranZit* (BO2). En *Alpha Omega* (BO4) se revela quién era: **Cornelius Pernell**, director de Broken Arrow.
- **Cómo murió de verdad / su final:** se transformó el 15-mar-1968 dentro de la pirámide A.P.D. de Camp Edward. En Alpha Omega lo derrotan y **lo encierran de nuevo en la A.P.D.**, que lo envía a Hanford; un fragmento suyo es el Avogadro de TranZit, que **el Pilón se come** como fuente de energía de Maxis.
- **El dato que nadie sabe:** su voz ya estaba en **World at War (2008)**: es el contacto que habla por la radio de *Shi No Numa* con Peter McCain. Y Yuri (n.º 13) se lo había profetizado.
- **Prueba:** https://callofduty.fandom.com/wiki/Cornelius_Pernell («Pernell originally appeared in a radio on the map Shi No Numa»; «Avogadro is ultimately defeated and forced back into the A.P.D»; cita «I was a bow, they were my arrows») · **Confianza: ALTA.**
- **Clip:** `NzGNqj1pVvc` (KalosGaming, 720p, partida con HUD) **1:26-1:50** ✔ cuadro (la figura eléctrica en la cámara de la pirámide, con subtítulos del juego) · respaldo sin HUD `yWG30BEgseA` (Kunjora, «No HUD | No Commentary», 1080p) ≈.
- **Cita de audio:** «Voiceprint verified. Director Pernell? Is that you…?» (1:35-1:38 ✔ cuadro) · «Cornelius Pernell was a mortal name. It cannot encompass what I have become.» (1:41-1:47 ✔ audio + cuadro).
- **Imagen de la CARA:** https://static.wikia.nocookie.net/callofduty/images/7/78/Avogadro_AlphaOmega_BO4.png (`avogadro_c.jpg`: cuerpo eléctrico, sin cara humana; usar el cuadro 1:29-1:32 de frente).
- **Lugar en el mapa:** Camp Edward, «APD CONTROL» / «APD INTERROGATION» (**MAPA ORIGINAL** del juego, ver C) · alternativa: el Pilón de TranZit.
- **Pegatinas:** pirámide A.P.D., rayo, radio de Shi No Numa (2008), arco y flechas, autobús de TranZit.

### 7. Brutus, el Alcaide de Alcatraz (BO2 → BO4): la condena perpetua
- **Quién es:** el guardia gigante de *Mob of the Dead* (BO2) que te cierra las máquinas; los archivos del juego lo llaman **«Cellbreaker»**.
- **Cómo murió de verdad / su final:** en *Blood of the Dead* (BO4) se revela que **era el propio alcaide** de la prisión; muere del todo el **4-jul-1941**: un Richtofen de la Gran Guerra sale de una cámara criogénica escondida en el laboratorio y **lo destruye con un cristal del Bastón de Fuego**, liberando a las almas.
- **El dato que nadie sabe:** el Hombre Sombra le dictó todo: construir Alcatraz, ejecutar a los cuatro gánsteres y seguirlos él mismo. (Se electrocutó en su propia silla: **⚠ SUICIDIO, solo mencionarlo de pasada o no contarlo**; no mostrar.)
- **Prueba:** https://callofduty.fandom.com/wiki/Brutus_(Zombies) («killedby = … Great War Edward Richtofen with the Staff of Fire crystal (final death)»; «referred to within the game files as Cellbreaker») · **Confianza: ALTA.**
- **Clip:** `vBl_MzWGzas` (Zanar, 781 k) **0:03-0:12** ≈ (fuego y fin del jefe) · **0:16-0:18** ≈ (montón de ceniza con brasas: probablemente sus restos, confirmar) · **0:22-0:28** ✔ cuadro + audio (las almas suben) · ⚠ 1:24-2:30 otra muerte (Richtofen mata a otro Richtofen): no usar.
- **Cita de audio:** monólogo original del juego (archivo de la wiki `Brutus Monologue BOTD BO4.ogg`, en `_inv/audio/brutus_monologo.ogg`): «This is my life sentence.» (0:20.7-0:26.9 ✔ audio) · «It is Armageddon.» (0:42.7-0:45.3 ✔ audio) · Richtofen: «Listen to how the spirits sing. They are free of this world.» (`vBl_MzWGzas` 0:22-0:28 ✔ audio).
- **Imagen de la CARA:** https://static.wikia.nocookie.net/callofduty/images/1/17/Brutus_Cinematic_BO4.png (✔ `brutus_c.jpg`).
- **Lugar en el mapa:** Alcatraz, laboratorio de Richtofen (Blood of the Dead). El «layout» de la wiki es de fans → no sirve.
- **Pegatinas:** llaves de celda, silla eléctrica (solo silueta, sin persona), cristal de fuego, «CELLBREAKER», cámara criogénica.

### 6. El Hombre Sombra (BO3): Monty lo quería
- **Quién es:** el mago de *Shadows of Evil* y el gran villano de BO3, un Apothicon.
- **Cómo murió de verdad / su final:** en *Revelations* Primis lo mete en una estatua y S.O.P.H.I.A. lo destruye con el Kronorium… pero eso era el ciclo. Su final de verdad: **seguía encerrado en la Llave de Invocación** cuando Nikolai la usó en *Tag der Toten*; **la llave se rompió y destruyó su alma**.
- **El dato que nadie sabe:** **era el mejor amigo de Monty**. Antes de corromperse era «dulce, encantador y gracioso»; Monty se corrompió **intentando salvarlo**. Lo cuenta el propio Monty en los fuegos fatuos de Revelations.
- **Prueba:** https://callofduty.fandom.com/wiki/Shadowman («killedby = Primis (cycle) / Nikolai Belinski, by destroying the Summoning Key (cycle broken)»; «The Summoning Key was shattered during this, destroying the Shadowman's soul within») · https://callofduty.fandom.com/wiki/Revelations_(map)/Radios,_Wisps_and_Audio_Reels · **Confianza: ALTA.**
- **Clip:** final de Revelations `4zQwlcNgEjI` (MrDalekJD, 1,5 M, 1440p) **0:16-0:28** ✔ cuadro (la Llave en la casa) · **0:56-1:04** ✔ cuadro (Monty de espaldas) · **0:55-1:00** ✔ audio («no Shadow Man, all of it gone forever») · la pelea del jefe ≈ (no buscada).
- **Cita de audio:** Monty (archivo del juego `Monty Wisp 5 Revelations BO3.ogg`, en `_inv/audio/monty_wisp5.ogg`): «He was my friend… He was my best friend.» (0:21.8-0:26.0 ✔ audio) · ⚠ el mismo audio tiene palabrotas en 0:40-0:47.
- **Imagen de la CARA:** https://static.wikia.nocookie.net/callofduty/images/9/9e/ShadowMan_Revelations_BOIII.png (✔ `shadowman_c.jpg`).
- **Lugar en el mapa:** Revelations / la casa; sin mapa original útil.
- **Pegatinas:** Llave de Invocación, foto de amigos rota, Kronorium, «MEJOR AMIGO», tentáculo.

### 5. El Alcaide, Jack McGregor (BO7): solo quedaron el sombrero y las gafas
- **Quién es:** el villano principal de BO7 (2025-2026): un desertor de 1865 que entró al Éter Oscuro, esclavizó a los Forjadores de Sombras y tuvo cautiva a Ava Jansen.
- **Cómo murió de verdad / su final:** en *Rex Infernus* (20-ago-2026, último mapa de la Saga del Éter Oscuro) se transforma en monstruo, lo derrotan y **los Forjadores que esclavizó lo «deshacen»**. Donde estaba solo quedan **su sombrero vaquero y sus gafas**, y Carver **las pisa**.
- **El dato que nadie sabe:** ya se había asomado en un **cameo al final de Operation Deadbolt, en MWIII (2023)**, dos años antes de ser revelado; y en Rex Infernus **él es el anunciador demoníaco**. Tras el Easter egg final se convirtió en **operador jugable**.
- **Prueba:** https://callofduty.fandom.com/wiki/Jack_%22Warden%22_McGregor («Where the Warden once stood now only remained his cowboy hat and shades… Carver stepped on the Warden's shades and crushed it»; «initially glimpsed in a cameo at the conclusion of Operation Deadbolt»; «He acts as the Demonic Announcer and final boss of Rex Infernus») · **Confianza: ALTA.**
- **Clip:** `8zIWBxLQtDg` (MrDalekJD, 4K) **0:01-0:03** ✔ cuadro (el sombrero en el suelo y la bota que pisa las gafas) · **0:09-0:18** ✔ audio · ⚠ 0:15-0:24 Richtofen del Éter Oscuro con gorra de oficial: revisar insignias · su forma de monstruo: `gdzbgdtUHIA` (Tinhorn, 4K) **0:12-0:30** ✔ cuadro (son sus remates contra el jugador, no su muerte).
- **Cita de audio:** Carver: «But ideas like his got a life all their own.» (`8zIWBxLQtDg` 0:09-0:18 ✔ audio Whisper) · ⚠ 0:00-0:08 Dempsey con un insulto: no usar.
- **Imagen de la CARA:** https://static.wikia.nocookie.net/callofduty/images/e/ef/Warden_ParadoxJunction_IntroCinematic_BO7.png (✔ `warden_c.jpg`) · monstruo: https://static.wikia.nocookie.net/callofduty/images/a/aa/Warden_RexInfernus_BossCutscene_BO7.png (✔ `warden_boss.jpg`). ⚠ NO usar la imagen de su ficha (bandera confederada).
- **Lugar en el mapa:** Rex Infernus, su santuario interior (**MAPA ORIGINAL** disponible, ver C).
- **Pegatinas:** sombrero vaquero, gafas rotas, cadenas de los Forjadores, «OPERADOR DESBLOQUEADO», micrófono de anunciador.

### 4. Ludvig Maxis (BO2 → BO4): «Llegas tarde»
- **Quién es:** el científico del Grupo 935 y villano de BO2 (el de la voz de la Torre/Pilón), padre de Samantha.
- **Cómo murió de verdad / su final:** hay varios Maxis. El Maxis «malo» de BO2 **fue borrado de la existencia por Monty**; el Maxis bueno de la Dimensión 63 llega al mundo perfecto de Monty en *Alpha Omega* y **Monty lo devora delante de Samantha** («Llegas tarde»).
- **El dato que nadie sabe:** el final «bueno» de BO2, el canónico, **destruía la Tierra** y dejaba el alma de Richtofen atrapada en un zombi; el Maxis que todos odiaban ganó… y luego desapareció sin morir.
- **Prueba:** https://callofduty.fandom.com/wiki/Ludvig_Maxis («wiped from existence by Monty»; «devoured by Monty») · **Confianza: ALTA.** (⚠ el Maxis de la línea original se disparó para fundirse con Griffin Station: **SUICIDIO**, no contarlo.)
- **Clip:** `OwHRVzN6i18` (MainSQUEEZE, 1080p, subtítulos del juego) **1:07-1:10** ✔ audio + cuadro · **1:15** ✔ cuadro (tentáculos detrás de Maxis) · **1:25** ✔ cuadro (Monty Apothicon lo devora) · ⚠ 1:20-1:40 palabrotas de Dempsey; 1:40 Samantha con gotas de sangre; 1:50-2:00 Richtofen de Ultimis con uniforme y gorra: revisar insignias. Respaldos `8E6P4aGnMgw` ≈, `FaXYkdgs4nA` ≈.
- **Cita de audio:** «You… are too late.» (`OwHRVzN6i18` 1:07-1:10 ✔ audio + cuadro).
- **Imagen de la CARA:** https://static.wikia.nocookie.net/callofduty/images/7/71/Ludvig_Maxis_photo_Origins_BOII.png (✔ `maxis_c.jpg`).
- **Lugar en el mapa:** el mundo perfecto de Monty (final de Alpha Omega); sin mapa.
- **Pegatinas:** foto de Maxis, Tierra en llamas (final de BO2), tentáculo, «D-63», Samantha adulta.

### 3. El Forsaken / Kazimir Zykov (Cold War → BO6): la voz amiga era él
- **Quién es:** el villano final de Cold War. Durante toda la campaña de Zombies oíste a **Zykov**, un sargento soviético atrapado en el Éter Oscuro desde 1945, que en sus diarios parecía un aliado.
- **Cómo murió de verdad / su final:** al final de Cold War, Samantha se sacrifica para contenerlo; Project Janus lo encierra y **S.A.M. lo tortura** para que fabrique potenciadores y los anuncie. En *Reckoning* (BO6, 19-feb-1991) escapa **metiéndose en un Uber Klaus** («¡El Forsaken vive de nuevo!»), y el equipo **lo mata para siempre** el 28-feb-1991. Con lo que quedó de él se hizo el **Gorgofex**.
- **El dato que nadie sabe:** el Zykov de las radios **era el Forsaken**: el equipo de Requiem lo liberó con sus propias manos («Me trajeron a casa»). Y durante años, en BO6, el que «anunciaba» tus potenciadores era él, torturado.
- **Prueba:** https://callofduty.fandom.com/wiki/Kazimir_Zykov («S.A.M. tortured Zykov… having him conjure up power ups and announce them»; «He was able to transfer his soul into an Uber Klaus drone… they were able to kill him once and for all. What remains of his life essence was then used to create the Gorgofex») · **Confianza: ALTA.**
- **Clip:** revelación `FcS91Id3nro` (TheGamingRevolution, 695 k, 1080p) **0:08-0:20** ✔ cuadro (Zykov con máscara de gas en el portal) · **0:36-0:48** ✔ cuadro (el Forsaken de cristal morado) · muerte en Reckoning: `8fR_6NRHeVk` (Edgarisokay, 1080p) **0:44-0:56** ✔ cuadro (el Uber Klaus poseído, partida con HUD) y **1:08-1:12** ✔ cuadro (cinemática) · respaldo 1440p `Bg6imadp00Q` (Tinhorn, pelea contra el Forsaken) ≈.
- **Cita de audio:** «My friends… you did it. You brought me home.» (`FcS91Id3nro` 0:10-0:17 ✔ audio Whisper + cuadro con subtítulo) · «Forty Earth years. Four Dark Aether centuries. Abandoned, trapped, left to die.» (0:30-0:49 ✔ audio + cuadro) · «My reign is unending.» (`8fR_6NRHeVk` ~1:00 ✔ audio, subtítulos automáticos). ⚠ `FcS91Id3nro` 1:21-1:34 Ravenov con palabrota.
- **Imagen de la CARA:** Forsaken de cristal https://static.wikia.nocookie.net/callofduty/images/0/05/TheForsaken_Cutscene_Forsaken_BOCW.png (✔ `forsaken_cut.jpg`) · Uber Klaus poseído https://static.wikia.nocookie.net/callofduty/images/e/ea/TheForsaken_UberKlaus_Possession_BO6.png (✔) · Zykov humano solo con máscara de gas (no hay cara).
- **Lugar en el mapa:** Reckoning, cámara del Forsaken sobre «T2 Dark Entity Containment» (**MAPA ORIGINAL**, ver C).
- **Pegatinas:** máscara de gas, radio con diario, cristal morado, Uber Klaus, «GORGOFEX».

### 2. William Peck (Cold War → BO6 → BO7): abandonado por una pizza
- **Quién es:** el agente del MI6 que torturó a Samantha y la arrojó al Éter Oscuro (CW), robó las ojivas de inversión y traicionó a todos (BO6). Para muchos, el más odiado de la saga.
- **Cómo murió de verdad / su final:** **nadie lo mató**. En BO7, él y Strauss saltan al Éter Oscuro en una prueba. Strauss vuelve a casa, ve que Peck no ha regresado… y **apaga el proyector del portal**. Peck queda **atrapado en el Éter Oscuro**; su destino oficial: desconocido.
- **El dato que nadie sabe:** fue una **venganza por una pizza**: en una prueba anterior Peck usó la pizza de Strauss como «espécimen». Todo está en un audio de intel de *Rex Infernus*, «A Game of Cat and Strauss», que casi nadie escuchó.
- **Prueba:** https://callofduty.fandom.com/wiki/William_Peck («he decided to turn off the portal projector, leaving Peck stranded in the Dark Aether as revenge for using his pizza in the earlier test. Peck's ultimate fate remains unknown») · https://callofduty.fandom.com/wiki/Rex_Infernus/Intel · **Confianza: ALTA.**
- **Clip:** el intel es solo audio → **✔ audio** del archivo original del juego (wiki `BuildingBlocks RexInfernus Intel BO7.mp3`, mal nombrado en la wiki pero su contenido es este intel; copia en `_inv/audio/peck_intel.mp3`, 3:01) · imagen de Peck en el final de Terminus: `_CqeQsEOYK8` (MrDalekJD) **0:50-1:00** ✔ audio («Maya, I'm so sorry» / «Save it, Peck») · el gato en el portal (intel de Kowakujō): `9h1lXfoehFs` ≈.
- **Cita de audio:** Strauss: «He must still be in the Dark Aether. So… I suppose it would be a terrible shame if someone turned off the portal projector.» (`peck_intel.mp3` 2:30.7-2:49.7 ✔ audio) + **clic de la máquina** + «Oopsie.» (2:49.7-2:50.7 ✔ audio) · ⚠ **2:50.7 en adelante palabrota: cortar justo después de «Oopsie»**.
- **Imagen de la CARA:** https://static.wikia.nocookie.net/callofduty/images/c/cb/William_Peck_Terminus_Zombies_BO6.png (✔ `peck_c.jpg`).
- **Lugar en el mapa:** el Éter Oscuro (no hay mapa); como mucho, Terminus (donde traicionó a todos).
- **Pegatinas:** caja de pizza, proyector con el interruptor en OFF, gato callejero, parche en el ojo, «OOPSIE».

### 1. El Doctor Monty (BO3 → BO4 → CW/BO6): desterrado para siempre… y su bufanda
- **Quién es:** el «dios» del mundo perfecto, creador de las GobbleGum y de la Caja Misteriosa; el villano final de la historia del Éter (BO3-BO4). Su forma verdadera es un Apothicon.
- **Cómo murió de verdad / su final:** en *Tag der Toten* (BO4), Primis muere y Nikolai rompe la Llave de Invocación: **Monty y Agartha caen al Éter Oscuro para siempre**. No muere: queda desterrado.
- **El dato que nadie sabe:** años después, en Cold War, Samantha adulta encuentra **su bufanda roja** en el Éter Oscuro (1984) y la lleva puesta sin saber de quién es. En *Reckoning* (BO6) la bufanda está catalogada en el escritorio de la oficina del Director: «dueño original desconocido; el monograma solo conserva la letra **M**… seguramente no de "Maxis"». En esa misma oficina hay una **bola de nieve con su casa**.
- **Prueba:** https://callofduty.fandom.com/wiki/Monty_(Zombies) («plunging Monty and Agartha into the Dark Aether forever»; «a severely worn monogram only retains the letter "M" - surely not for "Maxis"»; «The Director has a snow-globe of Monty's house») · https://callofduty.fandom.com/wiki/Reckoning_(Zombies)/Main_Quest («Scarf on a desk in T1 Director's Office», S.A.M. Files n.º 3, archivado 21-ago-1985) · **Confianza: ALTA.**
- **Clip:** final de Tag der Toten `Gln1xw97Nvg` (MrDalekJD, 2,18 M) **3:26-3:38** ✔ cuadro (páginas del Kronorium) · **3:41-3:51** ✔ cuadro + audio (subtítulos del juego) · ⚠ **GORE desde 4:02 (los cuerpos con sangre junto a la fogata): cortar en 4:00** · OJO: es la misma cinemática que usó `cod_villanos` (la fogata de Richtofen): aquí solo el tramo 3:26-3:51. Monty devorando a Maxis: `OwHRVzN6i18` **1:25** ✔ cuadro. Bufanda en Reckoning: clip ≈ (no encontrado; usar la oficina del Director en una guía de intel de Reckoning, p. ej. `1cJCIEVn5h0` ≈).
- **Cita de audio:** Nikolai: «Element 115, the Apothicons, even Monty himself. All of it will be banished to where it belongs… The Dark Aether.» (`Gln1xw97Nvg` 3:41-3:51 ✔ cuadro con subtítulo; Whisper lo ubica 2 s antes).
- **Imagen de la CARA:** https://static.wikia.nocookie.net/callofduty/images/3/31/Monty_RevelationsIntro_BOIII.jpg (✔ `monty_c.jpg`) · forma verdadera con la bufanda roja: https://static.wikia.nocookie.net/callofduty/images/0/00/DrMonty_True_Form_BO4.PNG (✔ `monty_true.jpg`, ilustración) · Samantha con la bufanda: `samantha_c.jpg` ✔.
- **Lugar en el mapa:** Reckoning, T1 Executive Suites / Director's Office: el escritorio con la bufanda y la bola de nieve (**MAPA ORIGINAL**, ver C).
- **Pegatinas:** bufanda roja con «M», bola de nieve de la casa, GobbleGum, Llave de Invocación rota, «¿MAXIS?» tachado.

---

### Orden final (el que va al guion, 20 → 1)

| n.º | Villano | Juego | Final en 6 palabras | Clip | Cita | Mapa original |
|---|---|---|---|---|---|---|
| 20 | Victor Zakhaev (reinicio) | MWIII | Sigue vivo; robó a Weaver muerto | ≈ (✔ audio) | ✔ (subt.) | no |
| 19 | George A. Romero | BO1 → BO4 | Nunca murió; sus gafas en Tag | ✔ | ✔ | no (diagrama de fans) |
| 18 | Oz | AW | Quemado por Lilith; miles de clones | ✔ | ✔ | no |
| 17 | Wyler / Mefistófeles | IW | Tragado por su película; regresó | ✔ | ✔ | no |
| 16 | Peter Straub | WWII | Devorado por sus creaciones; aparición ríe | ✔ (⚠ gore 0:09) | ✔ cuadro | no |
| 15 | Takeshi y Mitsuhime | BO7 | Gemelo muerto; la esposa envenenó | ≈ | no | no |
| 14 | Wolfram Von List | Vanguard | Krafft lo mató por cartas falsas | ✔ | ✔ | no |
| 13 | Yuri, Ladrón del Pentágono | BO1/BO4 | Torturado por Pernell; profecía cumplida | ✔ | ✔ | sí (Camp Edward) |
| 12 | S.A.M. | BO6 | Destruida o dueña del cuerpo | ✔ | ✔ | no |
| 11 | Aleksandra Valentina | CW | Vaciada en la máquina de papá | ✔ | ✔ | no |
| 10 | Groph | BO1/BO3 | Murió cuando estalló la Luna | ✔ | ✔ (subt.) | no |
| 9 | Revati Modi | BO6 | Su paciente se tragó el submarino | ✔ | ✔ | sí (Terminus) |
| 8 | Avogadro / Pernell | WaW/BO2/BO4 | Encerrado otra vez en la pirámide | ✔ | ✔ | sí (Camp Edward) |
| 7 | Brutus | BO2/BO4 | Cristal de fuego; almas liberadas | ✔ / ≈ | ✔ | no |
| 6 | Hombre Sombra | BO3 | Alma destruida al romperse la Llave | ✔ | ✔ | no |
| 5 | El Alcaide (McGregor) | BO7 | Deshecho; quedaron sombrero y gafas | ✔ | ✔ | sí (Rex Infernus) |
| 4 | Ludvig Maxis | BO2/BO4 | Devorado por Monty: «llegas tarde» | ✔ | ✔ | no |
| 3 | Forsaken / Zykov | CW/BO6 | Muerto en Uber Klaus; Gorgofex | ✔ | ✔ | sí (Reckoning T2) |
| 2 | William Peck | CW/BO6/BO7 | Abandonado en el Éter: «Oopsie» | ✔ audio | ✔ | no |
| 1 | Doctor Monty | BO3/BO4/BO6 | Desterrado; su bufanda sobrevivió | ✔ | ✔ | sí (Reckoning T1) |

Alternativa de gancho: si el guion prefiere abrir con «el más odiado» por la comunidad, **Peck** sube al n.º 1 y Monty pasa al 2 (el «Oopsie» funciona muy bien en los primeros 10 s). Mi recomendación: Monty n.º 1 (es el villano final de toda la saga del Éter) y usar el «Oopsie» de Peck como anzuelo en el gancho («y uno lo abandonaron… por una pizza»).

### Suplentes (5)
1. **Kortifex el Inmortal (Vanguard):** el demonio de Von List; se convirtió en el Arconte, lo mataron en 1944 y lo mencionan en el final de *The Tomb* (BO6). https://callofduty.fandom.com/wiki/Kortifex · ALTA · clip ≈. Si entra, no ponerlo junto a Von List.
2. **El Panzermörder (WWII, The Final Reich):** dato fuerte: **Klaus Fischer sigue vivo, cosido al torso del monstruo**. https://callofduty.fandom.com/wiki/Panzerm%C3%B6rder · ALTA · ⚠ gore y estética nazi: revisar mucho.
3. **Pericles Panos (BO6):** su final depende del jugador (lo absorbe el Gorgofex o sobrevive). Ficha ya bajada · MEDIA · clip ≈.
4. **Sumo Sacerdote del Caos (BO4, IX/Caos):** inmortal; lo mata Scarlett Rhodes el 20-mar-1912 y le avisa de que matarlo «no detiene nada». https://callofduty.fandom.com/wiki/High_Priest_of_Chaos · **BAJA**: la escena viene de material de CoD Mobile, no de un mapa de Zombies; no encontré clip.
5. **Edward Richtofen del Éter Oscuro (BO6/BO7):** el oficial que se enfrenta a Requiem; sigue vivo. MEDIA · ⚠ choca con la exclusión de Richtofen y lleva uniforme con gorra (insignias): solo si sobra hueco.

### Descartados (con motivo)
- **Samantha Maxis (niña):** «nada de niños muriendo»; además su voz ya salió en cod_misterios. Su versión adulta y la bufanda entran dentro de Monty y S.A.M.
- **Kravchenko, Victor Zakhaev de CoD4, Edward Richtofen (Primis/Ultimis):** ya contados en cod_villanos.
- **Weasel (Mob of the Dead):** su final (mata a los otros tres para romper el ciclo) es conocido por el jugador normal: no pasa el filtro R46.
- **Gersch, Patient 13, Nathan:** no son villanos (o son víctimas).

---

## C. CANDIDATOS A TOMA DE MAPA (mapas ORIGINALES del juego)

Todos descargados en `_inv/mapas/` (hoja `_inv/hoja_mapas.jpg` y `_inv/hoja_mapas_reck.jpg`). Bajar del CDN de la wiki con `curl` sin User-Agent de navegador (con UA de Chrome devuelve 403).

1. **n.º 1 Monty — Reckoning, T1 Executive Suites / Director's Office** · https://static.wikia.nocookie.net/callofduty/images/1/14/Reckoning_T1ExecutiveSuitesDirectorsOffice_MiniMap_BO6.png (2048×2048, minimapa del juego) · **Punto:** el escritorio de la oficina del Director, con dos íconos: la **bufanda roja** y la **bola de nieve de la casa de Monty**. Posición exacta dentro del plano ≈ (ubicarla con una guía de intel de Reckoning).
2. **n.º 3 Forsaken — Reckoning, T2 Dark Entity Containment** · https://static.wikia.nocookie.net/callofduty/images/2/24/Reckoning_T2DarkEntityContainment_MiniMap_BO6.png (2048×2048) · **Punto:** la cámara central rayada (bajo la cámara del Forsaken) + el panel electrificado donde se lleva al Uber Klaus. ✔ la sala central se ve en el minimapa.
3. **n.º 8 Avogadro + n.º 13 Yuri — Camp Edward (Alpha Omega)** · https://static.wikia.nocookie.net/callofduty/images/f/fc/Alpha_Omega_Map.png (1920×1080: es el **mapa de pared del propio juego**, con rótulos amarillos) · **Puntos:** «APD INTERROGATION» (donde murió Yuri, 1965) y «APD CONTROL» (donde Pernell se convirtió en el Avogadro, 1968) ✔ rótulos visibles en la imagen. La toma puede unir los dos puestos con una ruta.
4. **n.º 9 Modi — Terminus** · https://static.wikia.nocookie.net/callofduty/images/7/71/Terminus_MiniMap_BO6.png (2048×2048) · **Punto:** el muelle del submarino de la isla principal (Submarine Pier) ≈ (el minimapa no lo rotula: ubicarlo con la guía del mapa) + la silueta del barco al oeste como referencia.
5. **n.º 5 El Alcaide — Rex Infernus** · https://static.wikia.nocookie.net/callofduty/images/2/25/RexInfernus_MiniMap_BO7.jpg (4096×4096) · **Punto:** el santuario interior donde se pelea al jefe ≈ (la sala circular central del minimapa; confirmar con la guía).
- Alternativa: **TranZit** https://static.wikia.nocookie.net/callofduty/images/4/40/TranZit_Map_BOII.png (4050×2160, vista aérea oscura del juego) · punto: el Pilón en el maizal (para el fragmento del Avogadro) ≈.
- **NO sirven** (son diagramas de fans, no originales): Call of the Dead (`Call_of_the_Dead_Map.jpg`) y Blood of the Dead (`BO4_-_BOTD_Layout.png`). Der Eisendrache y Tag der Toten no tienen mapa original en la wiki.

---

## D. Lo que NO se pudo comprobar
- **n.º 15 Takeshi/Mitsuhime:** sin clip, sin cita de audio y sin cara descargada (solo la wiki). Si no aparece clip limpio de Kowakujō, cambiarlo por el suplente 1 o 2.
- **n.º 20 Zakhaev:** que siga vivo «hoy» es lo que dice la ficha (status Alive); su cinemática del sótano y el segundo exacto de su frase solo con subtítulos automáticos (≈ cuadro).
- **n.º 1 Monty:** no encontré un clip de la bufanda en el escritorio de Reckoning ni de la bola de nieve; el texto del catálogo viene de la wiki (ALTA) pero falta la imagen en movimiento.
- **n.º 7 Brutus:** el momento exacto del cristal de fuego (fin de la pelea) no está en el clip; 0:16-0:18 parece su montón de ceniza pero no es seguro.
- **n.º 6 Hombre Sombra:** no vi la pelea de Revelations ni el instante en que se rompe la Llave (el final de Tag der Toten no lo muestra explícitamente).
- **n.º 16 Straub:** su cabeza en *The Frozen Dawn* (ficha de la wiki, sin ver) → BAJA; la aparición que se va riendo en *The Tortured Path*, sin clip.
- **n.º 17 Wyler:** el final secreto con su regreso («much work to be done») en `DcskmAHSrTQ`: Whisper no terminó → ≈.
- **n.º 8 Avogadro:** la cinta de Pernell «I was a bow, they were my arrows» (wiki ✔) sin clip localizado.
- **n.º 10 Groph:** solo hay clips de partida con HUD; la cita viene de subtítulos automáticos (afinar con Whisper antes de usarla).
- **Suplente 4 (Sumo Sacerdote):** su muerte a manos de Scarlett se apoya en material de CoD Mobile → BAJA.
- **Símbolos:** revisé cuadros de los tramos propuestos y no vi esvásticas, pero Der Eisendrache, Mauer der Toten, WWII, Vanguard y las gorras de los Richtofen deben revisarse cuadro a cuadro en el montaje.

## E. Notas para producción
- Hojas de cuadros (todas en `videos/cod_villanos_zombies/_inv/`): `hoja_tdt_monty`, `hoja_revelations_fin`, `hoja_alpha_omega_fin`, `hoja_zykov_revela`, `hoja_reck_forsaken`, `hoja_reck_klaus`, `hoja_reck_inicio`, `hoja_sam_fin`, `hoja_rex_fin`, `hoja_rex_sombrero`, `hoja_warden_muerte`, `hoja_botd_fin`, `hoja_botd_brutus`, `hoja_avogadro`, `hoja_yuri_radio`, `hoja_groph`, `hoja_terminus_fin`, `hoja_modi_sub`, `hoja_valentina`, `hoja_vonlist`, `hoja_straub`, `hoja_straub_muerte`, `hoja_oz`, `hoja_wyler`, `hoja_romero`, `hoja_caras`, `hoja_caras2`, `hoja_mapas`, `hoja_mapas_reck`.
- Audios originales del juego (de la wiki) en `_inv/audio/`: `peck_intel.mp3`, `brutus_monologo.ogg`, `monty_wisp5.ogg`: mejor calidad que cualquier clip para las citas de Peck, Brutus y el Hombre Sombra.
- En `_inv/caras/` hay archivos de 253 bytes (`*.png`/`*.jpg` sin `_c`) que son HTML de un 403: basura, se pueden borrar; las caras buenas son `*_c.jpg`, `forsaken_cut.jpg`, `forsaken_klaus.jpg`, `warden_boss.jpg`, `monty_true.jpg`.
- Transcripciones y wikitext en el scratchpad de la sesión (temporal): `C:\Users\jaire\AppData\Local\Temp\claude\s\744418189099\scratchpad\inv\` (`wiki/`, `aud/`, `subs/`, herramientas `tools/fr.py`, `tools/aud.py`, `tools/audf.py`).
- Sonidos con la voz callada (R17): «Oopsie» + el clic del proyector (Peck), «You… are too late» (Maxis), «My friends… you brought me home» (Zykov), «I created you!» (Straub, cortado antes del gore), «Thirty seconds to impact» + la explosión de la Luna (Groph), el pisotón de las gafas (Alcaide).
