revisión pre-render ✔ T1 · 27-dic · revisor aparte (menores aplicados y mirados)
revisión pre-render ✔ T11 · 27-dic · revisor aparte (menores aplicados y mirados)
revisión pre-render ✔ T12 · 27-dic · revisor aparte (menores aplicados y mirados)
revisión pre-render ✔ T13 · 27-dic · revisor aparte (único defecto: ojos; ya morados, medidos abajo)
revisión pre-render ✔ T14 · 27-dic · revisor aparte (ojos morados + menores pedidos, mirados)
revisión pre-render ✔ T10 · 27-dic · revisor aparte (menores aplicados y mirados)
revisión pre-render ✔ T4 · 27-dic · revisor aparte (menores aplicados y mirados)
revisión pre-render ✔ T2 · 27-dic · revisor aparte (menores aplicados y mirados; la arena bajó de amarillo pero sigue cálida)
revisión pre-render ✔ T9 · 27-dic · revisor aparte (menores aplicados y mirados)
revisión pre-render ✔ T8 · 27-dic · revisor aparte (✔ condicionado: párpado negro liso y creaking a la derecha de x .42, comprobado en 9 cuadros)
revisión pre-render ✔ T6 · 27-dic · revisor aparte + correcciones comprobadas
revisión pre-render ✔ T7 · 27-dic · revisor aparte + correcciones comprobadas
revisión pre-render ✔ T3 · 27-dic · revisor aparte + correcciones comprobadas
revisión pre-render ✔ T5 · 27-dic · revisor aparte + correcciones comprobadas

# Tomas Atlas de mc_mobs_secretos — cargador, trampas y revisiones (Gavilán, 27-dic-2026)

## Revisiones (la marca la pone SOLO el revisor aparte; `entrega.py` busca la línea al principio de renglón)
Formato exacto: `revisión pre-render [palomita] T1 · fecha · quién` (con la palomita ✔ en lugar del corchete).
- T1, T11, T12, T13, T14 (y desde las 17:15 las 14): ✔ y RENDERIZADAS el 27-dic (`render/Tn.mp4`, sin negros ni congelados).
- T10: ✘ por oscura; corregida (brillo abajo), pendiente de segunda vuelta. SIN render.
- T8, T4, T2, T9: cuadros listos, pendientes de revisor. SIN render.
- Ojos de enderman, mediana de los píxeles morados (textura 204,0,250 / 224,121,250): T13 3.49 s (216,100,234) · 5.84 (222,98,241) · 12.69 (216,96,236) · 16.73 (195,106,220) · 23.61 (190,100,220) · noche 21.8 (216,150,234). T14 4.79 (178,120,200) · 6.01 (189,117,210) · 6.92 (202,123,222) · noche 17.8 (188,112,228) · 18.36 (239,108,248).
- Brillo medio de T10 (0-255): cueva 35-56; parpadeos 12.29 y 12.51 = 20, apagón 14.52 = 21; pecho 26.3-31.8 = 43-65; valle 23.0-24.2 = 38 y 35; cruce de la cabeza 37.98 = 27; Espectador 76-82; 45.89 (se va la luz) = 19; final 42-56, último cuadro 37.

## Flujo
`mundos.py T1` (hornea `voxel/`) → `tomas.py T1` (escribe `tomas/T1.json`, `T1_sfx.json` y sus anclas en `cuadros.json`) → `revisa.py T1` →
en turno: `python nucleo/atlas3d/turno.py --yo mc_mobs_secretos "python -X utf8 videos/mc_mobs_secretos/atlas/cuadros.py T1"` → revisor → en turno `entrega.py T1`.
`cuadros.py` vuelve a correr `tomas.py` al arrancar, así que usa el `timeline.json` de ese momento. `tomas_def.py` a secas imprime las 14 ventanas.

