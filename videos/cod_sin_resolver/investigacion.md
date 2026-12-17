# Investigación: «Los 20 misterios de los Zombies que NADIE ha resuelto» (Expediente 141)

Fecha: 17-dic-2026 · Formato: cuenta regresiva de 20, ~14:30-15:00 min (~100 frases) · Base de formato: `videos/cod_mitos_zombies/investigacion.md`.
Variable del episodio: **«lo que está en el juego, se puede ver o escuchar… y nadie ha podido explicar»** (R46). Cada puesto es algo que el jugador normal NO sabía: un objeto, un sonido, una sala, un modelo o un archivo que sigue sin respuesta oficial ni solución de la comunidad a dic-2026. Nada de «leyendas de patio»: todo está en pantalla o en los archivos del juego, con su fuente.

**Arranque: ALCANZA.** 32 candidatos con fuente → 6 fuera por repetidos o resueltos → **26 limpios** → 20 en ranking + 6 suplentes (incluidas las pantallas de Pruebas de Cold War).

**No repite** nada de los videos anteriores del canal (grep sobre todas las frases de `cod_misterios`, `cod_mitos_zombies`, `cod_mandela_zombies`, `cod_zombies_eliminado`, `cod_bo3_cortado`, `cod_villanos_zombies`). Excluidos por repetidos aunque salían en las fuentes:
- `cod_misterios` (14 de Zombies): chicle de Shadows of Evil, Russman, fuego verde de Dead of the Night, retratos en sombra de Kino, esfera del Golden Gate, nombre del Hombre Sombra, concierto de IX, calavera con escopetas de BO2, Blundell en Morse, voz de Samantha, cara y cifrado de Alcatraz, corazón del castillo, el «Easter egg imposible» (por eso los libros de Der Eisendrache como «Easter egg imposible» quedan FUERA).
- `cod_bo3_cortado`: la gallina de Revelations (por eso el «arma gallina» de CZHQ queda fuera) y la «Arena Oscura» (el teatro en sombras al que se entraba por una grieta). **El n.º 16 (proyector de Kino dentro de Revelations) roza esa Arena Oscura: contar SOLO el proyector y los árboles que le tapan la luz, nunca «un teatro oculto».**
- `cod_zombies_eliminado`: las habitaciones secretas de BO4 (por eso la sala sellada de Blood of the Dead NO va como misterio; el n.º 8 se queda con la moneda y los brazos) y el cohete de Revelations (los cuatro comandos sin usar).
- `cod_mitos_zombies`: el cerdo y los teléfonos de Five (el n.º 18 habla SOLO de las pantallas con 847.01).
- `cod_mandela_zombies`: el filtro en blanco y negro de Ascension/Moon (el n.º 15 es OTRO filtro, el noir de Shadows of Evil, y la pregunta es cómo QUITARLO).

**Cómo verifiqué:**
- **Wiki de CoD por API** (`callofduty.fandom.com/api.php?action=parse&prop=wikitext`): Giant_Robot, Origins, Kino_der_Toten, Shadows_of_Evil, Gorod_Krovi, Moon, Five, Buried, Shangri-La, Mob_of_the_Dead, Der_Eisendrache, The_Final_Reich, Blood_of_the_Dead, IX, todas las páginas de cifrados (Cipher y una por mapa).
- **Videos de «sin resolver»** (transcritos con faster-whisper `small` dentro de `turno.py`; YouTube da 429 con los subtítulos):
  - Absoulem «NEW LEADS – Every Unsolved Easter Egg in CoD Zombies» `0jkwrP92018` (9-jul-2024, 114 k; BO3, IW, WWII, BO4) y su versión 2021 `06zxNFJjkDg`.
  - BlackOpsAmazing «The Craziest CoD Zombies Mystery» `0Ih1NmNLn7M` (27-sep-2026, 134 k; Arthur, Moon, Arlington, Shangri-La, el robot) y «Alien Monster Hiding on Moon!» `WqIxO8-dzhg` (3-feb-2026, 121 k; grieta de Moon y puertas de Kino).
  - TheGamingRevolution `jS8uVxVKsGs` (10-sep-2026: estado de TODOS los cifrados; solo quedaban el último de Revelations y el posible de Cold War).
  - La Secta Apothicon `HC9m-dtanZI` (12-jun-2026, en español: un misterio por mapa de BO7).
  - GRIZZ `1ZhuL2aVIm0` (1-nov-2026, zombi verde de BO7).
  - COD Zombies HQ `7zqecIZDYqs` (21-ene-2017: los de BO3 sin resolver) y `IzAQ4BVUEb0` (cascos de Spaceland).
  - Lemponaut «The Unsolved Mysteries of COD Zombies» `2M4ZknQZYJ0` (19-oct-2024) y la reacción de Lex Lounge `g73AbAZ1EKI` (17-feb-2026).
  - dkdynamite `oZ9OALvmtR8` (11-mar-2019, Blood of the Dead) y Glitching Queen `yLref-ozqnc` (Gorod Krovi; resuelto, ver descartados).
