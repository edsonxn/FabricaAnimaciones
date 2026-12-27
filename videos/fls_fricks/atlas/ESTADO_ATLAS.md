# ESTADO ATLAS · fls_fricks (camarada Gavilán) — 26-dic-2026
- Kit: `nucleo/atlas3d/albion/juego.js` (biblioteca) + un módulo por toma `fls_t1.js fls_t2.js fls_t4.js` · tiempos y cámara: `atlas/tomas.py` → `tomas/T*.json`, `_lista.json`, `_marcas.json` (sale de `timeline.json`; sin él, estima con los wav de `voz/cands`).
- Cuadros: `turno.py --yo fls_fricks "python videos/fls_fricks/atlas/cuadros.py T1 0 3 5 -- T2a 1 2"` → `cuadros/<T>_hojaN.jpg`.
- Piezas en `C:/FabricaPesados/albion/glb` (fuera de git): `mundo_*` (mapa 3D ACTUAL del juego, no el de 2020), `anim/human.glb` (55 clips), `pj2/`, `armas/`, `hideout_steppe_c1..t3` (obra por fases), `zonas_mundo.json` (418 zonas con nombre y posición; error mediano .26 u).
- El mamut de guerra usa las animaciones del mamut salvaje (`mob_hide_mammoth_01`): mismo esqueleto.

- **Ensayo sin GPU:** `N=8 node nucleo/atlas3d/ensayo.mjs videos/fls_fricks/atlas/tomas/T2b.json 1 4 6` → errores, posición en pantalla de cada persona, quién tapa. No dibuja: luz, color y tintes solo se ven en cuadros.
- Orden al salir `timeline.json`: `tomas.py` → `sonidos.py` → `lista.py` → ensayo → chequeo. Render a `render/_crudo/<T>.mp4` → `rotulos.py <T>` → `render/<T>.mp4`.

## En curso (26-dic)
- ✔ ESCRITAS las 11 tomas (T1 T2a T2b T3a T3b T4a T4b T5a T5b T6 R), tiempos FIRMES de `timeline.json` (26-dic 14:47): 183.6 s de 502.86 = 37 %. Todas corren en el ensayo sin errores; `chequeo.py` y `repetidos.py` 0 ERROR (repetidos solo ve tipos de capa, no el contenido de los módulos).
- ✔ `_sfx.json` de las 11 (23 sonidos nuevos de ElevenLabs cuenta 4 + biblioteca; «palmada» sintetizada) · ✔ `LISTA.md` · ✔ `rotulos.py` probado sobre fondo liso.
- ✔ Lote 1 VISTO (26-dic 15:00). Corregido: herrajes, pelo y tela quemados en blanco (`doma` en juego.js comprime solo las luces; pelo de colores con texeles de la paleta), monedas pegadas al lente (`K.ojo`), T1 el corro mira la bóveda vacía y el cofre sale hasta «tested», T2a niebla tapaba la bajada + camino suave + ropa interior oscura, T4a REDIRIGIDA (empieza dentro de la bóveda, cuerno colgado, sale la carreta), T4b el novato queda con el MISMO equipo que vuela (T8 placas), patio más ancho y más luz.
- ✔ Bordes pegados a los cortes de `beats.json` (26-dic, lo pidió Tlacuache; `corte()` en tomas.py): T3a 81.266, T4a → 148.899, T4b → 177.573, T5a → 257.556, T6 335.571; después también T3a → 106.100 y T5b → 289.001. T3a ganó 1.8 s en «It was nice»: el oficial saluda a los novatos. Total 183.6 s. Los fundidos de efectos.py ya van en seco donde el borde cae en corte.
- ◐ 5 ingredientes de la miniatura (los pidió Tlacuache): `miniatura.py` + `albion/fls_mini.js`, dentro de `lote_n.sh` justo después de T1 → `../miniatura/{salon,ladron,cofre,novato,mapa}.png (mapa = prueba A/B §R86, losa de la zona 2344 con el territorio calculado por cercanía)`; segunda opción de cada uno en `cuadros/_mini_*/`. Falta mirarlos.
- ✔ Lote 2 VISTO (26-dic). Corregido: herrajes de los cofres (salían blancos), monedas del saco (la máscara de luz ahora se multiplica por su color), manchas negras bajo las matas, cámara de T1 al centro, piezas de T4b que tapaban al novato, «CLAP» en una línea, muro que se acababa en T3b, barra negra de T5b, primer cuadro de T6 y su mata seca, armas cortadas en R, brinco a la silla en T2a.
- ◐ Lote 3 formado (`lote_n.sh`) con esas correcciones. Sigue: mirarlo → revisor aparte (`docs/revisor_atlas.md` + `atlas/voz_por_toma.md`), T1 primero → render. Miniatura: nueva `ladron_cara.png` (misma ropa sin embozo; el modelo del juego no trae capucha, solo embozo).
- ⏸ `novela_ermitano` y Tamriel van antes: ningún render largo hasta que terminen (avisos de Tlacuache, 26-dic).
- Si `timeline.json` vuelve a cambiar: repetir `tomas.py` → `sonidos.py` → `lista.py` → ensayo → chequeos.
## Falta
- Mirar el lote 2 y corregir → revisor Opus aparte → T1 primero, medir s/hora → resto.

