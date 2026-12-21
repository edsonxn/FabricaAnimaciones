# Atlas 3D: wow_hardcore_reglas (sesión vinculada de tomas, 16-dic)

Las tomas están en `atlas/tomas.py`, en tiempo LOCAL (g0 = 0). `_lista.json` usa un desplazamiento PROVISIONAL de 21,0 s (`OFF["G"]`) hasta que `tiempo` dé el ancla de «Y el mapa es casi el mismo».

## Formas 3D (cada una es única en el video)
| Toma | Dur | Frase | Forma | ★ |
|---|---|---|---|---|
| G0 | 1,5 s | «Y el mapa es casi el mismo» | Mesa con velas y el mapa del mundo clásico; la cámara avanza y se desenfoca | principio 3 |
| G1 | 9,1 s | «…donde murieron esos tres millones siguen ahí, esperando. / Son quince reglas…» | Dos oleadas rojas. Kalimdor (Baldíos, Durotar, Costa Oscura, Teldrassil): tumbas de kodo. Reinos del Este (Argénteos → Dun Morogh → Poniente → Elwynn): lápidas con latido (nova). Cada marca tiene el tamaño de sus muertes. Después Elwynn SUBE en losa (mapa M de la zona) con un cementerio: monumento, lápida grande, reja, cruces, tumba abierta, ataúd, esqueleto tendido, niebla, ceniza y luz de luna fría. La cámara baja a ras y mira arriba, y vuelve al mundo con las 8 zonas latiendo. | principios 2 y 5 |

## Revisión pre-render (§R78)
- ✔ G0/G1: hojas en `atlas/cuadros/hoja_G.jpg` (12 cuadros) y `hoja_G1_v2…v6.jpg` (cada arreglo).
  - Encuadre: el sujeto entra entero.
  - Nada en pose T (el esqueleto está tendido).
  - Lápidas de frente (giro −90).
  - Utilería apoyada en la losa (losasPisables).
  - Arreglos tras mirar las hojas:
    - Se quitó el sello: dejaba rastros de puntos negros.
    - Las tumbas de Brill no se veían por planas; se cambiaron por tumbas de kodo.
    - La losa de Elwynn se veía antes de subir; ahora tiene `sale`.
    - El aura de Elwynn formaba un muro gris en el 3D; ahora se apaga.
    - El rojo lo bañaba todo a ras: luces rojas apagadas durante el 3D y `brilloK` bajo.
    - Fuera la fosa común y el marco de tumba, que tapaban el primer plano.
- `chequeo.py --canal cronicas_warcraft`: 0 ERROR. Los 7 AVISO están justificados:
  - mesa a incl 38, como la referencia;
  - losa a 4,4 a propósito, para que cuente como 3D grande con rasante §R73;
  - rasante revisado en cuadros;
  - reparto U21 que solo tiene sentido con el video entero;
  - el cuidado de tumbas de Kalimdor se sale un poco del cuadro durante el zoom.
- `repetidos.py`: 0 reciclajes y 0 huecos.

## Capa 2D que falta (la pone el hilo con mg_atlas, sobre las anclas de `render/G1.anclas.json`)
- `zona_<z>`: calavera + cifra de muertes, encima de cada lápida, en el momento de su oleada:
  - Kalimdor: Baldíos 83 434, Durotar 78 608, Costa Oscura 77 331, Teldrassil 68 005;
  - Reinos del Este: Argénteos 32 947, Dun Morogh 97 608, Poniente 110 043, Elwynn 127 819.
- Total «≈ 3 000 000» cuando vuelve al mundo, y «15 REGLAS» al final.
- Nombres oficiales en ES: Bosque de Elwynn, Páramos de Poniente, Dun Morogh, Los Baldíos, Durotar, Costa Oscura, Teldrassil, Bosque de Argénteos.

## Decisiones sin el usuario
- Hay que comprobar que la cifra de Argénteos (32 947, del guion) va en el ORDEN correcto: es la menor y por eso abre la oleada del este.
- Las zonas del mapa del mundo son contornos A MANO (`mapas/zonas_mano.py`): el relleno automático se escapaba. Están comprobados en `mapas/_zonas_mano_hoja.jpg`; son aproximados y de lejos se leen bien.
- La losa de Elwynn usa el mapa M de la zona, encajado en un mundo de 8k (`mapas/losa_elwynn.py`).

## Pedido de exports
`atlas/pedido_exports.md`: Dun Morogh, Teldrassil, Barrens/Durotar/Silverpine/Tirisfal/Thousand Needles (parcial), y las criaturas spirithealer, ghost, voidwalker, kobold, skeleton, abomination, worgen, wendigo, banshee, zombie. El Trampero Defias es un humano (personaje), no una criatura.