- **Estado «sin resolver a dic-2026»:** para cada puesto se buscó una solución posterior a la fuente (YouTube por fecha, wiki y la recopilación de TGR de sep-2026). Si apareció solución, va a descartados con su fecha.
- **Clips:** hojas de contacto de 320 px con ffmpeg sobre el flujo de `yt-dlp` (cliente node), miradas una por una (`hojas/<id>_*.jpg` en esta carpeta). El segundo de cada clip es el de la hoja.

**Confianza:** ALTA = el hecho está en el juego, en pantalla, y la fuente es oficial o la wiki con referencia · MEDIA = el hecho se ve en juego y lo documentan ≥ 2 fuentes, pero el «sin resolver» depende de la comunidad · BAJA = una sola fuente o una pista que podría no ser nada.
**Clips:** ✔ cuadro = visto en la hoja y es ESO · ✔ audio = tramo con la voz del youtuber callada (comprobado en la transcripción) · ≈ = clip del lugar correcto sin ver el objeto exacto, o solo frase de búsqueda.
**Tono:** misterio y burla suave a la comunidad que lleva años («diez años, miles de horas, y la puerta sigue cerrada»). Nunca afirmar la teoría como hecho: «la teoría más popular dice…».

---

## A. Ranking (orden final 20→1)

### 20. El zombi verde «encantado» que nadie sabe para qué sirve (Black Ops 7)
- **Qué es:** en rondas especiales (Max Ammo, Frost, la oleada 10 de Kowakujō, la ronda 6 de arañas), un zombi dormido o comiendo despierta con un brillo y humo verdes. Aparece con un temporizador de 30 segundos y después no pasa nada.
- **Certeza:** se ve en juego en varios mapas de BO7 (GRIZZ, 1-nov-2026, con varias partidas). Treyarch no lo ha explicado ni aparece en ninguna guía oficial.
- **Intentos:** matarlo con distintas armas, llevarlo a la máquina de Pack-a-Punch o a otras zonas, dejar que corra el temporizador. Sin resultado.
- **Por qué sigue abierto:** el mapa siguiente de BO7 podría usarlo; hoy es un evento sin recompensa conocida.
- **Confianza:** MEDIA-BAJA (una fuente principal y reciente; puede ser solo ambientación).
- **Clips:** `1ZhuL2aVIm0@70` ✔ cuadro (zombi en el camino del pueblo) · `1ZhuL2aVIm0@80` ✔ · `1ZhuL2aVIm0@130` ✔ (pueblo japonés). Prohibido: 24-40 s (rótulo «SUBSCRIBE» y pantalla del menú de operador), 240-252 s (tienda del juego), 288 s (rótulo «SUBSCRIBE»). Búsqueda de respaldo: «black ops 7 zombies glowing green enchanted zombie no commentary».

### 19. La radio de Thurston: razas en Venus y Titán (Black Ops 7, Astra Malorum)
- **Qué es:** una transmisión de radio que habla de civilizaciones alienígenas en Venus y en Titán. Ningún mapa ni intel posterior las vuelve a mencionar.
- **Certeza:** se oye en juego (La Secta Apothicon, 12-jun-2026, 4:05-7:10).
- **Por qué sigue abierto:** el hilo no se retoma en ninguna misión principal.
- **Confianza:** BAJA (poco visual). Si falta tiempo, pasa a suplente y sube la primera suplente.
- **Clips:** `HC9m-dtanZI@266` ✔ cuadro (4:26, gameplay del mapa sin la mascota; comprobar que no salga) · `HC9m-dtanZI@342` ≈ (5:42, hay una tarjeta «PLANETAS»: PROHIBIDO, usar 6:20 = `@380` ✔). Prohibido en todo el video: la mascota del canal (alien con traje) en 1:16, 1:54, 8:05-8:10, 8:55, 9:15-9:20, 12:02, 13:18; recuadros de imagen en 2:32, 3:48, 9:00-9:10 (**las gemelas de BO7, niñas: nunca**), 11:24, 12:40; rótulos «DISCÍPULOS DESTACADOS» 15:12 en adelante.

### 18. Las pantallas de Five que marcan 847.01 (Black Ops)
- **Qué es:** en la sala de guerra de Five, con la luz forzada a apagarse (comando de consola `r_fullbright`), las pantallas rojas muestran «847.01». Nadie sabe qué cifra es ni por qué está ahí.
- **Certeza:** se ve en pantalla (Lemponaut, 19-oct-2024, 0:49). No hay intel ni frase de personaje que lo explique.
- **Intentos:** coordenadas, fechas, frecuencias de radio. Ninguna aceptada.
- **Por qué sigue abierto:** Treyarch nunca lo comentó; la textura existe, pero el significado no.
- **Confianza:** MEDIA el dato (se ve en el cuadro), BAJA cualquier teoría.
- **Clips:** `2M4ZknQZYJ0@72` ✔ cuadro (pantallas rojas «847.01» en la sala de guerra) · `2M4ZknQZYJ0@69` ✔ (vista general) · `2M4ZknQZYJ0@84` ✔ (la sala con las pantallas encima). Prohibido: 66 s (consola con texto), 78 s (cinemática de la campaña), 87-100 s (Minecraft y otros juegos), 99 s (selector de color de Windows). **No decir** que se activa con «trucos»: decir «con la luz apagada a la fuerza».