## Cargador: `capas_mobs.js` (tipo `mob_mc`)
`dict(tipo="mob_mc", mob="zombie", x=, z=, y=(def. suelo), rumbo=grados, …)`; 0 = mira al sur (a la cámara), 90 = al este.
- Moverse: `camina=[[t,x,z]…]` · `vuelo=[[t,x,y,z]…]` (curva suave; `arranca`/`frena`) · `yk` altura por claves · `siempre`/`rumboK` rumbo fijo o por claves · `paso` 0-1 camina en el sitio.
- Actuar: `mira=[dict(t0,t1,a="camara"|[x,y,z]|id)]` · `encara` (gira entero hacia la cámara) · `dano=[t]` · `muere=t` · `tiembla` · `tinte` · `blanco` · `ojos` (>1 brilla más) · `aparece` · `texEn=[[t,textura]]`.
- Animación oficial por claves: `anims=[dict(a="warden.emerge", t0=, vel=, bucle=, peso=, funde=)]` (nombres = `geo_bedrock/<mob>.animation.json` sin `animation.`). Solo warden, creaking y axolotl.
- Propias de cada mob: aldeano `niega`, `sentado`, `grita` · zombi `golpe`, `agresivo` · illagers `brazos="cruzados"`, `conjura` · player `ofrece` · strider `encoge` · loro `vuela`, `sentado`, `baila`, `pica` · golem `flor`, `golpe` · ravager `boca` · gato `echado` · enderman `lleva`, `grita` · warden `antenas`, `late=dict(cada=s)` o lista de segundos.
- `enciende=[dict(h=[huesos], op=claves, color=)]` prende partes del cuerpo · `oculta=[huesos]`.
- `zancada` (def. 1) achica el vaivén de las patas sin cambiar la velocidad: a más de 2 bloques/s se abren como en carrera; agachado, .45.
- Lote 2: illagers `sentado`, `ballesta` 0-1 (los dos brazos la sostienen) · player `agacha` · ravager `respira`, `cabecea` · warden `respira`, `costillas` 0-1 (1 = como en el rugido sónico), `disenos` (cambia de proporciones 9 veces por segundo) · enderman `agarra=[[t,x,y,z,"toma"|"suelta"]]` (el bloque vuela a sus manos).
- Capas nuevas (todas en `capas_mobs.js`, con sus parámetros en el comentario de cada una): `banco_mc` (cardumen CONTABLE: `window._banco` da el número), `agua_mc` (cámara bajo el agua), `apagon_mc` (baja sol y cielo por claves), `item_mano`, `bloque_mano`, `fuego_mc`, `motas_mc` (partículas del juego), `lamparas_mc`, `portal_mc`, `astros_mc` (sol y luna que cruzan el cielo).
- Otras capas: `cama_mc`, `luna_mc`, `luz_mc`, `anillos_voz`, `estela_mob`, `lagrimas_mc`.

## De dónde salen los modelos
Java 1.21.10: `modelos/Vuelca.java` arranca el `client.jar` ya instalado en esta PC y le pide sus cajas con UV (`modelos/java.json`, recortado);
`modelos.py` lo pasa a `modelos/mobs.json`. Se prefirió a `geo_bedrock/` porque cuadra con las texturas Java del kit (el geo de Bedrock del
zombi es de 64×32 y la textura de 64×64) y trae gato, vaca, dragón, bebés y cama sin descargar nada. `geo_bedrock/` se usa para el modelo
del ajolote y las animaciones por claves. `modelos/*.json` es contenido del juego: no va a git.

