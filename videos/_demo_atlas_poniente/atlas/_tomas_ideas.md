# Tomas de la demo «Páramos de Poniente» — encargo para el flujo disenar-tomas-3d (3-dic-2026)

Demo del Kit Atlas 3D, ~3 min, voz Remy (voz/frases.json; helpers F(i) = inicio global de la frase i, E(i) = fin,
W(i, "palabra", n) = inicio global de la palabra; frases en guion_demo.py). Sin canal, no se sube: es la VITRINA del kit,
cada toma tiene que verse como «Azeroth Mapped Out» + la segunda referencia (U17). NUNCA el Bosque del Ocaso como tema
(su losa puede verse de fondo, nada más).

## Material listo (no inventes otro)
- Papel = mapa M de los REINOS DEL ESTE tal cual (U15): `PAPEL("reinos")` (continente), `PAPEL("region")` (Poniente +
  Elwynn + Ventormenta + Ocaso + el mar), `PAPEL("zona")` (Poniente de cerca, la losa a ~1,2 px por unidad del lienzo).
- Losas con el mapa M de cada zona (U14): `ZONA(<rect>, "poniente"|"elwynn"|"ocaso", tramos, …)`. Ventormenta NO tiene
  losa propia (está dentro de Elwynn en la pintura): para ella, pin/bandera/`region` en PTS["ventormenta"].
- Puntos: `PTS` (en atlas/tomas.py, con su fuente) y `UV(rect, "colina")`. Posiciones REALES de molinos, granjas,
  graneros, espantapájaros, pajares, vacas muertas, edificios de Arroyo de la Luna y del Ladronera (az_deadmines_a):
  `atlas/_utileria_real.json` (de los CSV de wow.export; zona = coordenadas 0-100 → `UV(rect, ZC(x, y))`). Las minis van
  DONDE ESTÁN; si algo no está en ese json ni en PTS, no se dibuja en un sitio inventado.
- Minis de wow.export (helper `mini(nombre, uv, t0, alto, giro)`; archivos en `wx/utileria/`): westfallwindmill,
  westfallscarecrow, westfallhaystack01/02, westfallwagon01, deadcow, brokencart, plow, tombstone01/03, westfalltree01/03,
  westfallfence, westfallruins01, westfallwheat03, westfall_barn_set1, westfall_human_farm_set5,
  westfall_humantwostory_set1, caveminecar01, caveminecarwrecked01, deadmineanchor, deadminepowderkeg,
  deadminecargoboxes, deadminelumberpilelarge, **guardtower_set1** (la TORRE de la Colina del Centinela, WMO real; está en
  zona 56.89, 47.18, giro 291.5 en el json). (Modelos de wow.export miran a +X.) Si hace falta un modelo que no está
  (la torre de la Colina del Centinela, el barco, el cañón), escríbelo en `preparacion` con su ruta de wow.export y
  deja la capa apuntando a `wx/utileria/<nombre>.glb`: el hilo principal lo exporta.
- Mundo REAL de wow.export (3D grande, solo en el VIAJE): `wx/mundo/arroyo.glb` (casillas 28_52 + 29_52: Arroyo de la
  Luna completo, sus granjas, el establo y el edificio de entrada az_deadmines_a). Capa `mundo` con `marco=MARCO("zona")`
  sobre `PAPEL("zona")` (mismas u,v). Si el GLB no está aún, deja la capa igual: el hilo lo arma.
- Mapas de mazmorra (guía oficial en español, con rótulos «Sala del Mástil», «Fundición Goblin», «Cala del Acorazado»):
  `mapas/minas_1_4k.jpg` (túneles → Sala del Mástil → Fundición Goblin) y `mapas/minas_2_4k.jpg` (Fundición Goblin →
  muelle → Cala del Acorazado, con el barco dibujado). Base `dict(tipo="mapa", textura=f"{R}/mapas/minas_1_4k.jpg", …)`.
- Cámara U17: `sys.path` a nucleo/atlas3d y `from viaje import viaje, regreso, endereza, escalonar` (atlas3d_capas.md §5.20).
- La capa 2D (placas verdes del juego, tarjeta con VIDEO, píldora de época, placa de veredicto, tarjeta-foto con línea a
  su lugar, íconos de dato, destapa/niebla del viaje) la pone el MONTAJE con `mg_atlas` sobre tus ANCLAS: deja anclas
  bien puestas (`anclas=dict(nombre=[u, v, dy])`) y di en `efectos_cambios` qué pieza 2D va en qué segundo y en qué ancla.

- Clips reales (`clips/clips.json`, hoja `clips/_hoja.jpg`): gólems (02*), granja en ruinas (01c), Defias del pañuelo
  rojo (03), torre de la Colina (04), Arroyo de noche (05) y boca de la mina (05b), túnel (06), máquina goblin (06b),
  barco (07*), cañón (07c, con interfaz: recortado), VanCleef en el camarote (08). Los pone el MONTAJE.
- PALABRAS: usa solo las que Whisper oyó (`atlas/_voz_tomas.txt`): p. ej. «Saldean» lo oyó «aldean».