### 17. Los dibujos de Arlington: «Who the hell are you?» (Blood of the Dead, Black Ops 4)
- **Qué es:** la Comadreja (Albert Arlington) dibujaba. En su celda de Blood of the Dead hay un retrato del Richtofen de Ultimis con la frase «Who the hell are you?»… cuando en su historia nunca lo había visto. Ya en Mob of the Dead nombraba a Nikolai sin conocerlo.
- **Certeza:** los dibujos están en el mapa (BlackOpsAmazing, 27-sep-2026, 15:54-20:34).
- **Por qué sigue abierto:** ni el Kronorium ni ninguna intel dice cuándo los vio.
- **Confianza:** MEDIA.
- **Clips:** `0Ih1NmNLn7M@1080` ✔ cuadro (dibujo de Richtofen con «Who the hell are you?») · `0Ih1NmNLn7M@990` ✔ (dibujo de Brutus) · `0Ih1NmNLn7M@1035` ✔ (pasillo de la prisión, BO4). La cinemática de 18:45 (la Comadreja en la celda) es un modelo del juego: se puede usar.

### 16. La película de Kino que nadie ha podido proyectar (Revelations, Black Ops 3)
- **Qué es:** en el trozo de Kino der Toten que hay dentro de Revelations, el proyector y la pantalla del teatro tienen animación y efectos preparados. Pero dos árboles del mapa tapan justo el haz de luz.
- **Certeza:** COD Zombies HQ (21-ene-2017), capítulo «Kino der Toten film quest», con los archivos del juego. Sigue en la lista de Absoulem 2021 («Kino Theater») y nadie lo ha activado después.
- **Por qué sigue abierto:** nunca se encontró el disparador; Treyarch no lo confirmó ni lo negó.
- **Confianza:** MEDIA. **Ojo:** roza la «Arena Oscura» de `cod_bo3_cortado`; contar solo el proyector.
- **Clips:** `7zqecIZDYqs@175` ✔ cuadro (zona de Kino dentro de Revelations, jaula y fuego) · `7zqecIZDYqs@190` ✔ · recorte (0, 0, 0.12, 0.14) por el logo «COD ZOMBIES HQ» de arriba a la derecha. Prohibido: 0-50 s («1000 LIKES»), 55-130 s (páginas de texto), 85 / 145 / 205 s (rótulos «YouTube: …»), 300-325 s (texto), 360 s en adelante (cierre del canal). Búsqueda de respaldo: «revelations kino der toten projector screen no commentary».

### 15. El filtro noir de Shadows of Evil que no se puede quitar (Black Ops 3)
- **Qué es:** si disparas a una foto de boxeador detrás del ring y la tocas, el mapa se pone en blanco y negro (wiki Shadows of Evil, l. 202). Los textos del juego hablan de una forma de apagarlo. Nadie la ha encontrado.
- **Certeza:** la activación está en la wiki; el texto que menciona apagarlo, en CZHQ (2017, «the text strings mention a way to end or turn off the noire, but it remains unfound»).
- **Por qué sigue abierto:** en nueve años no ha aparecido el segundo disparador.
- **Confianza:** MEDIA.
- **Clips:** `hPDoshMEJhE@50` ✔ cuadro (pared con las fotos de boxeadores) · `hPDoshMEJhE@70` ✔ (la foto en el suelo) · `hPDoshMEJhE@110` ✔ (Morg City en noir) · `hPDoshMEJhE@130` ✔ («ICE CREAM» en noir). Gameplay limpio (MrDalekJD, 235 k).

### 14. La moneda de la Brew y los brazos de la pasarela (Blood of the Dead, Black Ops 4)
- **Qué es:** dentro de la máquina «Brew» de Blood of the Dead hay una moneda que no existe en Classified, aunque la máquina es la misma. Además, en la pasarela salen de 8 a 10 brazos que se pueden golpear. Y la navaja de Sal y el sombrero de Al aparecen por el mapa, pero no en las mutaciones personalizadas.
- **Certeza:** dkdynamite (11-mar-2019) con un probador de QA que confirmó una misión secundaria; los brazos siguen en la lista de Absoulem en 2024 («probar combinaciones»).
- **Por qué sigue abierto:** nadie ha logrado que la moneda haga algo ni ha dado con el orden de los brazos.
- **Confianza:** BAJA-MEDIA.
- **Clips:** `oZ9OALvmtR8@90` ✔ cuadro (la máquina Brew con calaveras) · `oZ9OALvmtR8@108` ✔ · `oZ9OALvmtR8@36` ✔ (estructura con red en la pasarela). Recorte (0, 0.10, 0, 0) cuando aparece la barra de redes de dkdynamite (54-72 s, 180-198 s, 360-432 s). Prohibido: 126 s (círculo amarillo dibujado), 144 s (rótulo «CUSTOMS MUTATIONS»), 450 s en adelante (cierre). **No** usar 216-342 s (la sala sellada ya salió en `cod_zombies_eliminado`).