## Trampas
- El aldeano bebé de Java 1.21.10 es el adulto a la mitad, sin cabeza grande; aquí lleva la cabeza ×1,5 (como Bedrock y como pide el plan).
- Un mob con `vuelo` gira sobre su cuerpo: `y` es el centro, no los pies.
- `repetidos.py` cuenta cada mob por su modelo y piel (`icono`, lo pone `escribe`); si el mismo ser vuelve, `vuelve="razón"`.
- La cámara siempre al norte (giro ≤ ±35°): `T.camOjo(t, ojo, mira, fov)` saca giro, inclinación y distancia.
- Java pinta casi todos los mobs SIN descartar caras traseras: el material va con `side: DoubleSide`. Con `FrontSide` desaparecían de un lado las piezas sin grosor (cresta del loro, antenas del warden, ramas del creaking, branquias del ajolote, cerdas del strider).
- `|fin` en `efectos.py` = final de la última PALABRA, no de la frase (`secuencia_fx.ancla`). En tomas: `W(frase, "palabra", fin=True)`, nunca `f(frase)[1]`.
- Luna: `moon_phases.png` trae 8x8 px de luna en (12,12) de cada celda de 32; lo de alrededor es resplandor y, si entra en el recorte, sale una banda azul.
- `revisa.py` avisa «sin timeline.json»: `cuota.py` lo busca por su cuenta y no lo ve desde aquí; las ventanas de `tomas_def.py` sí salen del `timeline.json` real. La cuota se mide con `fab.py chequeo`.
- El mob que se acerca a la cámara: el último punto del vuelo la rebasa por encima; un cuadro después se ve un trozo de cola (T1, 2.37 s).

- **Piso alto o interior:** `T.escribe(…, suelo=<bloque>)`; si la cámara mira hacia ARRIBA, además `smin=90`. Sin eso la caja de sombra no cubre los muros y aparece un borde de luz que salta (grave 2 de T1). Está puesto en las seis tomas.
- Las claves de cámara van en segundos LOCALES de la toma.
- `terreno(…, bajo=True)` guarda también techos y panzas: cuevas e islas flotantes lo necesitan.
- Capas aditivas sin profundidad delante de nubes salen recortadas por la bruma del posproceso: llevan una segunda malla de solo profundidad (`anillos_voz`).
- **Cuevas y techos: cada mob lleva `y=F`.** Sin `y`, «el suelo» es el bloque más alto de la columna, o sea el techo: así desaparecieron la vaca y Steve de T10.
- `W(frase, palabra)` devuelve la PRIMERA vez que sale: en p2_1 «One» caía en «The blue one».
- `cuadros.py --cola`: lee `cola.json` al TOMAR el turno; se pueden sumar tomas mientras se espera.
- `tomas/_eventos2d.json`: animaciones 2D que ya están en `efectos.py`, en segundos locales, para que `chequeo.py` las cuente.
- `sonidos/`: 25 sonidos (tres recortados con desvanecido) oficiales (agua, burbujas, vaca) copiados de los assets del juego instalado, porque el kit no los traía.

- `op` en un mob solo lo prende o apaga; para verlo transparente de verdad, `fantasma=[[t,0-1]]` (T2, T9). Ojos de día: `ojosDia`, porque con sol el brillo normal los lava a blanco.
- Un tipo de capa que ya exista en `atlas.js` GANA al del módulo (`lluvia_mc` tronó T8): la mía se llama `aguacero_mc`.
- Arena y nieve a pleno sol se queman (255,255,120-250): `apagon_mc` con `sol` .46-.76 en T2 y T4.
- Puertas: `facing` dice hacia dónde ABRE quien la puso; una puerta al ras del muro oeste es `facing="east"`. Con `west` queda hundida y no se ve de lado (T4).
- Hojas de roble pálido: sin tinte de bioma (`BQ.FOLLAJE_FIJO`), si no salen verdes.
- Los avisos «sin evento nuevo» de `repetidos.py` no cuentan las animaciones 2D; los de `chequeo.py` sí.
- Capas del lote 3: `microfono_mc`, `grietas_mc`, `escombro_mc`, `tnt_mc`, `mecha_mc`, `objeto_mc`, `placa_mc`, `silla_mc`, `dientes_mc`, `parpado_mc`, `aguacero_mc`, `cielo_gris`.