## Ventanas (globales; los huecos entre tomas son CLIPS reales del juego, U13)
Los segundos salen de voz/frases.json con F/E/W. Si una ventana tiene un tramo tapado por clip, la cámara sigue (al
volver del clip la toma continúa), pero no pongas nada importante ahí.

(3-dic 19:45: guion de 20 frases; los números de abajo ya son los nuevos.)
A_reinos · [0, W(1, "O") + .25] · frases 0-1.
B_granjas · [F(2) - .35, E(5) + .3] · frases 2-5. Tapado por CLIPS: gólems [W(2, "gólems"), E(2) + .25] y granja en
  ruinas [F(5), W(5, "Y", 1) - .1] («quemó los campos y saló la tierra»); la cámara sigue debajo y al volver se ve el campo
  ya quemado/salado (gris ceniza en Molsen/Campo Funesto) y la RETIRADA de la guardia hacia Ventormenta.
C_albaniles · [F(7) - .35, E(10) + .35] · frases 7-10 (la 6, «bandidos del pañuelo rojo… Albañiles», es clip). Tapado
  por CLIP Defias [W(9, "Si"), E(9) + .2] («si el reino no les pagaba, se lo iban a cobrar»). Frase 10 (gnolls y minas de
  oro) vuelve al mapa: Poniente ya roja.
D_viaje · [F(11) - .35, W(11, "Minas") + .45] · frase 11. Dos JSON con la misma cámara: D_viaje (papel + mundo) y
  D_viaje_papel (papel solo) para `destapa`; termina en niebla → clip de Arroyo/entrada.
E1_minas · [F(12) - .25, W(12, "puerta") + .3] · frase 12 (lo demás de la 12 y la 13 = clip del cañón y los túneles).
E2_cala · [F(14) - .25, E(15) + .35] · frases 14-15. Tapado por CLIP del barco [W(14, "construido"), E(14) + .25]; la
  frase 15 («ese barco ni siquiera tiene nombre… la puerta gigante está hecha para que zarpe») vuelve al mapa 2.
F_regreso · [F(17) - .45, E(19) + 1.6] · frases 17-19 (la 16, VanCleef en el barco, es clip). Tapado por CLIP de la
  torre [W(18, "Gryan"), E(18) + .2]; luego el cierre.

## Ideas por toma (tú diriges: mejóralas o tíralas)
- A_reinos: abre con el mapa M de los Reinos del Este, letras enteras, cámara inclinada media-lejana y retroceso que
  ENDEREZA (U17) en el primer segundo. «Bosque de Elwynn» → Elwynn respira; «Ventormenta» → estandarte azul y oro del
  reino en Ventormenta; «Páramos de Poniente» → la losa de Poniente sube con GLOW y polvo; «el granero del reino» ★ →
  sobre la losa brotan ESCALONADOS (uno cada .1 s) pajares/molino/granjas en sus sitios reales y una ruta dorada de
  carretas va de Poniente a Ventormenta (el granero que alimenta la capital). Frase 1 «Molinos, granjas de familia y
  campos hasta el mar» → acercamiento a la costa oeste con las minis; tarjeta con VIDEO arriba a la izquierda (molinos
  reales); «O eso eran» → el papel se agrisa de golpe (gris) y la ruta dorada se corta: corte al clip de la granja en ruinas.
- B_granjas (frases 2-5): PAPEL("zona"), Poniente arriba con su mapa M, cerca e inclinado. «Granja de Molsen» → bandera ROJA Defias
  clavada en Molsen (44.9, 36.3) y la granja de verdad que se cae/humea; «gólems de la cosecha» (justo antes del clip)
  → espantapájaros reales del json que se ENCIENDEN o giran la cabeza; «Saldean» → su casa (56.0, 30.5) con ancla para
  placa verde; ★ «resiste una torre de piedra» → la torre de la Colina del Centinela (56.2, 47.5) SUBE de la losa como un
  bastión (modelo de wow.export o, si no llega, `luz`/`bandera` azul + `nova`); «Gryan Mantorrecio» → ancla para la placa
  verde de PNJ; «la Milicia Popular» → anillo/ruta de patrulla alrededor de la torre.
  NUEVO frase 3 «Los Cejade huyeron… el reloj de bolsillo, el regalo de bodas del padre de Verna» → la cámara corre a la
  Plantación de Cejade (49.4, 19.3; granja real westfall_human_farm_set5 en 49.43, 19.14) y deja un ANCLA «reloj» para el
  ícono de dato 2D (reloj de bolsillo); la carreta real del camino (44.8, 25.5) puede mostrar la huida.
  NUEVO frase 5 «quemó los campos y saló la tierra… la guardia de Ventormenta se retiró: le salía demasiado caro» → al
  volver del clip, los campos de la losa quedan CENIZA/SAL (no inventes fuego donde no hay granjas: Molsen 44.9, 36.3,
  Campo Funesto 62.4, 61.4, Alexston 38.2, 52.4) y una columna/flecha azul de la guardia sale de Poniente hacia
  Ventormenta (PTS["ventormenta"]) y se va; ancla «caro» para una moneda/placa 2D.