### 13. Los estandartes de la arena de IX (Black Ops 4)
- **Qué es:** alrededor de la arena hay estandartes rojos y azules, y ninguno se repite. Para Absoulem «gritan cifrado».
- **Certeza:** se ven en el mapa (Absoulem 2024, 51:19-52:09). No figuran entre los cifrados resueltos de BO4 (TGR, sep-2026).
- **Por qué sigue abierto:** nadie ha confirmado que sean un cifrado ni los ha descifrado.
- **Confianza:** BAJA.
- **Clips:** `0jkwrP92018@3100` ✔ cuadro (arena de IX con los estandartes arriba) · `0jkwrP92018@3130` ✔. Búsqueda de respaldo: «IX arena banners black ops 4 zombies no commentary».

### 12. La fuente con cabeza de león y la cápsula de cables azules (The Final Reich, WWII)
- **Qué es:** en Mittelburg hay una fuente única en todo el juego, con una cabeza de león y una manguera en la boca. En los laboratorios, una cápsula está abierta desde el principio, iluminada por un foco y con cables azules conectados al aparato de transferencia del Tesla.
- **Certeza:** son objetos del mapa (Absoulem 2024, 44:35-46:53).
- **Por qué sigue abierto:** ninguna misión los usa; sin respuesta de Sledgehammer.
- **Confianza:** BAJA-MEDIA.
- **Clips:** `0jkwrP92018@2770` ✔ cuadro (laboratorios) · `0jkwrP92018@2680` ≈ (cerca de la fuente; afinar) · búsqueda: «final reich lion head fountain no commentary».

### 11. Las armas que están en los archivos y nadie puede conseguir (The Final Reich, WWII)
- **Qué es:** en los archivos de WWII hay una Tesla mejorada «ACAC» y una versión más potente de la Bloodthirst. Ninguna se puede obtener. Y en la mesa del Tesla, la luz del arma base es la única que está apagada.
- **Certeza:** datos minados y mostrados por Absoulem (2024, 28:40-29:26, con el archivo del juego). La luz se ve en el mapa.
- **Por qué sigue abierto:** nadie ha encontrado el camino de mejora.
- **Confianza:** MEDIA.
- **Clips:** `0jkwrP92018@1748` ✔ cuadro (Tesla morada disparando en la plaza) · `0jkwrP92018@1776` ✔ · `0jkwrP92018@1804` ✔. Prohibido: 1690-1720 s (patrocinio «CHEATS»), 1855-1865 s (acertijo en texto).

### 10. El panel de la plaza (The Final Reich, WWII)
- **Qué es:** un panel en la plaza del pueblo, igual que los que esconden piezas del Tesla, pero vacío. Le preguntaron a un desarrollador si escondía algo; contestó que no iba a arruinarle el hallazgo a la comunidad.
- **Certeza:** el panel está en el mapa; la entrevista la cita Absoulem (2024, 42:17-43:49; «take that as you will»).
- **Por qué sigue abierto:** nadie lo ha abierto en nueve años.
- **Confianza:** MEDIA.
- **Clips:** `0jkwrP92018@2590` ✔ cuadro (plaza del pueblo nevada) · `0jkwrP92018@2560` ✔ · `0jkwrP92018@1560` ✔ (panel blanco en la pared, del mismo tipo). La entrevista es de personas reales: SOLO texto nuestro o la voz; nunca su imagen (1380-1440 s: podcast con caras).

### 9. La torre del reloj con cuatro bobinas Tesla (The Final Reich, WWII)
- **Qué es:** en lo alto de la torre del reloj hay cuatro bobinas Tesla, una teja de cobre por cada una de cuatro casas y tres candelabros (tienda de juguetes, torre y pararrayos). Nada de eso se enciende.
- **Certeza:** son objetos del mapa (Absoulem 2024, 24:54-27:55). Cameron Dayton, de Sledgehammer, habló de un posible «director's cut» con los cuadernos que se cortaron (CZHQ `n-7XCJymaD0`, 18-nov-2017; Absoulem 23:23).
- **Por qué sigue abierto:** WWII nunca tuvo súper Easter egg, y las bobinas siguen apagadas.
- **Confianza:** MEDIA.
- **Clips:** `0jkwrP92018@1476` ✔ cuadro (plaza nevada hacia la torre) · `0jkwrP92018@1616` ✔ (candelabro) · `0jkwrP92018@1644` ✔ (interior de la torre). **Símbolos:** los escudos con águila de lo alto de la torre NO se muestran de cerca (riesgo de símbolo nazi); encuadre limpio solo de las bobinas.