## Render de prueba (16-dic 16:33)
- `render/G0.mp4` (1,5 s) y `render/G1.mp4` (9,1 s), cada uno con su `.anclas.json`. El render tarda unos 20 s por toma; hoja en `render/_hoja_G1.jpg`.
- Ritmo medido: ≈ 10,6 s de Atlas en ≈ 1 h 10 min, contando el pedido, los contornos del mundo y la textura de la losa. Lo que se puede reusar ya está hecho, así que se esperan unos 35-45 s por hora para las siguientes.

## Anclas reales (timeline.json, 19:57 = 1196,9 s) · cuota §R64: 240-360 s, ≥ 144 s antes de 419 s y nada después de 838 s
| Toma | Global | Frases |
|---|---|---|
| G0 | 26,4 → 28,4 | gancho_3 «Y el mapa es casi el mismo» (mesa) |
| G1 | 28,4 → 38,4 | «Los sitios…» 28,50 → oleadas · «ahí, esperando» 32,0 → losa de Elwynn · «Son quince reglas» 34,31 → vuelta al mundo |

### Plan del bloque 1 (antes de 419 s; meta ≈ 185 s) y siguientes
| Toma | Global aprox. | Idea |
|---|---|---|
| p15 | 69,9 → 89,6 (≈ 20 s) | Cementerio de Colina del Cuervo (Bosque del Ocaso): el fantasma (azul) sale del cuerpo; «resucitarlo allí» → se va a otro reino; «camino de vuelta… cerrado» → la reja del cementerio se cierra con candado rojo |
| p14 | 137,5 → 156,2 (≈ 18 s) | Las 6 capitales se encienden en ámbar; interruptor de «autosuficiente» que se apaga en una y queda sellado |
| p13 | 186,6 → 238,1 (≈ 25 s) | Contador de 35 000 + Encrucijada (Los Baldíos): un hechizo de área junto al campamento → marca de JcJ que se enciende y la otra facción llega |
| p12 | 273,6 → 300,5 (≈ 20 s) | Fila de 15 duelos ganados; la lápida del nivel 40 cae |
| p11 | 303,0 → 346,9 + 371,0 → 390,8 (≈ 50 s) | Claros de Tirisfal → Monasterio Escarlata: candado de 24 h en la entrada, «1 entrada al día», el tanque al frente |
| p10 | 392,9 → ≈ 440 (≈ 40 s) | Zona del enemigo con borde que brilla: el bicho persigue y se vuelve al cruzar el borde; huir hacia otro grupo |
| p9 | ≈ 483 → 535 (≈ 40 s) | Aquelarre del Filo Ardiente (Durotar) y la Mina Abisal / Cantera de Jaspe (Elwynn) |
| p6 | ≈ 750 → 790 (≈ 30 s) | Élites que patrullan en el Bosque del Ocaso (Mor'Ladim, Tiritas) |
Total previsto ≈ 255 s (21 %).

## Render ✔ (16-dic, 17:5x) — PRIMERA ENTREGA LISTA
- `render/G0.mp4` (2,0 s) → global **26,4-28,4** · `render/G1.mp4` (10,0 s) → global **28,4-38,4**; anclas en `render/G1.anclas.json` (`zona_<z>` para la calavera + cifra de cada zona). Hoja: `render/_hoja_G1.jpg`.
- Arreglos tras mirar el video (no salían en los cuadros sueltos): auras de TODAS las zonas apagadas en el 3D (su filo era un muro); sin cielo y bruma de ambientación del color de la niebla (#4d4447): con la beige por defecto el fondo vacío salía como paredes a los lados del plano bajo.
- `chequeo.py`: 0 ERROR por toma (el único ERROR es la cuota del video entero: 12 s de 240). `repetidos`: 0.
- Lección kit: revisar el plano bajo en el MP4, no solo en `--cuadros` (la bruma/cielo se veían distintos).

## Bloque 1 — tomas (16-dic, tarde) · `_lista.json` = segundos GLOBALES
| Toma | Global | Frases | Estado |
|---|---|---|---|
| G0 | 26,4 → 28,4 | gancho_3 (mesa) | ✔ render |
| G1 | 28,4 → 38,4 | gancho_3-4 | ✔ render |
| P15 | 69,6 → 89,6 | «Si mueres… fantasma» → «camino de vuelta… cerrado» | revisión pre-render ✔ P15 · ✔ render 20 s |
| P14 | 112,2 → 145,6 | «autosuficiente» → «no se vuelve a encender» | revisión pre-render ✔ P14 · ✔ render 33,4 s |
| P13 | 204,0 → 237,6 | «barra pe ve pe» → «marcas que no viste» | revisión pre-render ✔ P13 · ✔ render 33,6 s |
| P12 | 273,6 → 300,5 | «quince duelos seguidos» → «al cuarenta que lo aceptó» | revisión pre-render ✔ P12 · ✔ render 26,9 s |
| P11 | 303,0 → 343,4 | «una sola entrada al día» → «un día perdido» | revisión pre-render ✔ P11 · ✔ render 40,4 s |
| P10 | 392,9 → 433,6 | «huye hacia el borde» → «cambiar de muerte» | revisión pre-render ✔ P10 · ✔ render 40,7 s |
| P9 | 478,4 → 511,4 | «nunca entres a una cueva» → «orcos y trols» | revisión pre-render ✔ P9 · ✔ render 33 s |
**Total 240,0 s = 20,0 % (piso justo).** `chequeo` 9 tomas 0 ERROR · `repetidos` 0 reciclajes. Todo < 838 s; ≥ 60 % antes de 419 s ✔ (G0-P10 = 207 s).
⚠ Si el director recorta CUALQUIER toma, la cuota baja del 20 %: avisar y alargo P9 hasta 525 s (Mina Abisal/Cantera de Jaspe en Elwynn) o meto p6.

### Qué pasa en cada una (para la capa 2D del director; anclas en `render/<T>.anclas.json`)
- **P15** (Bosque del Ocaso, cementerio de Cerro del Cuervo): losa sube 70,0 · haz frío + el FANTASMA azul sale del cuerpo 71,9 (ancla `fantasma`, `cuerpo`) · camina dejando huellas azules 73,0 · un amigo enano llega corriendo y llora 74,6 (`amigo`) · estandarte azul de la hermandad 77,5 (`hermandad`) · «Después…» la losa baja a mini y la cámara respira en el mapa 79,0 · portal ámbar brota 79,8 y se abre 82,3 (`portal`) · el fantasma entra 83,5 · CADENA roja delante del portal 86,3-87,8 (`cadena`) · vuelta al mapa 88,7-89,6.
- **P14** (Durotar, mapa del mundo): sello ámbar 114,3 · el novato orco sube 115,0 (`novato`) · recuadro del juego «Autosuficiente: Sin correo / Sin casa de subastas / Sin comercio / ACTIVO» 118,4 · caminos del correo (120,4) y de la subasta (124,0) desde Orgrimmar se cortan antes de llegar · jaula ámbar 125,0 · caja que rebota fuera 127,9 · al sesenta crece 131,8 + estandarte rojo 132,9 (`titulo`: aquí va el TÍTULO en 2D si el director lo pone) · un trol «que sí comerció» 135,0 · OJOS rojos sobre Orgrimmar 138,4 · camino a la capital 139,6 · «ACTIVO» tachado + sello apagado 142,8 · el sello parpadea y muere 144,2.
- **P12** (mapa M de Orgrimmar, Circo de las Sombras): campeón orco sube 275,6 (`campeon`) · 15 aros I-XV alrededor del circo y la ficha salta uno por duelo 276,8-282,4 (`quince`) · sube el «cuarenta» (renegado, Horda) 279,3 (`cuarenta`), pelean, muere 282,7 · placas «MURIÓ A NIVEL 40» + «DUELOS GANADOS 15 · EN UNA SEMANA» 284,2, se congelan 287,1 y se agrietan 288,9 · reloj de piedra con tramos 1-10…31-40 que se encienden y la aguja se clava 285,6-288,9 · flecha roja del campeón al retado 290,4, se corta 293,2 · el que rechaza se va caminando y se desvanece 294,3-298,0 (`rechazo`) · estandarte negro sobre el cuarenta 297,4 (`recuerdan`).
- **P11** (mapa M de los Claros de Tirisfal, Monasterio Escarlata): celda de hierro brota 304,6 y se abre 308,6 (`celda`) · decreto «Bloqueo: Por debajo del nivel 60 / cada mazmorra: / al menos 24 horas» + sello «24 h» 310,9-317,6 (`bloqueo`) · el «sesenta» (Bolvar) camina a la celda, «No» + letrero «Nivel 60 / no entra con niveles bajos» 316,6-324,2 (`sesenta`) · balanza de XP «grupo parejo» vs «con un nivel alto» + «CASI NULA» 324,6-330,8 · 20 latidos ámbar (las 20 repeticiones) 331,1-334,6 · el sesenta vuelve (el amigo que te sube) y niega 335,3 (`amigo`) · estandarte negro 339,7 (`dia_perdido`).
- **P10** (mapa M de Mil Agujas): raya ámbar del borde con Los Baldíos (El Gran Elevador) 395,6 (`borde`) · un humano (Morganth) vs escórpido 398,6; huye con pisadas 402,2 y el escórpido se frena en la raya y vuelve 405,3 (`renegado`, `escorpido`) · «Antes»: tres buitres FANTASMA lo siguen medio mapa 409,6-415,2 · X de tinta en la salida 415,9 · flecha del combate a la salida 420,8 · ojos amarillos del campamento sin limpiar 425,9 (`campamento`) · estandarte rojo 429,8 (`otra_muerte`) + polvo 431,6.
- **P9** (mapa M de Durotar, Aquelarre del Filo Ardiente ≈ 42,68): la cueva brota con su túnel en rayos X 480,8 (`cueva`) · tres esbirros abisarios (recorte real) brotan en el túnel 485,4-486,6 · estandarte rojo en la boca 490,0 (`salida`) · 14 rastros de jugadores entran y se apagan con su X 494,0 (`rastros`) · flecha del Valle de los Retos a la cueva 499,4 · estandarte negro 504,2 (`nivel_diez`) · ruta del valle a la cueva 508,6. **Ancla `cifra` = sitio para «≈ 45 000» en 2D** (la voz: «casi cuarenta y cinco mil»).
- **P13** (mapa M de Los Baldíos, El Cruce): flecha del jugador sube por el camino 204,0 (`jugador`: aquí «/pvp» en 2D) · empalizada de El Cruce 206,9 · tres anillos rojos 209,8-213,2 · gota roja sobre el guardia trol 214,9 · aviso (pergamino) 218,4 → estandarte rojo de JcJ sobre el jugador 221,4 (`marca_jcj`; 1.er anillo roto) · hechizo de área (cono violeta) 225,2 (`aoe`; 2.º anillo roto) · las torres lo miran 228,8 · peones rojos de la otra facción salen 229,2 (`horda`) · 3.er anillo roto y la flecha se apaga 232,1 · grietas rojas «marcas que no viste» 234,6-236,8.

### Decisiones sin el usuario (bloque 1)
- **Sin modelos del juego para**: Mak'gora (no hay emote ni bandera del duelo: aros I-XV + ficha), esbirro abisario (sin glb: recorte real `wow_errores_forever/pegatinas/voidwalker.png`), centauros de Mil Agujas (sin glb: escórpido + buitres, que también viven en Mil Agujas).
- **Mak'gora = solo entre la misma facción**: en P12 el «cuarenta» es el renegado (Horda) contra el campeón orco; Morganth (humano) pasó a ser el que huye en P10 (Mil Agujas, sin bando).
- **P11 no repite wow_16dic at_p6** (portón + rastreador del Monasterio): aquí celda, decreto, balanza y latidos.
- **Elwynn (Mina Abisal/Cantera de Jaspe) fuera**: no tengo sus coordenadas en el mapa M con fuente; P9 acaba en 511,4.
- **Sin modelo del sanador espiritual ni del jugador** (wowexport/character/human vacío): el «aventurero» de P15 = PNJ humano `npc/solomon.glb` (muerto y su fantasma teñido); el «más allá / otro modo» = portal ámbar. Si llegan los exports, se puede cambiar.
- **P13 sobre el mapa M de Los Baldíos** (español, «El Cruce»), no sobre el del mundo: a la escala de El Cruce el mapa del mundo es pergamino liso. Copiado de `wow_raros_20_50/atlas/papel/baldios_4k.jpg` a `atlas/mapas/`.
- **P15 parte el 3D grande en dos** (≤ 14 s c/u): a «Después…» la losa baja a mini y la cámara sube al mapa 2,6 s.
- **Utilería**: cada archivo una vez en el video (repetidos 0): P15 = árboles del Ocaso, verja de hierro, montículo, tumba abierta de Alterac, esqueleto 02, cráneo humano 2, valla rota.

### Lecciones del kit (para `estilo_atlas3d.md`, no las toco: núcleo)
- `brillgraves0x` (Tirisfal) son camposantos planos ENTEROS: escalados riegan miles de puntos negros por el mapa. No usarlos como «una tumba».
- `puerta.intensidad` tiene que ser NÚMERO: con claves la luz sale NaN y apaga TODA la escena (cuadros negros desde su t0). `chequeo.py` no lo avisa.
- `ambiente.niebla` exp2 a 0,05 se come el mapa a dist ≥ 16: dejarla solo en los planos cercanos.
- `toma()` de tomas.py ahora pasa a local `camina`, `anims` y `golpes` (antes solo t0/t1/op…).
- Trampa propia: `t1=lr(…)` en una capa cuyo `t1` ya convierte `toma()` → se resta dos veces y la capa no sale nunca (la etiqueta 40, la balanza, la flecha del jugador de P13). `t1` siempre en segundos GLOBALES.
- `flecha` con `arco=0` cae del cielo (0 = falsy → arco por defecto): usar `arco=.08`.

## ✔ BLOQUE 1 ENTREGADO (16-dic, noche) — 11 tomas, 240 s = 20,0 %
MP4 en `atlas/render/`: G0 G1 P15 P14 P13 P12 P11 P10 P9 (`_hoja_<T>.jpg` = 16 cuadros de cada MP4, mirados). Anclas para la capa 2D en
`render/<T>.anclas.json`. Rangos globales en `tomas/_lista.json`. Ritmo medido: ~1 min de render por cada 10 s de toma.
- Arreglos tras mirar los MP4: el «VE AL» fijo de `etiquetas_nivel` (núcleo) no servía para «murió a nivel 40» → `contador_hielo`; el recorte del esbirro abisario venía con fondo negro → alfa por brillo (`img/esbirro_abisario.png`); la cueva de P9 salía gigante → boca .8 y cámara a 15-17.
- Pendiente opcional (no hace falta para la cuota): p6 (élites del Ocaso, ~750-790) si el director recorta alguna toma.

## P6 (17-dic) — élites del Ocaso, 755,0-784,9 s global (29,9 s) · total `_lista.json` = 269,9 s = 23 %
- Qué pasa: Hogger (modelo gnoll del juego) sale de la tierra y patrulla el SO de Elwynn 755,4-766,7 (ancla `hogger`) · fichas 1-2-3 de los que se lleva 761,2-764,6 · Camino de los Argénteos: zarpas rojas 766,9 + 7 esqueletos 769,7 (`arugal`) · Ocaso: la ronda de Mor'Ladim en lazo rojo alrededor del Cerro del Cuervo 774,9 (`morladim`) y el camino de Tiritas a Villa Oscura 777,2 · lámina con la captura de Tiritas 780,1 (`tiritas`, abajo a la derecha) · ancla `cifra_ocaso` libre · sale a vista general 784,9.
- Sellos del director arriba al centro (y≈190): no tapan nada (ahí solo hay letras del mapa).
- Revisión pre-render ✔ P6 (cuadros cada ~2 s y en cada ancla) · chequeo 0 ERROR · repetidos 0 reciclajes · ✔ render `render/P6.mp4` + `_hoja_P6.jpg` mirada.
- **Decisiones sin el usuario:** no hay modelo de huargen, abominación ni esqueleto → el Hijo de Arugal va con zarpas + esqueletos, Mor'Ladim con su ronda y Tiritas con su captura del juego (`img/tiritas.png`). Hogger = gnoll del juego (piel de cachorro de Crestagrana). Fuera: `arugal.png` (es Arugal, no su hijo) y `morladim.png` (arte chibi). Rutas finas (guion .35, sin punta) porque las de serie hacían manchas.

## Arreglos pedidos por el director (17-dic)
- **P14:** tooltip «Autosuficiente» a alto 2,1, letra crema #f3e6c8 (el «ACTIVO» sigue en oro), entra en 112,6 (la voz dice «autosuficiente» en 112,42) y se recoge en ~125,9, al entrar la jaula; cámara a 13-13,5 para que no salga cortado.
- **P12:** placas 40/15 (`contador_hielo`) más abajo (dy 1,4) y a la izquierda (u −0,008), separadas del reloj.
- **P11:** el decreto «Bloqueo» pasa a la IZQUIERDA (u −0,03, 3,0×2,6, cámara centrada a su lado) y SIN las líneas chicas: solo título + sello rojo «24 h» legible. La derecha (x≈1500) queda libre para el panel de 24 h del director.
- P12: placas a u −0,014 (la 1.ª prueba a −0,008 aún rozaba el reloj). P14: la cámara arranca cerca (dist 17) → el tooltip se lee desde el 1.er segundo.
- Revisión pre-render ✔ P14 ✔ P12 ✔ P11 (3 tandas de cuadros: `cuadros/hoja_fix*.jpg`) · chequeo 0 ERROR · repetidos 0 reciclajes · ✔ re-render `render/P14.mp4`, `P12.mp4`, `P11.mp4` + `_hoja_<T>.jpg` mirados (17-dic).