- C_albaniles: PAPEL("region"), mapa de ÉPOCA (el montaje lo regradúa a sepia, píldora «HACE AÑOS» naranja). «La Horda
  arrasó Ventormenta» → humo/brasa en Ventormenta, banderas rojas que bajan; «la reconstruyó piedra por piedra» ★ →
  bloques que caen y se apilan sobre Ventormenta (polvo, `escalonar`), estandarte del gremio de albañiles; «Edwin
  VanCleef a la cabeza» → ancla para tarjeta-foto con su retrato; «los nobles se negaron a pagarles» → LOSAS DE
  PERTENENCIA (U17): Ventormenta/Elwynn tintada azul (los de dentro) contra Poniente (los de fuera) + ancla para la placa
  de veredicto «no les pagaron»; «una piedra mató a la reina Tiffin Wrynn» → ancla y un golpe/nova pequeño; frase 9
  «sacó a los albañiles de la ciudad» → flecha/columna de minis que marcha de Ventormenta a Poniente; «fundó en Poniente
  la Hermandad Defias» → bandera roja Defias en Poniente y la losa de Poniente se tiñe de rojo.
  NUEVO frase 10 «Así que VanCleef echó a los granjeros, se quedó con las minas de oro y contrató a los gnolls
  Zarparrío» → sobre Poniente ya roja: las minas de oro (Mina de Jango 44.7, 24.3; Mina de la Costa del Oro 31.4, 41.5;
  bocas de mina reales del json, clase «mina») se marcan con su ícono; los gnolls aparecen ESCALONADOS en sus zonas
  REALES de aparición: norte (48.7, 16.3), costa SO (30-33, 65-74), sur de la Colina (47-53, 60-64), SE (60-65, 70-78),
  mineros en la Costa del Oro (28.8-31.4, 44.4-51).
- D_viaje (U17, el VIAJE): de PAPEL("zona") con Poniente arriba, rótulo «Arroyo de la Luna» en 2D; en «pueblo fantasma»
  la cámara `viaje()` empuja acelerando hacia Arroyo (43.4, 66.8) y baja a rasante (incl ~34); el mundo REAL de wow.export
  nace con `destapa` desde el ancla `destino`; ★ propio (niebla baja del pueblo fantasma, faroles que se apagan…). Termina
  ~.4 s después de «Minas» con la entrada del Ladronera (az_deadmines_a, 42.53, 72.8) en cuadro → niebla → clip.
- E1_minas: mapa de mazmorra 1 con 3-8 piezas de utilería (U16: vagonetas en los túneles, barriles de pólvora, pila de
  madera, el ancla) SIN tapar salas ni rótulos; «túneles» → la ruta punteada recorre los túneles; «vagonetas» → vagoneta
  que rueda por la ruta; «goblins» → ancla en la Fundición Goblin (placa verde); «una puerta» → la cámara llega a la
  puerta (fin de la toma, corte al clip del cañón).
- E2_cala: mapa de mazmorra 2: de la Fundición Goblin al muelle; «la Cala del Acorazado» → el rótulo del propio mapa
  se ilumina; «un barco de guerra enorme» ★ → el barco dibujado en el pergamino… o un barco que emerge del agua de la cala
  (si hay modelo); «construido en secreto bajo tierra» → corte al clip del barco.
  NUEVO frase 15 «Y ese barco ni siquiera tiene nombre en el juego. La puerta gigante está hecha para que zarpe en cuanto
  lo terminen» → de vuelta al mapa 2: un rótulo en blanco/tachado sobre el barco dibujado («sin nombre»: ancla) y la
  ruta del barco que sale por la puerta de la cala hacia el mar (flecha punteada que se corta al borde del mapa).
- F_regreso (frases 17-19): NUEVO frase 17 «Al vencerlo cae una carta sin enviar para Baros Alexston… arquitecto de
  la ciudad» → abre en PAPEL("region") cerca de Arroyo/entrada: una carta (pergamino) vuela por una ruta de Arroyo de la
  Luna a Ventormenta (ancla «carta» en origen y «baros» en Ventormenta para la tarjeta-foto 2D); frase 18 «cuando le
  llevas su cabeza a Gryan Mantorrecio…» → la torre de la Colina (56.9, 47.2, modelo wx/utileria/guardtower_set1.glb)
  con ancla «gryan» (en parte tapada por el clip de la torre). Luego el REGRESO: de la escena al mapa: `regreso()` + endereza; Poniente con lo que dejó el relato (bandera roja
  Defias en Arroyo, la torre de la Milicia, molinos) y retroceso hasta el mapa M del continente con Ventormenta al lado:
  «no la arrasó un dragón ni la Plaga» → íconos tachados (2D); «la arruinó una factura sin pagar» ★ propio (p. ej. una
  factura/pergamino que cae y se clava sobre Poniente como bandera); termina con el papel limpio y opaco.