- **Arena o nieve muy amarilla:** antes de tocar el sol, busca una `luz_mc` de color saturado cerca (en T2 era el fogonazo del cañón).
- **Parpadeos (`parpado_mc`):** escriben profundidad para dar negro liso; sin eso, las capas translúcidas se ven como negativo azulado.
- **`sueltos.py`:** `python sueltos.py T8:8.8,17.7 T4:20.2` saca cuadros sueltos a `previews/atlas/_fix/<T>/` sin borrar las hojas. Dentro de turno.
- **Capas nuevas:** `pegado_mc` (losetas en huesos), `flor_mc` (flor en mano o suelta), `cifras_mc` (número en bloques), `silueta_mc` (sombra pixelada que cambia); opciones `latePiso` (warden), `tumba` (strider ladeado), `foco` (micrófono).

## T1 con los tiempos definitivos (segundo local = segundo del video; 0.00-24.46)
| Voz | Segundos | Se ve |
|---|---|---|
| «Listen to this.» | 0.31-0.87 | aldea de noche, el phantom cruza la luna |
| pausa: `demo_phantom` entra en 1.065 (picos medidos 1.27 y 2.32) | 0.87-4.36 | baja en picada; ojos llenando el cuadro en ~2.2, con el 2.º grito |
| «That's a phantom…» | 4.36-8.52 (phantom 4.68 · scream 6.16 · baby 7.66) | vuelve a cruzar sobre el tejado; la cámara baja al bebé que llora |
| «…Samuel … monster … sleep … own baby screaming» | 9.32-18.74 (Samuel 10.80 · monster 12.82 · own 16.50) | hombre junto al tocadiscos; phantom por el hueco del techo; anillos del bebé al tocadiscos |
| «…buried … heavy … sky … every world» | 19.05-24.17 (heavy 20.35 · sky 22.20 · every 22.89) | los anillos se tuercen, suben y salen tres phantoms alrededor de la luna |

## Lote 2 (segundos LOCALES; al video se suma el inicio de la ventana)
- **T13** (573.33-596.99): official .66 · secret 5.84 · collapse 8.85 · dimensions 9.79 · blocks 11.55 · taking 15.07 · slow 18.96 · eternity 21.80.
- **T14** (596.99-615.40, empieza donde acaba T13): hole .41 · filled 2.41 · progress 5.72 · Thirteen 8.59 · baby 11.15 · gun 11.97 · sick man 12.85 · cat 13.93 · lost pet 14.75 · world 17.31.
- **T11** (445.68-491.86): sonidos demo solos en 10.2-12.4 · 20.3-24.4 · 32.7-35 · 37.6-40 · 41.3-43.
- **T12** (500.58-533.04): blue .44 · chance ~3.6 · count 9.42 · 1,200 13.56 · whole world 17.04 · canals 19.96 · Xochimilco 20.56 · almost gone 23.96 · entire species 30.24.
- **T10** (390.30-442.31): designs 1.72 · cow 7.38 · flicker 12.40 · final 15.57 · souls 20.57 · heart 28.82 · blind 34.69 · Spectator 37.23 · intended 43.75 · heartbeat 50.75.