### 8. Los dos Easter eggs del desarrollador «AJ» (Infinite Warfare)
- **Qué es:** un desarrollador de Infinite Warfare Zombies, AJ, tuiteó que hizo dos Easter eggs que nadie encontró: uno en Rave in the Redwoods y otro en The Beast from Beyond. Son de uno o dos pasos y «caprichosos».
- **Certeza:** Absoulem (2024, 17:08-19:01) habló con él por mensaje y lo cuenta; el tuit ya no está.
- **Por qué sigue abierto:** el mapa tiene pocos jugadores y ninguno ha dado con ellos.
- **Confianza:** MEDIA-BAJA (fuente de segunda mano).
- **Clips:** `0jkwrP92018@1028` ✔ cuadro (cabaña de Rave) · `0jkwrP92018@1112` ✔ (sala de Rave) · `0jkwrP92018@1168` ✔ (Beast from Beyond, base de metal). Prohibido: 1000-1010 s (diagrama encima), 1080-1092 s (acertijo en texto).

### 7. Las cabezas de ciervo y los cuervos del castillo (Der Eisendrache, Black Ops 3)
- **Qué es:** tres espadas y una ballesta con numerales romanos I-III, placas en blanco sobre una máquina de ventajas, cabezas de ciervo en proporción 2:1 en la biblioteca (una es calavera), cuervos que miran a izquierda y derecha, numerales negros I-IV en el reloj interior y números en las aletas del cohete.
- **Certeza:** todo se ve en el mapa (Absoulem 2024, 3:45-9:00). Todos los Easter eggs oficiales de Der Eisendrache están resueltos, así que esto es «sobra».
- **Por qué sigue abierto:** nadie ha probado que sea un acertijo ni lo ha resuelto.
- **Confianza:** MEDIA-BAJA.
- **Clips:** `0jkwrP92018@330` ✔ cuadro (paredes con escudos y armas) · `0jkwrP92018@470` ✔ (torre del reloj) · `0jkwrP92018@820` ✔ (numerales interiores del reloj vistos por la mira). Cuadros limpios: no aparece simbología del castillo.

### 6. El cadáver de ceniza que guardaba la tiza (Black Ops 7, Paradox Junction)
- **Qué es:** durante el Easter egg, un cuerpo de mujer de rodillas y hecho de ceniza custodia la tiza mágica. Al acercarte se deshace, sin ningún sonido especial. La teoría popular dice que era lo que quedaba de Samantha Maxis.
- **Certeza:** está en la misión del mapa (La Secta Apothicon, 12-jun-2026, 7:10-9:18). Nadie lo nombra en juego ni en la intel.
- **Por qué sigue abierto:** Treyarch no ha dicho quién es ni cuándo murió.
- **Confianza:** MEDIA (la escena es segura; la identidad, no).
- **Clips:** `HC9m-dtanZI@495` ✔ cuadro (calle del mapa sin mascota) · `HC9m-dtanZI@520` ✔ (interior quemado con las manos del jugador) · búsqueda para el cadáver exacto: «paradox junction ash body chalk easter egg no commentary» (≈). Prohibido: 485-492 s y 535 s y 552-562 s (mascota), 540-550 s (recuadros con la tiza y **las gemelas, niñas: nunca**).

### 5. Arthur, el gigante que cambia la suerte (Buried, Black Ops 2)
- **Qué es:** Arthur (Leroy) obedece a quien le da caramelos: cambia un potenciador por otro (un Max Ammo en Insta-Kill), vuelve a hacer girar la Caja y la frena. El Kronorium solo dice que fue sirviente de un rey.
- **Certeza:** son mecánicas comprobadas del mapa (wiki Buried; BlackOpsAmazing 2026, 0:00-10:08).
- **Por qué sigue abierto:** nadie explica cómo hace magia sobre la Caja ni de dónde vino.
- **Confianza:** MEDIA.
- **Clips:** `0Ih1NmNLn7M@270` ✔ cuadro (Arthur agachado con un objeto brillante) · `0Ih1NmNLn7M@360` ✔ (Arthur de cerca, overol) · `0Ih1NmNLn7M@585` ✔ (Arthur en el pueblo) · `0Ih1NmNLn7M@45` ✔ (cinemática del juego). Prohibido: 440-470 s (documento con texto), 540-560 s (arte), 670-690 s (rótulo «RELIVE THE STORY»).

### 4. Los soldados muertos de Shangri-La (Black Ops)
- **Qué es:** el templo tiene soldados muertos del Grupo 935, una mina de Elemento 115, cápsulas de zombis como las de Kino y una caja con escritura asiática. Nada de eso aparece en el Kronorium.
- **Certeza:** son objetos del mapa (BlackOpsAmazing 2026, 21:10-30:52).
- **Por qué sigue abierto:** la historia oficial nunca contó qué hizo el Grupo 935 en el templo.
- **Confianza:** MEDIA.
- **Clips:** `0Ih1NmNLn7M@1600` ✔ cuadro (cápsulas tipo Kino) · `0Ih1NmNLn7M@1545` ✔ (equipo y restos del 935) · `0Ih1NmNLn7M@1765` ✔ (calavera de piedra del templo) · `0Ih1NmNLn7M@1380` ✔ (escalinata del templo). Prohibido: 1875 s (cuadro en blanco), 2120-2290 s (directo con caras y chat).