## Decisiones sin el usuario
- Vaciado = las cosas vuelan solas hacia la mochila del elegido, con aplausos: es la metáfora, por eso lleva DRAMATIZED. Tesoro PLATEADO (el oro salía muy amarillo).
- Mapa ACTUAL del juego; ningún letrero lo fecha en 2020. Escondites en Deathwisp Bog, Thunderrock Ascent, Darkbough Snag, Glacierfall Fissure y Sunfang Wasteland (zonas negras reales, ilustrativas).
- Soborno = rumor: rótulo «SUSPECTED, NEVER PROVEN». El youtuber del experimento es un personaje genérico, sin nombre en pantalla.
- Tela «CLAP» nuestra (el nombre es el real de la alianza).
- En el último tercio (desde 335.2 s) cae R (4.6 s, el remate) y, por 0.35 s, T6 entera (335.6-351.5): la escena `test` pedida empieza justo ahí. Se deja.
- ◐ Notas de Tlacuache (26-dic, 9 puntos) APLICADAS en código, lote 4 formado: herrajes de fierro y foco del cofre vacío a la mitad (T5b); saco 37 % más chico, más abajo y con monedas de plata; T1 18.9-21.9 la cámara entra a la bóveda pelada y la última moneda rueda en primer plano; luz tras la reja de T3a a la cuarta parte; T2b arranca desde lo alto y una onda recorre el mapa en «Queen»; T4a la carreta ya viene con farol en «storms the gate»; menos brillo en R. Falta: mirar → revisor aparte → render (T1 primero), sin esperar a Tlacuache.
- ◐ Lote 4 VISTO: los cofres seguían blancos. CAUSA REAL: su material `BUILDING_BASE_SPECULAR_EMISSIVE` se encendía entero (la textura es gris neutra, la tiñe el cliente) → `matCofre(m, pieza)` en `juego.js`: fierro + madera propios. También: estantes con armas T8 que salen de ahí (`K.apoya`), carreta de T4a sin halo blanco, matas `veg_dry_a` (tablas rojas) cambiadas, portón de T2b visto de frente, aplauso + candados juntos en T3a, pizarra de T5b fuera del cofre, «PARAPHRASED» visible en la nota. Lote 5 formado: `lote_n.sh T1 mini T4a T2b T3a T5b T6 R T2a T3b` (ahora acepta nombres).

- ◐ Lote 5 VISTO: cofres ya de fierro y madera. Ronda 6 (en la fila): portón de T2b estaba metido DENTRO del muro (pz 4.05→5.55 H), las matas «rojas» eran `veg_grass_a` con la textura del suelo (→ `veg_flower_a`), capa blanca del ladrón → vino (`tine` en juego.js), T5b y `cofre.png` con el cofre de tablas (`lootchest_regular_01`, piso de madera), «PARAPHRASED» libre del sello, telas CLAP enteras, T6 más abierto. Sigue: mirar → revisor aparte → renders, T1 primero.