## Lote 3b (segundos LOCALES; al video se suma el inicio de la ventana)
- **T6** (238.68-261.84): Castle 1.08 · Sky 1.72 · giant robot 5.70-6.36 · moss 7.46 · empty city 9.36 · people gone 10.95-12.49 · offers flower 14.07-14.67 · grave 16.23 · corte a juego 17.33 · villager 20.01 · remember 20.63 · flower 21.65.
- **T7** (262.72-283.80): Nether 3.46 · crying 5.24 · demo solo ≈6.69-9.2 · Rosenfeld's cat 9.51-10.31 · habit 12.84 · woke him up 14.12 · sounded human 15.02-15.82 · microphone 18.44 · complained 19.90.
- **T3** (100.40-126.62): purple 2.12 · shiver 3.52 · sad 4.78 · worse 7.22 · early build 8.73 · pulled its legs 11.19-12.75 · bounced 14.14 · damage 16.42 · died 17.94 · Brandon Pearce 20.35 · took it out 23.31 · cold 25.19.
- **T5** (194.16-214.33): asked .59 · kid 2.90 · cookie 9.05 · kills 9.37 · three 12.71 · thirty-eight digits 13.83-15.64 · ender dragon 16.78 · two hundred 18.30.
- **Trampas del lote 3b:** en el Nether `M.cima()` devuelve el TECHO: usar `suelo()` de `T3()` (los hongos habían quedado encima de la bóveda). Ajustar un encuadre con `proy.py` no basta con mobs grandes: el ghast mide ~4.5 bloques sobre su `y`. Gato dormido = `ovillo` (hecho bolita, respira) + `texturas/gato_dormido.png`; el `echado` del juego lo pone de lado y desde aquí no se le ve la cara. `encoge` del strider ACORTA las patas (escala), no las sube.
- **Estado 27-dic 17:15:** las 14 RENDERIZADAS (`render/`), sin negros ni congelados en T6, T7, T3 y T5. Trampas nuevas: `mira` acepta `maxV` (tope de cabeceo en radianes; sin él el cuello se dobla 40° si el blanco está cerca y abajo); `macizo=True` + `fantasma` = translúcido sin caras internas; `tinteRGB=[r,g,b]` (> 1) aclara sin lavar la boca, `blanco` la borra; `item_mano` acepta `muerde` y `t1`; `lagrimas_mc` acepta `hueso`, `ojo` y `cae`; `microfono_mc` acepta `oscuro`. `sueltos.py T3:22.6` = cuadros sueltos en `previews/atlas/_fix/`.

## Comparación con el juego
- Con cuadros de los clips de `medios/`: ravager, enderman y ajolote coinciden. **Sin cuadro claro en `medios/`:** warden, pillager y evoker; esos salen del modelo y la textura oficiales, pero no se cotejaron con una captura.

## Decisiones sin el usuario
- T6: ciudad flotante INVENTADA (ladrillo de piedra con musgo del juego); no se copia ningún plano ni el robot de la película. El musgo del gólem es licencia nuestra: en el juego no lo tiene.
- T7: la sombra que pasa de ghast a gato y el estudio junto a la lava son metáfora; el ghast abre la boca al mismo tiempo que el gato.
- T5: el número es Float.MAX_VALUE de Java exacto (3 y 38 cifras más), en bloques con la letra del juego.
- T3: el strider «viejo» es el modelo de hoy con las patas metidas; no hay captura de esa versión. Brandon Pearce lleva la piel `sunny` del juego, no es su retrato. T5: el niño es `makena`.
- T8: es de día con tormenta, no de noche: el creaking también sale con tormenta y así se lee en un celular.
- Personas reales con pieles del juego que NO son retrato suyo: Rosenfeld `ari` (T2 y T4), Jeb `noor`, Anthony Toczek `kai`, Ryan Holtz `zuri`, la dueña de Toast `alex`.
- T9: las crías nunca llevan `white_splotched`, porque se parece a Toast.
- T8, T4, T2, T9: los mobs salen del modelo y la textura oficiales; NO se cotejaron con capturas.
- T12: el banco es de 1 200 ajolotes contables (`window._banco`). Las chinampas (`T12c`) solo existen con la cámara fuera del agua; se prenden y apagan en el cuadro en que cruza la superficie.
- T10: los 175 diseños no se inventan uno por uno: es el modelo del warden cambiando de proporciones. El rótulo da la cifra.
- T10: la vista por los ojos del warden es la misma cueva iluminada, sin el filtro del juego.
- El bebé va SENTADO en la cama, no acostado: acostado no se le ve la cara desde donde puede estar la cámara.
- Samuel Åberg = modelo Steve junto a un tocadiscos (no hay retrato suyo ni se inventa uno).
- Se retiró media pared y techo del lado este de la casa para ver al phantom desde dentro.