### 3. La puerta marrón de Kino: alguien trabaja y susurra (Zombies Chronicles, Black Ops 3) — SONIDO
- **Qué es:** solo en la versión de Zombies Chronicles, al tocar una puerta marrón se oye a alguien al otro lado que susurra y mueve cosas. La teoría popular dice que es otro Maxis; no está confirmado. (La puerta azul que golpea es parte de la canción «Samantha's Sorrow», wiki Kino l. 211-222: esa NO es misterio).
- **Certeza:** el audio está en el juego (BlackOpsAmazing, 3-feb-2026, 6:19-7:12).
- **Por qué sigue abierto:** Treyarch no dijo quién es.
- **Confianza:** MEDIA.
- **Clips:** `WqIxO8-dzhg@393` ✔ audio (6:33-7:12, la voz del youtuber callada; susurros del juego) · `WqIxO8-dzhg@430` ✔ cuadro (la puerta) · `WqIxO8-dzhg@466` ✔ (puerta azul, solo de pasada). **Kino = cuadros limpios:** revisar que no salgan águilas ni estandartes. NO usar 8:13-10:11 (llantos del teatro: incluyen bebés).

### 2. El canto de ballena en la grieta de la Luna (Moon, Zombies Chronicles) — SONIDO
- **Qué es:** junto a la grieta del exterior de Moon se oye un sonido grave, como el canto de una ballena. En el vacío no debería oírse nada, y el sonido no estaba en el Moon original de 2011: solo en Zombies Chronicles.
- **Certeza:** el audio se oye en juego (BlackOpsAmazing 3-feb-2026 y 27-sep-2026, 10:20-15:54: «el ambiente más raro que he oído en Zombies»).
- **Intentos:** la teoría popular habla de un Apoticón; no hay respuesta oficial.
- **Confianza:** MEDIA (el sonido es seguro; el origen, no).
- **Clips:** `WqIxO8-dzhg@96` ✔ audio (1:36-2:33, voz callada; el sonido ronda 1:55-2:15, donde Whisper lo confundió con palabras en 1:58 y 2:13) y ✔ cuadro (grieta con el cohete) · `0Ih1NmNLn7M@720` ✔ cuadro (grieta) · `0Ih1NmNLn7M@855` ✔. Prohibido: `WqIxO8-dzhg` 60-90 s (cinemática con uniformes y puerta con la cruz de hierro).

### 1. El cuarto robot de Origins (Black Ops 2)
- **Qué es:** Origins tiene tres robots gigantes en marcha (Freya, Odin y Thor). Fuera del mapa, a la derecha del camino de Thor, hay un cuarto, derribado. Según el plan del Grupo 935 eran cuatro: Odin, Freya, Thor y Tyr. Tyr reaparece en Totenreich (BO7).
- **Certeza:** wiki Giant_Robot («Three active, one destroyed (Origins)», con imagen «The fourth, disabled robot right of Thor's path»; la cita de los cuatro nombres, l. 20); BlackOpsAmazing (2026, 42:57-46:19); `oETsC9Mhzmc` (3-jun-2026).
- **Por qué sigue abierto:** ningún mapa, intel ni el Kronorium dice quién lo derribó ni cuál de los cuatro es.
- **Confianza:** ALTA el dato, MEDIA el misterio.
- **Clips:** `0Ih1NmNLn7M@2608` ✔ cuadro (el robot derribado entre la niebla) · `0Ih1NmNLn7M@2764` ✔ · `0Ih1NmNLn7M@2788` ✔ · `0Ih1NmNLn7M@2572` ✔ (robot entre el barro y la nieve); para el giro final: `0Ih1NmNLn7M@2656` ✔ (Tyr en Totenreich, BO7). Prohibido: 2620-2630 s (cinemática con Richtofen: sirve, pero no es el robot), 2728-2740 s (cabeza congelada: sin HUD, válida pero confusa).

### Orden final 20→1

| Puesto | Misterio | Juego/mapa | Veredicto/estado | Confianza | Clip principal | Cita audio |
|---|---|---|---|---|---|---|
| 20 | Zombi verde «encantado» | BO7, varios | sin uso a dic-2026 | MEDIA-BAJA | `1ZhuL2aVIm0@70` | — |
| 19 | Radio de Venus y Titán | BO7 Astra Malorum | sin retomar | BAJA | `HC9m-dtanZI@380` | — |
| 18 | Pantallas 847.01 | BO1 Five | sin explicación | MEDIA | `2M4ZknQZYJ0@72` | — |
| 17 | Dibujos de Arlington | BO4 Blood of the Dead | sin explicación | MEDIA | `0Ih1NmNLn7M@1080` | — |
| 16 | Proyector de Kino | BO3 Revelations | sin activar | MEDIA | `7zqecIZDYqs@175` | — |
| 15 | Filtro noir sin apagado | BO3 Shadows of Evil | sin encontrar | MEDIA | `hPDoshMEJhE@50` | — |
| 14 | Moneda de la Brew y brazos | BO4 Blood of the Dead | sin resolver | BAJA-MEDIA | `oZ9OALvmtR8@90` | — |
| 13 | Estandartes de la arena | BO4 IX | ¿cifrado? sin confirmar | BAJA | `0jkwrP92018@3100` | — |
| 12 | Fuente del león y cápsula | WWII Final Reich | sin uso | BAJA-MEDIA | `0jkwrP92018@2770` | — |
| 11 | Tesla ACAC y Bloodthirst | WWII Final Reich | en archivos, sin conseguir | MEDIA | `0jkwrP92018@1748` | — |
| 10 | Panel de la plaza | WWII Final Reich | vacío; un desarrollador no quiso contestar | MEDIA | `0jkwrP92018@2590` | — |
| 9 | Torre con cuatro bobinas | WWII Final Reich | apagadas | MEDIA | `0jkwrP92018@1476` | — |
| 8 | Dos huevos de AJ | IW Rave / Beast | sin encontrar | MEDIA-BAJA | `0jkwrP92018@1028` | — |
| 7 | Ciervos y cuervos | BO3 Der Eisendrache | sin resolver | MEDIA-BAJA | `0jkwrP92018@820` | — |
| 6 | Cadáver de ceniza | BO7 Paradox Junction | sin identificar | MEDIA | `HC9m-dtanZI@495` ≈ | — |
| 5 | Arthur | BO2 Buried | sin explicación | MEDIA | `0Ih1NmNLn7M@270` | — |
| 4 | Soldados de Shangri-La | BO1 Shangri-La | fuera del Kronorium | MEDIA | `0Ih1NmNLn7M@1600` | — |
| 3 | Puerta marrón de Kino | BO3 Chronicles | voz sin identificar | MEDIA | `WqIxO8-dzhg@430` | `WqIxO8-dzhg@393-432` |
| 2 | Canto de ballena en Moon | BO3 Chronicles | sin explicación | MEDIA | `WqIxO8-dzhg@96` | `WqIxO8-dzhg@96-153` |
| 1 | Cuarto robot de Origins | BO2 Origins | sin explicación | ALTA / MEDIA | `0Ih1NmNLn7M@2608` | — |

### Suplentes (por orden)
1. **Locutores ocultos de Revelations** (BO3): el audio de Monty y del Hombre Sombra como locutores («Insta Kill») está en los archivos, sin nada que lo active (CZHQ 2017, capítulo 216-292 s). MEDIA. Clip ≈: `7zqecIZDYqs@235` con recorte (0, 0, 0.12, 0.14).
2. **El «meteorito» y el huevo apoticón** (BO3 Revelations): CZHQ 2017. BAJA. Sin clip comprobado.
3. **Cascos espaciales de Spaceland** (IW): a partir de la ronda 6000 los zombis salen con casco de astronauta, y hay un recurso del casco en Beast from Beyond (CZHQ `IzAQ4BVUEb0`, 10-dic-2016; Shrimp `LxuWdY7xbQI`, 5-abr-2022). BAJA. El único cuadro con el casco (`IzAQ4BVUEb0@50`) va dentro de un recuadro con logo: no sirve tal cual.
4. **Las ventanas del castillo de Der Eisendrache**, todas distintas (Absoulem 2024, 15:04; pista propia). BAJA.
5. **La estantería rota que se repite** en Town y en todos los mapas de Treyarch de 2008 a 2018 (Lemponaut 2:42-4:36; `2M4ZknQZYJ0@225` y `@261` ✔). Es una curiosidad, BAJA.
- Extra (débiles): la bota de cristal y el osito en silla de ruedas de Final Reich (Absoulem 35:21-37:45, basado en un jugador que no dio pruebas); la cabeza roja de Brenner en los archivos (Absoulem 46:53); la batería junto al mausoleo de Dead of the Night (solo un comentario).

### Descartados (con motivo)
- **TODOS los cifrados de BO3/BO4:** resueltos. El n.º 4 de The Giant (3.958 días) cayó con IA en sep-2026 (`qNj0Q_2dlto`); IX n.º 2/3/final, el código de barras de Voyage y los de Revelations, en feb, mar y sep-2026 (el último, Rev-7, el 22-sep-2026). TGR (10-sep-2026): de 204 cifrados quedaba uno, y ya cayó. El único «cifrado» vivo es el posible de las pantallas de Pruebas de Cold War: ver abajo.
- **Pantallas de la máquina de Pruebas de Cold War:** TGR (10-sep-2026, 18:58-19:48) dice que «se especula» que son un cifrado, pero ni siquiera está confirmado que lo sean. Hay clip limpio (`v_y8HDVbiWw@8-28` ✔, «TRIAL COMPUTER»), así que **es el sexto suplente** si se cae otro puesto.
- **Mejorar el mono de Gorod Krovi** (Glitching Queen 2016): RESUELTO (wiki Gorod Krovi l. 168: frasco + flores + vela + tumba).
- **Puerta azul de Kino Chronicles:** es parte de la canción «Samantha's Sorrow» (wiki).
- **Gallina de Revelations, sala sellada de Blood of the Dead, cohete de Revelations, filtro de Ascension, Five (cerdo y teléfonos), libros de Der Eisendrache («Easter egg imposible»), Hombre Sombra mirando en Ascension:** ya contados por el canal (ver cabecera).
- **Voz del demonio de Takeo (BO7):** explicada en Kowakujō (y Kowakujō ya salió en `cod_villanos_zombies` #15).
- **Las gemelas de BO7:** son niñas. Prohibido.
- **Easter eggs principales de Rave y de Beast:** resueltos; solo quedan los dos de AJ (n.º 8).

---

## C. Ideas para el gancho (~25 s)
- **0-10 s, el robot:** plano del cuarto robot tirado en la niebla (`0Ih1NmNLn7M@2608`), con el sonido de la grieta de Moon (`WqIxO8-dzhg@96`) de fondo. «En Origins hay tres robots gigantes caminando. Y un cuarto, tirado fuera del mapa. Nadie sabe quién lo derribó.»
- **10-18 s, ráfaga de tres:** pantallas 847.01 (`2M4ZknQZYJ0@72`) → foto del boxeador y el mapa en noir (`hPDoshMEJhE@110`) → dibujo «Who the hell are you?» (`0Ih1NmNLn7M@1080`).
- **18-25 s, la promesa:** «Veinte misterios que siguen ahí, en el juego. Cientos de miles de horas de la comunidad… y ninguna respuesta.» Corte a la cuenta.
- **Animación nueva (R48):** un «expediente» que se sella con un sello rojo «SIN RESOLVER» y la fecha de la fuente, con un contador de años abiertos (por ejemplo, «Origins: 13 años»).

## D. Sonidos que hay que oír (voz callada)

| Puesto | Sonido | Clip | Tramo | Nota |
|---|---|---|---|---|
| 2 | Canto de «ballena» en la grieta de Moon | `WqIxO8-dzhg` | 96-153 s (núcleo 115-135 s) | el youtuber calla de 1:35 a 2:34; dejar ≥ 4 s sin voz nuestra |
| 3 | Susurros detrás de la puerta marrón de Kino | `WqIxO8-dzhg` | 393-432 s | palabras sueltas en inglés: subirlas de volumen; no traducirlas |
| (gancho) | La misma grieta de Moon, de fondo | `WqIxO8-dzhg` | 115-125 s | bajo la voz, a −14 dB |

Comprobar en la mezcla FINAL con Whisper + `previews/citas_audio.mp3` (R04-10).

## E. Notas de producción
- **Tramos prohibidos por video:**
  - `0Ih1NmNLn7M`: 440-470 (texto), 540-560 (arte), 670-690 (rótulo), 1875 (blanco), **2120-2290 (directo con caras y chat)**.
  - `0jkwrP92018`: 1000-1010 (diagrama), 1080-1092 y 1855-1865 (acertijos en texto), **1380-1440 (podcast con caras reales)**, 1690-1720 (patrocinio), 2330-2340 (foto real de un rifle, no del juego).
  - `HC9m-dtanZI`: mascota (1:16, 1:54, 8:05-8:10, 8:55, 9:15-9:20, 12:02, 13:18), recuadros (2:32, 3:48, 5:42, **9:00-9:10 gemelas**, 11:24, 12:40), 15:12 en adelante.
  - `2M4ZknQZYJ0`: 66, 78, 87-100.
  - `WqIxO8-dzhg`: 60-90 (cinemática y cruz de hierro), 493-611 (llantos de bebé).
  - `7zqecIZDYqs`: 0-50, 55-130, 85, 145, 205, 300-325, 360 en adelante; recorte del logo siempre.
  - `oZ9OALvmtR8`: 126, 144, 216-342 (sala ya contada), 450 en adelante; recorte de la barra.
  - `1ZhuL2aVIm0`: 24-40, 240-252, 288.
- **Personas reales:** Cameron Dayton, Jay Rizzo y AJ solo se nombran; nunca su imagen.
- **Símbolos:** Final Reich y Der Eisendrache con encuadres sin escudos de águila; Kino y Moon sin estandartes ni cruces.
- **Niños:** nada de las gemelas de BO7, Samantha niña ni los llantos de bebé de Kino.
- **Clips que faltan:** el cadáver de ceniza (n.º 6) y la fuente del león (n.º 12): ver sus frases de búsqueda.
- **Atlas ≤ 10 % y solo al inicio** (Expediente 141, R64).
- **Mejora propuesta:** el n.º 1 pide una animación 3D del plan de los cuatro robots (Odin, Freya, Thor y Tyr) con el cuarto apagándose.