## Revisor aparte, 1.ª vuelta (26-dic, ~16:20) y arreglos (~16:35)
- R ✔. T5a, T5b, T6, T2a, T3a, T3b, T4a, T4b ✗. T1 y T2b aún sin pasar por el revisor.
- Causa de raíz de capuchas y armas sueltas: cada pieza del juego trae SU pose de reposo y `C:/FabricaPesados/albion/ropa.py` usaba la de la primera. Corregido ahí y rehechos bandidoA/B, viajero, viajero0 (con botas), ladronH (con pelo), ej1, ej2, ej11 (los viejos en `glb/pj2_v1`).
- Los gestos del juego encogen el arma al 1 %: `o.fijas` en `K.persona`/`K.horda` la deja en la mano (T4b).
- T4a: campana de alarma nuestra colgada de su viga (el juego no trae una) y guardias junto al muro. T3a: emboscados fuera de los barriles. T3b: paga un encapuchado (no el ladrón) y las bolsas van en el suelo. T5a: polvo sin franjas. T5b: una llama por vela. T6: asoman armas de los cofres.
- Siguiente: mirar los cuadros nuevos → revisor aparte por toma → `forma.sh` de cada una con ✔, T1 primero.
- 2.ª vuelta de cuadros vista por mí. Revisores aparte en marcha: T1 · T2a+T3a+T3b · T4a+T4b+T5b+T6 · T2b+T5a. T2b: rastrillo dentro de un vano de piedra; T5a: polvo aclarado. `cofre.png`, `ladron.png`, `ladron_cara.png` y `salon.png` vistas y buenas (avisado a Tlacuache).
- **revisión pre-render ✔ R, T4a, T5b** (revisor aparte Opus, 26-dic ~16:35, hojas de cuadros/). T1 ✗ (el corro atravesaba el cofre: corregido, sale por su lado), T4b ✗ (escudo tapaba la cara: fuera el gesto), T6 ✗ (equipados encimados: ocho con sitio propio).
- **revisión pre-render ✔ T1** (revisor aparte Opus, 2.ª pasada, 26-dic). R renderizada: 19 s de reloj, 4.1 s por segundo de toma. En fila: T1 T4a T5b. T2a T2b T3a T3b T5a ✗ corregidas (bandido tras el caballo; reverencia sin cabeza; antorchas sin soporte y candado cortado; llama despegada; armas que se borraban al festejar): faltan cuadros y 2.ª pasada.
- **revisión pre-render ✔ T4b** (revisor aparte Opus, 2.ª pasada, 26-dic). En fila con R (muro alargado).
- **RENDER LISTO y visto: T1, T4a, T5b** (26-dic; sin negros ni congelados). Ritmo: 3.6-4.1 s de reloj por segundo de toma (~900-1000 s/h). Los mp4 empiezan en 1/30 y traen 1 cuadro menos que su tramo: congelar el último cuadro.
- **revisión pre-render ✔ T3a, T3b** (revisor aparte Opus, 2.ª pasada, 26-dic). Mirar T3a 24.78 en el render (antorchas de cerca).
- **RENDER LISTO y visto: R (muro completo), T4b** (T4b se repite: ej5 y ej8 iban sin coronilla; arreglado en ropa.py con cara y pelo completos).
- **✔ T5a** (revisor, 2.ª pasada). T2b ✗ solo por el giro de golpe del maestro (marcas de `mira` fuera de orden: `K.actor` ahora avisa «ORDEN» en el ensayo) y T6 ✗ solo por ej5 sin cráneo: corregidas, cuadros en fila (b50dtnda0). T3a/T3b en fila de render. T2a: cuadros de la espada en fila.
- **revisión pre-render ✔ T2a** (revisor aparte Opus, 2.ª pasada, 26-dic). En fila.
- **RENDER LISTO y visto: T3a, T3b** (sin negros ni congelados; T3a 24.7: antorchas enteras a los lados de la reja).
- **revisión pre-render ✔ T2b** (revisor aparte Opus, 3.ª pasada, 26-dic). En fila; también T5a y T4b (repetición).
- **RENDER LISTO y visto: T2a** (4.0 s por segundo).
- **RENDER LISTO y visto: T5a, T4b (definitiva, cabezas completas)**. Faltan T2b (en fila) y T6 (cuadros en fila, luego revisor).
- **RENDER LISTO y visto: T2b.** T2a: Tlacuache pidió repetirla (robado con pantalón corto oscuro: ropa.py `pantalon()`, viajero0.glb rehecho); cuadros en fila. T6: cuadros en fila, luego revisor.
- **revisión pre-render ✔ T6** (revisor aparte Opus, 26-dic). En fila de render.
- T2a: pantalón ✔ en cuadros 13.3-16.5 (acostado, levantándose, de pie). Repetición en fila.
- **RENDER LISTO y visto: T6.** Solo queda la repetición de T2a (bk4ul9yde).
- **RENDER LISTO y visto: T2a definitiva (17:37).**
- **✔ ENTREGA COMPLETA (26-dic): 11 de 11 tomas** en `atlas/render/` con su `_sfx.json`, 1080p a 30 fps, sin negros ni congelados. 183.7 s de tramo; cada mp4 empieza en 1/30 y trae 1 cuadro menos: congelar el último. Sin commit (lo hace Tlacuache).

## v2 (26-dic, kit «vestir» del Ajolote) · ◐ en curso
- v1 guardada en `atlas/render/_v1/` y `atlas/tomas/_v1/`. Tiempos iguales.
- `tomas.py`: `vestir.viste` en las 11 + capa final `fls_v2` (`nucleo/atlas3d/albion/fls_v2.js`, mis arreglos; no se tocó nada del Ajolote). `rotulos.py`: fuera los `z_*` de T2a/T2b.
- Arreglado: T4b armadura en maniquí del juego, y lo que llega se queda puesto · T1 la nota sale por la izquierda · T3b 33 monedas grandes contables en vez del chorro · T4a jala la carreta de las varas · T5b letrero DAYS.
- Pies (todas): `ensayo.mjs` con `PIES=1` mide patinazos. En `juego.js`: paso acumulado, piernas y cadera caminan aunque el torso gesticule, pasos hacia atrás, velocidad pareja en curvas. T3a: el cruce ya no recorre 28 m en un segundo (los mismos actores ya esperan en el corro).
- Hojas comparadas v1|v2: `atlas/cuadros/<T>_vsN.jpg` (las viejas en `cuadros/_v1/`).
- **revisión pre-render ✔ T1, T2b, T3a, T3b, T5a, T5b, T6, R** (revisor aparte Opus, 26-dic ~21:55, hojas v1|v2). ✗ T2a (cuña celeste en el cielo), T4a (cuerda atravesada), T4b (cuatro brazos): corregidas en `fls_v2.js` + gustos finos; 22:15 en 2.ª revisión. En fila de render: T3b, T5a, R (sin cambios desde su ✔).
- Decisión: T4b sin DRAMATIZED, igual que en la v1 (es ilustración de una cifra, no una escena contada).
- **revisión pre-render ✔ T2a, T4a, T4b** (revisor aparte Opus, 26-dic 22:29, 2.ª y 3.ª mirada, hojas de cuadros/). En fila de render.
- **RENDER v2 LISTO y visto: R, T5a, T3b, T1, T2b, T3a, T5b, T6** (mismos cuadros que la v1, sin negros ni congelados; `mira.sh`).
- **✔ ENTREGA v2 COMPLETA (26-dic, 22:35): 11 de 11** en `render/` con los mismos nombres, duraciones y número de cuadros que la v1 (en `render/_v1/`), rótulos quemados y `_sfx.json` al día (cambian T3a, T3b y T4b). Sin negros ni congelados. T2a se repitió para que los nombres del mapa se apaguen antes de cortarse. `chequeo.py` 0 ERROR, `repetidos.py` 0 reciclajes. Sonido no escuchado en mezcla.
- Flojo, anotado y no corregido: T3a 18.5-19.8 y final (CLAP cortado en la orilla; ya se leyó entero en 9.8) · T4a 9.0 (pies del guardia fuera) y 12.8 (barril encajado en un saco) · T4b 2.9-3.05 (brazos dobles bajo el destello, dos cuadros), 3.9 (escudo plano atraviesa el brazo) y punta de la espada fuera de cuadro · T2b 11.1 (charco claro a la derecha) · T2a 4.9-5.2 (rocas moradas en corro).
- Nunca sacar un tramo suelto de T4b que empiece a media toma: la caja se centra bajo las botas al inicio.
