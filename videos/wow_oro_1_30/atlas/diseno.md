# wow_oro_1_30 — tomas Atlas (Gavilán) — FASE 1, 24-dic-2026

Encargo: ~29 % del video (tope 30 %, §R64), ≥ 60 % de esos segundos en el primer 35 % y NADA en el último 30 %. La primera toma entra a
los 20-30 s, no abre el video. Sesión `local_5d93aee1-59ba-4300-b01f-6be7fa8271ae`; directora `local_c2af7454-bc7c-4f9a-b451-00974c4ad03b`.
**Estado: preparado; los 15 puestos ya están (§5); faltan guion y `timeline.json`.**

## 1. Mapas de la tecla M (`atlas/mapas/<zona>_4k.jpg`, 4096 px, español)
u,v del mapa de zona = coordenada del juego / 100. D = 66,7 (alto en unidades). Orientación original, giro ≤ ±35°.

| Zona | Id | Nivel | Mapa |
|---|---|---|---|
| Bosque de Elwynn | 12 | 1-10 | ✔ nítido |
| Páramos de Poniente | 40 | 9-18 | ✔ nítido |
| Loch Modan | 38 | 10-18 | ✔ nítido |
| Dun Morogh | 1 | 1-10 | ✔ nítido |
| Montañas Crestagrana | 44 | 15-25 | ✔ nítido |
| Bosque del Ocaso | 10 | 19-30 | ✔ nítido |
| Mulgore | 215 | 1-10 | ✔ nítido |
| Los Baldíos | 17 | 10-25 | ✔ nítido |
| Vallefresno | 331 | 19-30 | ✔ nítido |
| Desolace · Arathi · Tuercespina | 405 · 45 · 33 | 30-44 | ✔ nítidos (por si un método roza el 30) |
| Durotar | 14 | 5-10 | ver §1.1 |
| Claros de Tirisfal | 85 | 5-12 | ver §1.1 |
| Teldrassil | 141 | 5-11 | ver §1.1 |
| Costa Oscura | 148 | 11-19 | ver §1.1 |
| Bosque de Argénteos | 130 | 10-20 | ver §1.1 |
| Sierra Espolón | 406 | 15-25 | ver §1.1 |
| Laderas de Trabalomas | 267 | 20-31 | ver §1.1 |
| Los Humedales | 11 | 20-30 | ver §1.1 |
| Las Mil Agujas · Alterac | 400 · 36 | 24-39 | ver §1.1 |
| Isla Zephras (NUEVA de Forever) | 16593 | 3-12 | ver §1.1; el juego solo la publica en inglés y alemán |
| Riverglades (NUEVA) | 16591 | 36-44 | fuera de rango; no se preparó |

Continentes: `kalimdor_4k.jpg`, `reinos_este_4k.jpg`, `mundo_4k.jpg` + `mundo_costas.png` (costas para el mar).
Relieves ya hechos: `elwynn_relieve.png`, `mulgore_mesetas.npy/png`, `vallefresno_lago.npy/png` (en `atlas/mapas/`); `crestagrana_alt.png` y
`reinos_este_alt.png` (en `_kit_atlas3d/mapas/`). El resto se pinta por toma: copiar la forma de trabajo de `wow_premios_viaje/atlas/relieves*.py`.

### 1.1 Mapas nuevos
◐ En la fila de la GPU (`_reescala_mapas.sh`: reescala y luego escribe las letras). Rótulos escritos a mano en `_kit_atlas3d/mapas/rotulos/<zona>.json` y probados contra el original: todos ajustan (parecido .43-.96).

## 2. Modelos (en `/videos/_kit_atlas3d/wx/`, disco real `C:\FabricaPesados\wowexport`)
**Criaturas 1-30 nuevas (24-dic, con animaciones), `creatures/o1_*.glb`:** murloc, defias_saqueador, defias_contrabandista, vigia_cosecha, jabali_colmillo, gnoll_zarpa_rio, kobold_minero, lobo_joven, jabali, oso, cria_carmesi, cria_perdida, zhevra, leona, raptor_baldios, jabaespin, centauro, arpia, zancudo, crocolisco, acechalunas, gnoll_musgoso, sindicato, makrura, kobold_tunel, trogg, venture, necrofago, gorila, viento_wendigo, tortuga, kodo, escarlata, cangrejo, arana_bosque (35 de 35).
**Animaciones comprobadas:** todas traen Stand, Walk, Run, AttackUnarmed, CombatWound y Death. `KneelLoop` (saquear, recolectar) solo Defias, Escarlata, Sindicato, Venture, necrófago, lobo y oso; `Attack1H` solo los que llevan arma. No nadan: arpía, crías, kobolds, trogg, wendigo y vigía.
`displayID` y NPC de Classic en `exports/criaturas.json`. Falta mirar en la hoja que el aspecto sea el de Forever: se hace al elegirlas.
**Ya estaban:** gnolls de Crestagrana (`creature/gnoll/`), arañas `pv_arana_musgo/ponzona/tarantula`, `erm_necrofago`, `ren1-3`/`renf` (renegados),
lobos, satiros, ogros, `pv_soldado_roca_negra`, guardias (`nov_guardia`), `grunt_pelea.glb` (jugador de las peleas, ya usado en oro_60: aquí conviene otro).
**Peso:** los humanoides HD (Defias, Escarlata, Sindicato, Venture) pesan ~107 MB cada uno → máx. 4-5 por toma y `nucleo/atlas3d/adelgazar.py` antes de repetirlos.
**Oficios:** vetas de cobre, estaño, plata, hierro y oro; flor de paz, hojaplata, raíz de tierra, marregal, brezospina, hierba cardenal, acérita, sangrerregia,
vidarraíz, alga estranguladora; bancos de peces; forja, yunque, calderos (`world/skillactivated/…`). ✔ 386 modelos exportados el 24-dic, 0 fallos.
**Utilería por zona:** Elwynn, Poniente (aperos, espantapájaros, faroles de la Mina de la Muerte), Crestagrana, Ocaso (cementerio, telarañas), Tirisfal, Argénteos,
Humedales (huesos y huevos de dragón), Loch Modan (presa), Durotar, Baldíos, Mulgore, Costa Oscura, Sierra Espolón, Vallefresno, Mil Agujas (pista de carreras).
**No existe en la biblioteca:** utilería propia de Trabalomas y Teldrassil; Argénteos solo trae árboles y cercas (usar la de Alterac/Elwynn y la de Costa Oscura/Vallefresno).
**Edificios:** `world/wmo/`: Crestagrana entero, Ocaso, granjas de Poniente, posada de Villadorada, chozas de jabaespines y de orcos, minas (`dungeon/md_goldmine`, `md_spidermine`, `md_hordemine`), barcos, zepelín, Bahía del Botín, Entrañas.
**Suelos** (`tileset/`): Elwynn, Durotar, Costa Oscura, Ocaso, Tirisfal, Loch Modan, Argénteos, Crestagrana, Mil Agujas, Sierra Espolón y Humedales, además de los de premios. Poniente no tiene propio: usar los de Elwynn y Baldíos.

## 3. Sonidos (`atlas/sfx/`, originales de WoW; `_fuente.txt` trae FileDataID)
Copiados de oro_60 y premios (monedas, botín, desuello, minería, hierbas, papel, mapa, pasos, agua) + nuevos: aggro/ataque/muerte/herido (`_a`, `_b`) de murloc,
kobold, jabalí, jabaespín, gnoll, arpía, centauro, zancudo, oso, lobo, raptor, vigía de cosecha, cría de dragón y cangrejo; pico, hierbas, caña de pescar, herrería,
sastrería, cocina, peletería, subida de nivel y ventana de la casa de subastas. 225 archivos.

## 4. PROHIBIDO repetir la forma (§R58)
**oro_60 (el hermano mayor de este video, el más peligroso):** 15 banderas que se clavan del 15 al 1, cada una más alta · rosa de los vientos como leyenda de gemas ·
galope del lobo fantasma dorado · zarpas en la nieve · silueta de gigante que anuncia el siguiente · muro con faroles que se encienden · zona que sube en ORO / se
destiñe en GRIS / sube en VERDE / aro ROJO · carrera contra el fantasma · orco que llega corriendo, pelea y desuella · tooltip flotando sobre la pila de pieles · carteles de madera y pizarra.
**premios (33 ★, tabla en su `diseno.md`):** hilo de correo con sellos · caja de entomólogo · barco y bicho diminuto · meseta con arañas · seda a la bolsa · aros de agua ·
suelo que cambia bajo los pies · bóveda de banco · carrera de dos con estela · eslabones de cadena · disfraz tras los troncos · once huellas · sombra delatora ·
brújula que se abre · tela que es la ruta · mesa puesta en el bote · fogatas que dibujan una runa · hierba que brota y triplica · cartel que vuela · terrazas · moneda de
dos caras · morral de catorce bolsillos · pergamino mojado · antorcha y ojos en la cueva · barrica por la cascada · pergamino que envejece · bolas de cristal ·
brazo del mecha y nadador · zepelín que suelta equipaje · mesa entre orcos dormidos · poción que vuelve transparente.
Los modelos sí se reutilizan; la escena, la cámara y la idea, no.

## 5. Dirección de las 27 tomas sobre el guion v1 (24-dic; reemplaza la de la lista vieja)
Frases contadas desde 0 (`p13_2` = la tercera). Segundos: `reparto.py` (hoy estimados; con `timeline.json` se recalculan solos). Toda cifra en pantalla es la que dice la voz.
Hilo: **lo que nadie recoge pesa oro.** Orden nuevo: 15 Liquen, 13 cobre, 8 diablos, 7 crías, 6 planos, 5 mina. Los puestos 6 a 1 van sin Atlas (el puesto 1 es Rethban).

| Toma | Frases | ★ Qué dice la voz → qué pasa | Mapa y modelos | Cámara y luz |
|---|---|---|---|---|
| G1 | gancho_2-3 | «ninguno necesitó llegar al cuarenta» → balanza clavada en Azeroth: un novato en un plato; en «quince maneras» cae en el otro lo que todos dejan tirado (mena, carne, flor, conejo, sobre) hasta levantarlo sobre el continente | mundo M; tauren y minero nv 1 | contrapicada que sube con el plato; mañana |
| P15A | p15_1-2 | «ocho zancudos ya eres nivel dos. Así que no peleó» → ocho zancudos en fila le ofrecen pelea, él pasa entre las patas recogiendo flores; el camino a la Mesa de la Nube Roja se siembra detrás | Mulgore; `o1_tauren_nv1`, `o1_zancudo` | a la altura de la hierba; mañana limpia |
| P15B | p15_4-5 | «Tres. Y le dieron casi lo mismo que las otras doscientas noventa y nueve» → el prado se hunde bajo el montón de Hojaplata y, a su lado, se hunde igual bajo tres líquenes; «Raíz de tierra» → la arranca y entre las raicillas se abre el Liquen | Mulgore; hojaplata, raíz, liquen propio (mirar ícono) | macro; luz que atraviesa la hoja |
| P15C | p15_7-8 | «alrededor de uno [por hora]» → un día entero de sombras pasa sobre él; «Fundir tus menas» → las barras se funden y el cobre corre por el camino del mapa hasta llenar las letras del listón | Mulgore; crisol, barras de cobre | fija y baja, luego sigue el metal; noche naranja |
| P14A | p14_1-2 | «Jabalí tras jabalí, sin una sola pausa» → la manada entra por las puertas de Orgrimmar y llena la costa como un río de lomos hasta Cerrotajo; el mago va a contracorriente | Durotar; `o1_jabali_durotar*`, mago | teleobjetivo a ras; polvo a contraluz |
| P14B | p14_5-6 | «se pide a poco más de una plata… casi dos de oro por hora» → la cresta de las montañas de Durotar SE VUELVE la línea del precio y el carro de carne sube despacio su último tramo; arriba, «los cocineros… nunca se acaban»: una fila de cocineros novatos que da la vuelta a la loma y no termina | Durotar con relieve; carro, reses, cocineros | de costado, en grúa; atardecer |
| P14C | p14_7 (desde el s 3,1; antes, clip) | «el mago ganó medio nivel» → pelea de farmeo con carga del jabalí, relieve que sube y sin bucle | Durotar; mago, jabalí mayor | 3/4 a la altura del lomo; mediodía |
| P13A | p13_2-4 | «una colina pequeña… salen dos vetas… Embarcadero de Jerod… otras dos… Ida y vuelta» → las vetas rompen el pergamino desde abajo; el camino del minero se hunde más a cada vuelta hasta ser zanja | Elwynn; `o1_minero_humano`, vetas de cobre, bote | rasante de la colina al río; tarde |
| P13B | p13_6 | «los lobos muerden, y las piedras no» → un lobo le tira del pantalón al que caza; al lado, el minero pica, la piedra no hace nada, y los dos lobos se sientan a mirarlo | Elwynn este; lobo joven, minero | baja, entre las patas; sol entre árboles |
| P13C | p13_7 | «Blizzard duplicó las hierbas… los precios se fueron al suelo» → la carreta de hierbas recibe el doble de manojos hasta que se le abren las ruedas y se desploma; el enano pasa al lado con una sola piedra al hombro | Elwynn; carreta, sacos de hierbas, enano | a ras del eje; nublado → sol |
| P12A | p12_1-2 | «vende un conejo de las nieves» → los montones de nieve junto a Yarlyn se ponen de pie: eran conejos | Dun Morogh, Granja de Semperámbar [63.2,50.2] | baja y quieta, luego retrocede; nublado |
| P12B | p12_4 | «Donni… Jeremiah… Halpa» → tres agujeros en el mapa de Azeroth: del primero sale un gato, del segundo una cucaracha, del tercero un perrito de la pradera; cada uno arrastra el nombre de su ciudad | mundo M; gatos, cucaracha, perrito, 3 vendedores | a la altura del gato; cálida |
| P12C | p12_6 | «Bahía del Botín… quince por ciento… una excursión con tigres» → el novato avanza con la jaula por la selva de papel, el goblin se queda una moneda y entre las hojas se abren ojos de tigre | Tuercespina; tigre, goblin | por detrás, entre hojas; noche de selva |
| P11A | p11_1 | «justo al entrar desde Elwynn… casi nadie mira lo que sueltan» → en el trigo solo se ven surcos que avanzan como aletas; se abre la espiga y es el coyote; los viajeros pasan de largo sobre la carne | Poniente norte; trigo, coyotes | dentro del trigo; ocaso |
| P11B | p11_4-5 (deja 3,1 s al clip de desuello) | «ve primero por los Coyotes líderes» → pelea; el líder aúlla, el aullido dobla el trigo en ondas y en cada loma contesta otro | Poniente; `o1_coyote_lider` | 3/4 a ras; primera noche |
| P11D | p11_6 | «de una en una, o por montones de veinte» → un cocinero novato asoma por la ventana y recibe una pieza de carne en la mano; en «montones de veinte» le cae la pila y solo queda el gorro | Poniente, Colina del Centinela; casa, reses, `o1_granjero` | frontal a la ventana; luz de cocina |
| P11C | p11_8 | «en la Horda… más de dieciocho platas» → la hoja del mundo se inclina como mesa coja y la carne resbala por el mar hasta Kalimdor | mundo M; carne, cajas | mirando por la inclinación |
| P10A | p10_1-2 | «tres oasis» → caen tres gotas en Los Baldíos secos y cada una abre su agua; en «un pez que no debería existir» la cámara se sumerge y el pez pasa torcido junto al corcho | Baldíos [45,24] [47,39] [55,42]; pez propio | de cenital a bajo el agua |
| P10B | p10_6 | «en barco, desde Bahía del Botín hasta Trinquete» → el barco corta el mar del mapa y el papel se abre en olas a su paso; llega con cañas de pescar en la borda | mundo M; `transportship` | a ras del mar, por la aleta; mañana |
| P10C | p10_9 | «Mira hacia atrás… viven los raptores» → en el reflejo del agua, detrás del pescador, se asoma un raptor; el pescador recoge la caña muy despacio | Baldíos, oasis; `o1_tauren_pesca`, `o1_raptor_baldios` | reflejo en primer plano; atardecer |
| P9A | p9_1-2 | «Lo abres, y dentro hay un pedido» → se rompe el lacre y el sobre se despliega hasta ser el mapa donde estamos parados; el pedido queda como una silueta vacía y el objeto cae y encaja en ella | Baldíos; sobre y lacre propios | macro que retrocede; vela |
| P9B | p9_7-8 | «Dokimi, junto a El Cruce… Marcy Baker, en Tres Caminos» → las dos zonas son las dos páginas de un libro; tres cajas se llenan y cruzan el lomo, y vuelve un sobre | Baldíos y Crestagrana M; cajas, kodo | sobre el lomo del libro; interior |
| P8A | p8_1-2 | «remolinos que giran solos» → el remolino arranca trigo, cerca y rastrillo; al deshacerse suelta un saquito de Polvo mágico | Poniente; `o1_diablo_polvo`, aperos | gira contra el remolino; tormenta seca |
| P8B | p8_6-7 | «Un solo punto no basta… jugadores de nivel sesenta, con montura épica» → los remolinos borran la tinta por donde pasan y tres jinetes épicos chocan persiguiendo al mismo | Poniente, Colina del Centinela; corcel, lobo gris | cenital que cae a ras; viento |
| P7A | p7_1-2 | «las colinas del este, camino de Grim Batol» → las colinas del mapa respiran: son lomos de dragón dormido y las crías rojas salen de los pliegues | Los Humedales este; `o1_cria_*` | vuelo bajo; bruma y brasas |
| P7B | p7_4-5 | «lo que hace picante el Ají aliento de dragón… la cena de una banda entera» → una glándula cae en el caldero, hierve hasta que la llama ilumina a cuarenta sombras sentadas alrededor | caldero sobre el mapa; banda de siluetas | círculo bajo; fuego |
| P7C | p7_8 | «El Puerto de Menethil está en la misma zona. La Horda… andando desde Arathi» → el de la Alianza llega de un brinco; el orco cruza medio mapa a pie y deja la suela en el camino | Humedales y Arathi; orco nv 1 | lateral larga; tarde → noche |

**27 tomas, ~406 s = 26 % (tope 468); 66 % dentro del primer 35 %; última al 56 % del video.** Subir a 29 % exigiría juntar tomas a más de 20 s sin clip o entrar al puesto 6: no compensa.
- **Prueba: P13A** (mide papel que se rompe + mini que camina). Mapa ya listo. Después G1 y el puesto 15.
- **3D grande** (≤ 7 % ≈ 30 s): macro de P15B, final de P10A y P7B. Lo demás, papel M con minis.
- **Esperan mapa en la fila de GPU:** Durotar (P14A-C) y Los Humedales (P7A-C). P7C usa además Arathi (listo).
- **Si falta tiempo caen, en orden:** P7C, P10B, P13B, P11C: quedan ~366 s = 23 %, sobre el piso de 20 %.
- **Capas propias** (`capas_oro.js`): `papel_roto`, `surco` (camino que se hunde), balanza, metal que corre, cresta-precio, montones de nieve, trigo con aletas, hoja que se inclina, gotas-oasis, sobre-mapa, libro, tinta borrada.
- **Sitio para la capa 2D (pedido de Tlacuache):** el letrero de cada puesto (tabla colgante, abajo a la izquierda) dura ~5,6 s desde el inicio de la escena y va encima: ninguna acción clave ahí en ese rato. P7A y P8A: tercio DERECHO libre (Glándula, Polvo mágico). P12B: aire junto a cada agujero para Donni Anthania, Jeremiah Payson y Halpa. P9A: sin 2D encima, el sobre es de la toma.
- **Zonas que tapa la capa 2D mientras suena la frase (px sobre 1920x1080; Tlacuache, 24-dic; si estorba, él mueve la suya):**
  - Columna DERECHA (centro 1500,440; 620x460): P15B en p15_4 · P15C «244 barras» · P14B en p14_5 · P12A en p12_2 · P11C en p11_8 · P7A y P8A. P7B «Ají» va a la IZQUIERDA (480,440).
  - Columna IZQUIERDA (470,440): P13B en p13_6 · P10B hasta «Los de la Alianza».
  - Renglón abajo a la izquierda (x 100-900, y 850): P15B en p15_5 · P14A «42 trozos» · P10A «un pez que» · P9B en p9_7 (y 740 y 860) · P11B «desuello».
  - Sello arriba a la derecha (1380,330; ~2,5 s): P15A «no subir al nivel dos» · P14A «168 por hora» · P12C «quince por ciento».
  - P12B: anclas `donni`, `payson` y `halpa` en su `.anclas.json`; ahí pega los nombres.
- **Nombre oficial: «Ají aliento de dragón»** (P7B), nunca «Chili».
- **Ocupadas por animación 2D de precios, sin Atlas:** p14_3, p14_4 (monedas que se derrumban), p13_8 (Cardopresto), p11_2, p11_3 (vendedor contra subasta).
- **Tarjetas y rótulos 2D los pone Tlacuache** con las anclas: caras de Donni, Payson, Halpa, Yarlyn, Dokimi y Marcy.

## 6. Reparto y ritmo previstos
- Video de 25-30 min → meta 29 % ≈ 435-520 s. Tramos: ≥ 60 % antes del minuto ~9-10; última toma antes del 70 % del video. Tomas de 10-20 s → 28-34 tomas; ≤ 20 s seguidos sin clip real.
- **Ritmo medido en premios (33 tomas, 415,6 s): 18,7 s de render por segundo en promedio; la mitad, entre 6 y 10; tres se fueron a 41-137** (`P4B` 137, `P3C` 52, `P3B` 41: muchas criaturas o agua + niebla).
  Con ese promedio, 460 s ≈ 2,4 h de render puro, sin contar cuadros de revisión, correcciones ni la fila de la GPU. Lo caro es dirigir y revisar, no renderizar.
- Entrega: MASTER el lun 28-dic. Si el guion llega tarde, primero las tomas del primer 35 %. La cifra realista se da con la toma de prueba.

## 7. Herramientas (`atlas/`, ya apuntan a este video)
`cuadros.py <T> <carpeta> s s s` (hoja; dentro de `turno.py`; tanda en `previews/tanda.txt`) · `candados.sh <T…>` (chequeo + repetidos) · `anims.py` (¿la animación existe en el modelo?) ·
`hoja_de.py` · `mira.py` (encuadre sin GPU) · `render_toma.py <T…>` (render + `render/ritmo.json`). Falta escribir `tomas.py`; ayudas copiables de `wow_premios_viaje/atlas/`: `con_alfa.py`, `reparto.py`, `_sfx_tomas.py`, capas `capas_*.js`.
Exports: `exports/ids.py` → `saca.py todo` → `extra.py` → `sfx.py`, con `nucleo/atlas3d/wowexport/puente.py abrir|cerrar`.
Pesado, siempre: `python nucleo/atlas3d/turno.py --yo wow_oro_1_30 "…"` en segundo plano. **No tiene `--estado` ni `--help`** (los encola como comando).

## 8. Trampas ya pagadas
- `giro` se ignora con `camina` (usar `gira_quieto()` de premios) · `sobre` o `y`, nunca ambos · `farol.int` y `niebla.dia` solo aceptan número · `falda` = color de la bruma si se ve horizonte.
- Animación que el modelo no tiene → se queda parado sin avisar (`anims.py`). GLSL: no usar los nombres `pN`, `pH`, `pFb`, `pFrente`.
- `arboles` con `modelos` ignora `dy`; modelos planos llevan `ancho=`; `bridgestranglethorn.glb` siempre con `alfa()`; los modelos miran a +X.
- Papel M ≈ 60 %, minis actuando ≈ 20 %, 3D grande ≤ 7 % (2-14 s). Un suceso cada 2-5 s. Vuelta al mapa sin corte.

## 9. Bitácora
- 24-dic: fase 1. Carpetas, mapas, rótulos, criaturas, utilería, suelos, sonidos y herramientas. Ninguna toma dirigida ni renderizada.
- 24-dic: 35 criaturas y 386 modelos de utilería exportados. En la fila de la GPU: `_reescala_mapas.sh` (11 mapas + letras) y `hoja_modelos.py criaturas` → `previews/modelos/criaturas_p*.jpg`. Falta mirar ambas y copiar los mapas a `atlas/mapas/`.
- 24-dic: llegaron los 15 puestos. Dirección de 27 tomas en §5. Exportando personajes y objetos de los puestos 15-6 (`exports/saca2.py`, `_saca2.log`).
- 24-dic: guion v1 (manda sobre la lista). Dirección rehecha: 26 tomas en §5 y `reparto.py`. En cola `exports/saca3.py` (vendedores, barco, monturas, perrito, cucaracha).
- 24-dic: escrita la toma de prueba **P13A** (`tomas.py`, `capas_oro.js`: `papel_roto`, `surco_tierra`, `en_mano`); candados en 0 ERROR; cuadros `c1` en la fila de GPU (`_cuadros_P13A.log`). NADA visto todavía: falta mirar la hoja, revisor aparte (§R78) y render medido.
- `pal(toma, frase, trozo)` da el segundo en que la voz dice algo: por letras hoy; al llegar `timeline.json` se recalcula solo. `anims.py`, `candados.sh`, `cuadros.py` y `render_toma.py` ya leen estas tomas.
- Exportados: 66 objetos, 31 personajes y la tanda de vendedores. `o1_minero_humano` es un ENANO (Gelman Stonehand): nunca llamarlo humano. La ficha 344 no era la chef Breanna (salió otro PNJ): borrada.
- Siguiente: hoja P13A → revisor → render → decir % realista → G1 y puesto 15. Con Durotar en `zonas4k/`, puesto 14.
- 24-dic: cambios de Tlacuache (P14B → p14_5-6, P13C → p13_7, P11A solo p11_1). P14C cede 3,1 s y P11B 3,1 s a clips para no pasar de 20 s seguidos; nueva P11D en p11_6.
- 24-dic (tarde): escritas **G1, P15A, P15B y P15C** (`tomas.py`) con nueve capas nuevas en `capas_oro.js` (balanza, liquen, monton, raicillas, lingotes, al_caldero, metal_ruta, letras_metal, moneda). Candados: 0 ERROR en las cinco. `prueba_capas.mjs` corre las capas SIN GPU (errores, NaN, medidas): pasarla antes de pedir cuadros.
- **NADA visto en cuadro todavía.** Cuadros `c1` de las cinco en el mismo turno (`previews/tanda.txt`). Orden al salir: hoja → corregir → revisor Opus aparte → render de P13A y medir ritmo.
- Cambió respecto a la tabla: G1 = balanza sobre la Vorágine, la montura del nivel 40 se baja del plato y caen 15 cosas entre «quince» y «el nivel» · P15B = el liquen sale en la TERCERA mata que arranca (las dos primeras salen peladas) · P15C = llegan un orco y un trol nivel 1 en «recién creado».
- `listones.py`: VENTORMENTA, CIMA DEL TRUENO y FORJAZ reescritos con la fuente del juego en `mapas/` (el reescalado los traía manchados; original en `mapas/_sin_liston/`). `rotulos_mapa.py` no toca los listones: revisar también el de Orgrimmar cuando llegue Durotar.
- `chequeo.py` del kit: opción voluntaria `mide_dy` en la toma (mide a su altura lo que tiene `dy` con claves). Sin ella, todo igual para las otras sesiones.
- Cruce con la 2D por mirar en los cuadros: P15B p15_4 y P15C «244 barras» llevan la acción al centro-izquierda; P15A deja el cielo derecho al sello.
- 24-dic: **Durotar y Los Humedales listos** en `mapas/` (rótulos revisados a ojo; listón de ORGRIMMAR reescrito con `listones.py`). Ya no falta ningún mapa de las 27 tomas.
- Ideas cerradas para el puesto 14 (Durotar, uv del mapa): **P14A** la manada ES la ruta: puertas (.456,.115) → (.475,.14) → (.565,.135) → costa (.588,.18) (.594,.30) (.597,.36) → Cerrotajo (.545,.435); en «cuarenta y dos» quedan 42 trozos sembrados por donde pasa el mago y en «ciento sesenta y ocho» brotan otros tres carriles iguales (42 × 4 = 168). **P14B** la fila de cocineros da la vuelta a la loma y, al abrir la cámara, resulta ser un círculo cerrado: el que recibe su carne se forma otra vez (clones de 3 modelos, no pesan más). Reemplaza la cresta-precio: se acercaba al corte lateral de montaña, prohibido.
- 24-dic (mediodía): la 1.ª tanda de cuadros y la hoja de criaturas FALLARON sin producir nada (una «→» en la consola cp1252 · dos GLB sin material). Arreglado y encoladas de nuevo (`_cuadros_c1.log`). **`sanos.py`** revisa por dentro cada GLB (material, textura, corte) SIN GPU; `cuadros.py` lo corre solo antes de abrir el navegador.
- wow.export saca SIN piel los .m2 sueltos de `creature/` e `item/` (usar el PNJ con su display) y a las monturas les pone la silla en todo el cuerpo: `exports/piel.py` pega el BLP correcto. Listos en `creatures/`: **o1_caballo_cafe, o1_lobo_montar, o1_cana_pescar**, o1_coyote y o1_acechalunas (reexportados). No usar: `creature/warhorse/warhorse.glb`, `ridingdirewolf.glb`, `o1_caballo.glb`, `cockroach.glb`, `misc_1h_flower_*`.
- 24-dic: **`timeline.json` provisional ya manda** (1647,5 s): 27 tomas = 400 s = 24,3 %, 68 % en el primer 35 %. Sin P7C, P10B, P13B y P11C quedan 23 tomas = 360 s = 21,8 % (piso 330 s). `pal()` lee las palabras medidas de `voz/palabras.json` (antes, por letras).
- P15A entra 2,0 s tarde («Se puso una regla») y P13A 0,95 s tarde: el clip anterior sigue debajo de esas palabras. Así ninguna pasa de 20 s seguidos.
- **No renderizar hasta la timeline definitiva: P12A (p12_1), P12B (p12_4), P9B (p9_7), P7A (p7_1).** Con la definitiva, correr otra vez `reparto.py` y `candados.sh` de TODAS antes de renderizar.

### 24-dic (tarde) · las 24 tomas dirigidas (370,8 s), todas con 0 ERROR en candados; esperan GPU para los cuadros sueltos
- **Archivos:** `tomas.py` (G1, 15 y P13A) + un archivo por puesto (`t14.py` … `t7.py`, cada uno con su lista `TOMAS`); se suman en la tupla `OTROS` de `tomas.py`. Quedan para el final, solo si sobra tiempo: **P11C, P10B y P7C** (sin ellas hay ≈ 371 s = 22,5 %).
- **Ayudas:** `mata()` (hierbas con recorte), `alfa()` (telas y árboles), `a_la_vista(capa, cam)`, `local(cx, cy)` → X(x, z) en unidades, `cam_de(X)` → C(t, x, z, dist, incl, giro), `salto()` y `vuelo_de()` (arcos), `jinete()` (montura + quien la monta sentado a la altura del lomo), `mide_huesos.py` (altura de un hueso en una animación).
- **Comprobar sin GPU:** `boceto.py T` (cajas sobre el mapa), `tapa.py T` (quién tapa a quién), `candados.sh T`, `prueba_capas.mjs T` (NaN y medidas). Juntas pasan de 2 min: en segundo plano.
- **Capas propias:** `capas_oro.js` y `capas_oro2.js`: trigal (surcos, `arranca`), poza (gota colgada, `espejo`), venas, tolvanera (con `objetos` que se lleva), sobre, envoltura, lomo.
- **Trampas:** lo que está fuera de cuadro A PROPÓSITO lleva `decorado: True`; `giro` no cuenta si hay `camina`; el borde del mapa sale negro con cámara baja (`incl` ≥ 31); `o1_tigre.glb` no tiene material → `o1_tigre_joven`; las crías rojas del juego flotan (la caja empieza a .95 del suelo).

## Revisión pre-render (24-dic, noche)
- **1.ª tanda del revisor aparte (Opus):** ✔ con menores P14B y P12A · ✘ G1, P15A, P15B, P14A, P12B. Todo corregido en código; se vuelve a mirar en `previews/tomas/<T>/c2_hoja.jpg`.
- **Miradas por mí y buenas:** P13A, P13B, P13C, P14C, P15C, P11A, P11B, P11D, P10C, P8A, P8B (falta el revisor).
- **Cambios de hoy:** roca 02 de Mulgore fuera (trae pinturas tauren y parecía una lona) · roca 02 de Durotar fuera (losa acostada = «tubo») · P14A: la manada corre 0,75 u tierra adentro, abre pasillo antes de que entre el mago y la carne nace DETRÁS de él · P12A: montones de nieve sin pliegues, conejos blancos, Yarlyn camina detrás del cajón · P8A: sacos menos azules · P7A/P7B: capas propias `glandula` (bolsa que late) y `chorro` (bocanadas de fuego en vez del cono del kit) en `capas_oro2.js` · P9A: la solapa se acuesta del todo.
- **Zonas 2D nuevas (Tlacuache, 24-dic noche; mandan sobre §5):** G1 logo (1536,432) y «15 FARMEOS» (1690,170) · P15A sello (1400,130) · P15B (1590,240), P15C (1600,215), P14B (1600,245) tarjeta arriba-derecha · P14B p14_6 «SUBE COCINA» x 1380-1880, y 850 · P13B tarjeta de lobos abajo-centro (1010,905) · P11B renglón y 1000 · P8A polvo (1600,620) · P7B ají abajo-izquierda (360,800). Las demás, como en §5. Ver sus letreros sobre los cuadros: desde la carpeta del video, `PYTHONPATH=../../nucleo python _sobre_tomas.py x P13B P14C` → `previews/sobre_tomas_x_01.jpg`.

- **2.ª tanda del revisor aparte:** ✔ con menores P13C · ✘ P13A, P13B, P14C, P15C, P11A, P11B, P11D, P8A, P8B. Todo corregido en código la misma noche; las hojas nuevas son P13A c4 · P13B, P13C y P14C c3 · P15C c4 · P11A, P11B, P11D, P8A y P8B c2. **Ninguna de estas tiene ✔ hasta que el revisor vuelva a mirarlas.**
- **Lo que se cambió en la 2.ª tanda:** el papel roto ya no saca un canto amarillo (el pétalo arranca plano y toma la luz del mapa) · vetas hundidas en su hoyo, nunca paradas en la punta · la tolvanera sube en dos bandas en espiral con lado de luz y lado de sombra · los que pelean miran a su blanco antes de lanzar · golpes separados para que nadie atraviese a nadie · la montura épica es épica de verdad (`o1_lobo_epico`, `o1_caballo_epico`).
- **Modelos de wow.export:** los personajes salen con TODOS los geosets encimados → `limpia.py`; ojos y crines salen opacos → `crines.py --aplica`. `o1_palomino_epico` sale gris: no usarlo. `mide_malla.py <modelo> <anim> <t>` da la caja de cada pieza ya animada (para sentar jinetes).
- **Fila de la GPU (aviso de Tlacuache, 24-dic):** la novela del ermitaño (`novela_ermitano`, `ajolote_*`, ~75 min calculados) pasa antes; no cancelar ni volver a formar nada. **Atlas renderizado a más tardar el dom 27-dic a mediodía.** Al medir P13A: decirle a Tlacuache los minutos de máquina por segundo de toma y cuántas tomas caben (piso 330 s visibles).
- **Candados tras la 2.ª tanda:** las diez tomas corregidas, 0 ERROR (P13B: el hoyo se abre en `hora + .4` y la cámara llega antes; P8B: el segundo jinete sale más cerca). Cuadros en fila (`previews/repaso.txt`, 23 tomas).
- **24-dic noche, 3.ª ronda (hojas miradas por mí, las 24):** corregidas y en espera de cuadros nuevos (`previews/tanda.txt`, turno `_cuadros_c4.log`): P13A y P13B (el papel roto se dobla hacia afuera; lobos más separados y el 2.º entra después) · P14C (haz de nivel dorado, cámara abierta) · P15A (mena medio enterrada) · P15C (fuera el pino que tapaba) · P11B y P11D (menos luz de fogata, el cocinero ya no salta sobre la carne) · P8A y P8B (polvo de la tolvanera: un `//` a mitad de línea lo anulaba) · P12A (montones de nieve sin pico) · P7A (la cría 3 escupía el fuego por la cola: ahora mira a donde escupe) · P7B (fuera el destello rosa del caldero). Las 24 en 0 ERROR.
- Al revisor aparte (3.ª tanda): G1, P15B, P14A, P14B, P12B, P11A, P13C, P12C, P10A, P10C, P9A, P9B. **Sin su ✔ no se renderiza ninguna.**
- **3.ª tanda del revisor aparte (Opus): revisión pre-render ✔ G1, P14A, P14B, P13C, P12B, P10C** (con menores) → a la cola (`render/aprobadas.txt`, `cola_render.py`). ✔ con menores P15B, P11A y P9B: antes de renderizar se les arregla lo que «lo nota» y se miran otra vez. ✘ P12C (ojos y jaula), P10A (placa negra de los limos), P9A (la espada no cae en su hueco).
- **4.ª ronda (lo que pidió el revisor), en código y con candados en 0, falta verla:** P9A espada ACOSTADA (`o1_espada_plana.glb`) y hueco recortado con la silueta del propio modelo (`hojas_t9.py`) · P12C jaula de barrotes `cage01`, mostrador de cajas con tapa, ojos nuevos (amarillos, pupila vertical, hueco oscuro) · P10A limos con recorte (`alfa(... solo="slimeskin")`) · P9B el «!» sube al aparecer Marcy, telas acostadas y libranzas encima · P15B liquen a la izquierda y tauren más a la derecha · P11A carne y coyotes en el camino, cercas más afuera.
- `mira_glb.py salida.jpg modelo.glb …` = ver un modelo por tres lados SIN GPU.

### 5.ª ronda (24-dic, noche)
- Las 18 hojas nuevas, miradas. Pasan a revisor aparte: P15A P15B P15C P13A P13B P12A P12C P11A P10A P9A P9B P8A P8B P7A P7B.
- Retocadas antes de ir al revisor: P11B y P11D (el halo de la fogata ya no se corta contra el suelo: `haloEncima`, luz más baja) y P14C (la cámara cierra menos: el jabalí queda en cuadro). 0 ERROR; hojas P14C c5, P11B c4, P11D c4 en la fila.
- Cola de render: `render/aprobadas.txt` (G1 P14A P14B P13C P12B P10C); ritmo en `render/ritmo.json`.
- Revisor, 4.ª tanda: revisión pre-render ✔ (con menores) P15A P15B P15C P13B P12A P12C P11A P10A P9A P9B P8A P8B; ✘ P13A (burbuja amarilla) P7A (crías negras, fuego lejos de la boca) P7B (caldero hueco, llamarada lejos de la boca).
- **Las crías de Los Humedales son ROJAS todas** (CreatureDisplayInfo 505, 956, 8712 y 9583 → `dragonwhelpskinred`); `o1_cria_perdida.glb` salió con la piel negra por error del export: NO usarla. Corregido en P7A y en la rueda de G1 (JSON recongelado; mismo modelo, solo la piel).
- `caldero.py` → `modelos/o1_caldero_rojo.glb` y `o1_caldero_guiso.glb`: el caldero del juego con paredes por dentro (el motor fuerza FrontSide) y caldo. P7B y P11D.
- `chorro` acepta `boca="bone_Jaw"`: el fuego nace en la boca y la sigue (P7A, P7B). `papel_roto` acepta `tinte` (P13A). P12A: brincos en orden; P12C: gato más grande; P8A: nube a la mitad.
- Hojas nuevas en la fila: P13A c6 · P7A c4 · P7B c4 · P12A c4 · P12C c3 · P8A c4 · P14C c5 · P11B c4 · P11D c4.
- G1 fuera de la cola hasta ver la cría roja en cuadro (hoja G1 c4 en la fila); el ritmo se mide con P15A, que no se tocó tras su ✔. Regla: lo retocado después del ✔ vuelve a mirarse.

## Render: ritmo y revisión en movimiento (25-dic 09:00)
- **Ritmo real: 10,7 s de máquina por segundo de toma** (7 tomas: P15A, P15B, P15C, P14A, P14B, P13B, P13C; de 6,9 a 18,3). El dato de P12B en `ritmo.json` (33 316 s) NO vale: la PC estuvo suspendida de 23:42 a 08:56.
- Miradas en hoja de movimiento (`previews/mov_<T>.jpg`, `mov.sh`) y sin negros ni congelados: P15A, P15B, P15C, P14A, P14B, P13B, P13C, P12B.
- Las 10 que faltan de ✔ tras su último retoque: G1, P14C, P13A, P12A, P12C, P11B, P11D, P8A, P7A, P7B → `render/aprobadas_2.txt` (`LISTA=aprobadas_2 python cola_render.py`), turno aparte.
- **Cola 1 cerrada (25-dic 09:08): 14 tomas, 218,9 s** en `render/` con anclas: P15A P15B P15C P14A P14B P13B P13C P12B P11A P10A P10C P9A P9B P8B. Las 14 miradas en hoja de movimiento, sin negros ni congelados. Ritmo medio de las 13 válidas: 9,2 s/s.

## 6.ª ronda (25-dic 10:05): las 10 que faltan
- **Moneda flotante** (P12A y P12C): la última moneda de `torre` nunca terminaba de caer (quedaba a 1,3 u en el aire). Corregido en `capas_oro.js` `capaTorre` (k = hoy − i). Solo la usan esas dos tomas.
- **G1:** la cría roja caía detrás de la mena y no se veía; cambió de sitio con la carne 2 (izquierda del plato) y mira de 3/4. Hojas nuevas: P12A c5, P12C c4, G1 c5.
- Al revisor (10:06): P14C c5, P11B c4, P11D c4, P13A c6, P7A c4, P7B c4, P8A c4.
- `prueba_capas.mjs` da 2 fallas de `bone_Jaw` en P7A/P7B: es la prueba (no carga esqueletos); en los cuadros reales el fuego sale.
- **Revisor (10:09):** ✔ P7B y P11D (→ `aprobadas_2.txt`); ✔ con menores P8A, P14C, P11B; ✘ P13A y P7A por cosas que se esfumaban en un cuadro. Retoques: P13A la herida del papel se cierra del todo antes de apagarse · P7A la colina se traga a la cría muerta con polvo · P8A nada se apaga de golpe y el mago jala el saco a su bolsa · P14C palmera fuera de la C de CERROTAJO y carne lejos de la cara · P11B tiempos del mago en orden y los líderes de las rocas se agachan. Hojas nuevas: P13A c7, P7A c5, P8A c5, P14C c6, P11B c5 (y P11D c5 de respaldo). Vuelven al revisor.
- **Reparto de turnos (Tlacuache, 25-dic):** renders en turnos de 3-4 tomas, por orden de llegada detrás de Radio Yermo; meta: las 10 hoy y esta noche. Formados: cuadros P12A+P12C+G1+P13A+P7A (`_cuadros6.log`) · cuadros P8A+P14C+P11B (`_cuadros7.log`) · render P7B+P11D (`LISTA=aprobadas_2`, `_render_cola2.log`; a esa lista caben como mucho 2 más). Las siguientes, en `aprobadas_3`, etc.
- **7.ª ronda (25-dic):** miradas P12A c5, P12C c4 (la moneda ya no flota), P13A c7, P7A c5 → al revisor. G1 c5: la cría quedó chica y detrás de la cadena → al frente del plato, más grande y de 3/4; la tela pasa atrás. Hoja nueva: G1 c6.
- **Revisor (3.ª vuelta, 25-dic):** ✔ con menores P13A, P7A, P12C. ✘ P12A: conejo5, conejo6 y tres montones se apagaban de golpe en 9,22 → se quitó ese `t1`, se quedan (hoja nueva P12A c6). **Render turno 2** (`aprobadas_2`): P7B P11D P13A P7A. **Turno 3** (`aprobadas_3`): P12C + hasta tres más con ✔ (P8A, P14C, P11B). Quedarían G1 y P12A.
- **Apariciones de golpe (25-dic, hallazgo del revisor, 4.ª vuelta):** personajes que nacían o se esfumaban a cuadro en su `t0`/`t1`; comprobado en los mp4 de P15A, P15C, P13B, P11A, P14A, P10C, P9A, P9B y P8B (además de P8A, P11B, P12C y P7B sin render). Arreglo: `entradas.py` (corre dentro de `tomas.py`): alarga el camino hasta salir del cuadro o funde 0,3 s (`op` + `manchaOp`, opción nueva del motor). A mano: kodo P9B sube del papel, minero P13B llega caminando, saco P8A se encoge al llegar. **Parches:** `parches.py haz T…` rehace solo los segundos cambiados (57 s de 14 tomas) y deja `render/parche/T_nuevo.mp4`; `pon T…` los instala tras mirarlos (la vieja queda en `render/viejas/`). Duraciones iguales.
- P14C ✔ con menores → `aprobadas_3`. P12C pierde el ✔ (el tigre aparecía de golpe) y salió de la lista. P7B: su JSON de render ya lleva las entradas corregidas; mirarla en movimiento al salir.
- **Tlacuache (25-dic, tarde):** paso en la máquina hasta el mar 29 9:00; turnos ≤ 30 min; C: con 26 GB (si baja de 15, parar y avisar). El MASTER espera a las 24 instaladas y con ✔; al instalar cada parche, decirle los segundos que cambiaron. P8A: tarjeta del Polvo mágico en (290, 845) entre 11 y 16 s: nada ahí.
- **Render turno 2 (25-dic 12:43):** P13A, P11D, P7A y P7B con mp4, sin negros ni congelados; la banda de P7B ya entra caminando desde fuera. P7A: las tres crías aparecían de un cuadro a otro en la cresta (5,91 · 6,99 · 8,17) → ahora nacen bajo el lomo; parche en `_parches3.log`.
- **G1 c6 mirada:** la cría roja ya se ve entera, roja y al frente-izquierda del plato (14,2); el caballo sale corriendo del cuadro en vez de esfumarse. Falta ✔ del revisor (va en tanda con P12A c6, P8A c6, P11B c6 y P12C c5).
- **P14C renderizada (25-dic):** mirada en movimiento, sin negros, congelados ni apariciones. Van 19 de 24 con mp4; faltan G1, P12A, P12C, P11B, P8A y los parches.
- **P12A c6 mirada:** conejos y montones se quedan, monedas apoyadas, conejo sobre la torre. Enviadas al revisor (5.ª vuelta): G1 c6, P12A c6 y P7B (mp4, por la entrada de la banda cambiada tras su ✔).
- **5.ª vuelta del revisor (25-dic):** P7B ✔ (mp4) · P12A ✔ → `aprobadas_4` · G1 ✘: las quince cosas se apagaban a cuadro en 16,13 → ahora `t1` = 17,13 (plato ya fuera); además la tela verde va acostada en el centro y el segundo pergamino se aparta del conejo. Cuadros c7 en la fila.
- P12A: el montón 6 pasa de (-3,0;-1,0) a (-2,6;-1,6) porque el conejo quedaba 49 % de su vida fuera de cuadro (candado). Sale de `aprobadas_4` hasta que el revisor vea los cuadros c7.
- **c6/c5 miradas (25-dic):** P11B bien (los lobos de las rocas se meten al trigo, el jefe y los dos chicos llegan corriendo) y P12C bien (el tigre entra por la izquierda desde 11,45). P8A: en 10,32 las cercas y el espantapájaros brincaban de sitio al morir el remolino → `tolvanera` tiene ahora `suelta`/`en`/`tumba` por pieza: caen desde donde iban girando. Cuadros c7.
- **6.ª vuelta del revisor (25-dic):** P11B ✔ → `aprobadas_4` (en el mp4: mirar la sombra de chico1 en 4,89 y el hundido de 5,76-5,84) · P12C ✔ con menores; corregida la moneda fantasma (la torre baja de una en una, de golpe, cuando sale cada moneda), las tres del goblin lejos de la jaula y gato más chico → cuadros c6 con 9,4-10,0, que nadie había visto.
- **Parches 1 (25-dic 14:00):** P15A, P15C, P13B, P9B y P8B hechos (`render/parche/T_nuevo.mp4`), mismos cuadros que los viejos y costuras sin salto (`tiras.py`). En revisión (7.ª vuelta); con ✔ → `parches.py pon`.
- **ACUERDO con Tlacuache (25-dic, 14 h): toma con ✔ = CONGELADA.** No se retoca más; solo se reabre si el error se nota a velocidad normal (aparece/se esfuma de golpe, personaje cortado, dato equivocado). Lo menor se anota aquí para el siguiente video. Lo ya cambiado en G1, P12A, P8A y P12C se queda; sus cuadros van en UN turno (`previews/tomas/G1/c7_tanda.txt`) y juntas al revisor. Meta: 24 instaladas y con ✔ el sáb 26 por la noche; si no llega, avisar en cuanto se sepa.
- **Menores para el siguiente video:** P7B (glándula que aparece al pie del caldero 2,73; dos taurens encimados 2,07-3,40; humo naranja plano) · P11B (los de las rocas mejor que se vayan caminando) · P12A (monedas que cruzan al conejo de la torre 14,5; Yarlyn pegada al cajón 9,1) · G1 (la ruta cruza «REINOS DEL ESTE»).
- **7.ª vuelta del revisor (25-dic 14 h):** P9B ✔ y P15A ✔ → **INSTALADAS** (P9B 4,27-5,20 · P15A 0-5,13; viejas en `render/viejas/`). P13B, P15C y P8B ✘: el fundido de SALIDA no se veía (three.js ignora la opacidad de un material que ya se dibujó opaco) → `atlas.js` recompila al empezar a fundirse, solo con `manchaOp`. P13B: el minero y los dos lobos sentados giran con `vuelta()` (t13) en vez de voltearse en un cuadro.
- `parches.py rehaz T:a-b,c-d` = tramos a mano encima del parche que ya había. Turno `_parches4.log`: P13B 4,9-fin · P15C 15,9-16,47 · P8B 9,8-10,33 · P14A 5,4-6,1 + 10,4-10,9 + 12,2-fin · P11A 4,6-5,1 (estas dos salieron con el fundido viejo). P10C, P9A, P10A, P12B y P14B ya corren con el nuevo.
- **Menores para el siguiente video (sin tocar):** P15A zancudo que cruza el hongo 2,47 · P15C novata encimada al tauren 3,8 · P13B lobos que se funden en pasto abierto 7,7 · P8B cambio de rumbo del mago 3,0.
- **Parches 2 (25-dic):** P14B 5,00-6,07 · P12B 8,23-8,77 · P10A 4,40-4,93 · P10C 3,27-5,67 · P9A 2,13-2,70 + 3,80-4,33 + 11,83-12,87 hechos; costuras iguales al viejo y el fundido de salida ya se ve progresivo (P10A, P9A, P12B mirados cuadro a cuadro). En revisión (8.ª vuelta). P14A y P11A esperan su salida rehecha (`_parches4.log`).
- **P7A parche (25-dic):** las tres crías ya nacen atravesando el lomo (0,2 s), costuras iguales. En revisión (9.ª vuelta).
- **Giros de golpe:** en `camina` el rumbo cambia en UN cuadro en cada esquina, en casi todas las tomas (lista: el barrido ≥ 55° visibles). No se reabre nada salvo lo que el revisor vea a velocidad normal. Arreglo escrito en `atlas.js` (SIN probar en imagen todavía): `rumboSuave=.3` por capa (opcional, sin él todo igual). **Para el siguiente video: ponerlo de fábrica en todo lo que camine.**
- **Cuadros (25-dic 14:16):** G1 c7, P12A c7, P12C c6 y P8A c7 mirados, en revisión (10.ª vuelta). P8A: el Polvo mágico aparecía entero en 10,42 → crece de .06 a 1 en .24 s; mago con `rumboSuave=.3` (primera prueba en imagen) → cuadros c8 en fila (`_cuadros15.log`). P11B renderizándose.
- **8.ª-10.ª vuelta (25-dic ~14:45):** P12B ✔ y P10A ✔ → **INSTALADAS** (P12B 8,23-8,77 · P10A 4,40-4,93). P7A parche ✔ (se le suma giro suave). G1 ✔ y P12C ✔ → turno `_render_cola5.log` (`aprobadas_5`). P11B renderizada (sin negros ni congelados): el revisor mira 4,87 y 5,77-5,83.
- ✘ corregidos: P10C raptores entran por DELANTE de los árboles · P9A `sobre` admite `op` (los chicos se funden 3,9-4,2) · P12A `conejo2` sin el pasito atrás + `rumboSuave` (también Yarlyn) · giros suaves: P15B tauren, P8B jinetes, P13A enano, P14B jabalí, P7A crías.
- Turno `_parches4.log` + `render/parche/extra.txt`: P10C 3,27-fin · P9A 3,8-4,33 · P15B 12,85-16,45 · P8B 14,4-16,8 · P13A 10,4-10,8 · P14B 8,0-8,4 · P7A 6,5-8,85. Ya listos y mirados: P13B, P15C y P8B 9,8 (el fundido de salida se ve progresivo; el minero gira natural). `rumboSuave` solo se usa DENTRO de esos tramos.
- Cuadros P8A c8 + P12A c8 en un turno (`_cuadros15.log`).
- **Límite:** P13A con `rumboSuave` daría un trompo en 17,5 si se re-renderizara completa (vaivén de 5 idas): quitarlo antes.
- **P8A, zona 2D (25-dic, Tlacuache):** su tarjeta pasa a centro (1690, 845), entre 10,4 y 15,4 de la toma; (290, 845) queda libre. No cambiar nada en la escena por ella. Letreros limpios sobre G1 c7, P12A c7 y P12C c6.
- **11.ª vuelta (25-dic):** `_parches4` + extra terminados, 11 parches con costuras iguales al viejo y mismo número de cuadros. Primera prueba en imagen de `rumboSuave`: gira natural (tauren, jinetes, enano, jabalí, crías). P8A c8 y P12A c8 listos. TODO en manos del revisor (A: 11 parches · B: P11B · C: P12A y P8A c8). **Nada instalado hasta su ✔**; con ✔ → `python -X utf8 parches.py pon T…` y avisar segundos a Tlacuache. G1 y P12C renderizando (`_render_cola5.log`).
- **G1 y P12C RENDERIZADAS (25-dic 14:38)**, sin negros ni congelados; sumadas en video a la 11.ª vuelta del revisor. Van 22 de 24 con mp4 (faltan P12A y P8A, esperan su ✔).
- **G1, giro del caballo (25-dic, lo vio Tlacuache):** a los 5,80 pasaba de perfil (50°) a frente (-5°) en un cuadro, y regresaba igual a los 6,75. En código: `rumboSuave=.4` en `tomas.py` (caballo), único cambio de la toma, candados 0 ERROR; respaldo `_resp/r4/tomas_antes_caballo.py`. Si el revisor coincide: `parches.py rehaz G1:5.55-7.0` en el MISMO turno del render de P12A y P8A. Letreros de Tlacuache limpios sobre G1, P12C, P11B (video) y P12A, P8A (c8).
- **Dictamen 11.ª vuelta (25-dic ~14:48):** ✔ e **INSTALADAS** P15C (2,10-6,37 · 15,90-16,47), P11A (0-9,93), P9A (2,13-2,70 · 3,80-4,33 · 11,83-12,87), P15B (12,85-16,45), P13A (10,40-10,80), P14B (5,00-6,07 · 8,00-8,40), P7A (5,60-9,07). ✔ en cuadros P12A c8 y P8A c8 → renderizadas (`_render_cola6.log`).
- ✘ G1 caballo (5,80 y 6,75) → parche 5,5-7,1 hecho. ✘ P11B (mago 8,07/8,97, coyote 6,67) · P10C (raptor 6,70) · P13B (lobos sentados 9,10/9,40: `vuelta(fin=)`) · P12C (tigre 12,53, novato) · P14A (jabalíes con pasito atrás: se quitan los puntos que retroceden; los dos que embisten salen de las puertas con la manada, no del mar) · P8B (lobo cruzaba el caballo en 14,8: ahora da la vuelta por el fondo) → turno `_parches5.log`. Respaldos en `_resp/r5/`.
- Nuevo **`giros.py T…`**: calcula sin GPU todo giro de golpe de `camina` (correrlo ANTES de pedir cuadros en el siguiente video).
- Menores para el siguiente: espantapájaros roza el saco (P8A 10,7) · minero 5,50 y dos lobos por fundido 7,7 (P13B) · trol casi en el sitio (P15C 5,9-6,7) · tauren sobre la planta (P15B 14-16) · raptores pegados a árboles (P10C 4,8-5,6) · coyotes lejanos (P11A 2,4/3,0) · mago se agacha de golpe (P11B 7,2).
- **Disco (25-dic 15:00):** bajó a 14,4 GB porque el revisor guardó 9,7 GB de `v_<T>.npy` en el scratchpad; borrados. Pedirle SIEMPRE que borre sus .npy al terminar. `turno.py --estado/--help` NO existen: se forman como si fueran trabajo y se quedan colgados.
- **Turno `_parches5` listo (25-dic ~15:05, 16,8 s de toma):** P11B 6,3-9,3 · P10C 6,1-7,1 · P13B 8,8-fin · P12C 8,3-10,2 y 12,2-12,9 · P14A 6,07-11,3 · P8B 14,1-16,8, más G1 5,5-7,1; costuras medidas sin brinco y hojas miradas. En `render/parche/*_nuevo.mp4`, SIN instalar. **12.ª vuelta enviada al revisor** (esas 7 + P12A y P8A completas en video).
- **Dictamen 12.ª vuelta (25-dic):** ✔ G1, P11B, P10C, P13B, P12C, P8B → **INSTALADAS**; ✔ P8A (video completo). ✘ **P14A** 6,00-6,07 (un jabalí en primer plano se esfuma) y ✘ **P12A** 12,7-15,4 (el conejo flotaba y se hundía en la torre de monedas).
  - P14A: `a_la_vista` nueva en `t14.py` (parte la capa solo cuando NINGUNA parte del cuerpo se ve; antes miraba el centro). Quita también el que se desvanecía en 12,4-12,5. Medido con **`pops.py T`** (nuevo: capas que nacen/acaban a la vista): de 48 a 0 en la manada. Parche 6,07-14,35.
  - P12A: el conejo 2 espera al pie de la torre (3 brinquitos) y salta a la cima en 15,78-16,38 con las últimas monedas; torre completa en 15,86. Parche 11,6-fin.
  - Nuevos: `pops.py`, `dist.py T a b` (quién se encima con quién). Respaldo `_resp/r6/`. Menores nuevos: jabalíes encimados P14A 9,6-10,5 · conejo P12A 12,07 · lobos P13B 9,0-9,8 · mano del mago P8A 11,6 toca el borde.
- **CANDADO (25-dic, Tlacuache arma el MASTER con las 22):** en `render/` solo se pueden reemplazar `P14A.mp4` y `P12A.mp4`. Error visible en otra → avisarle ANTES de tocarla. Al instalar P14A y P12A con ✔ → avisarle de inmediato (dibuja 150-174 y 337-358 de la guía y une todo).
- **`_parches6` listo (25-dic):** P12A 11,6-fin y P14A 6,07-14,35 en `render/parche/*_nuevo.mp4`, costuras iguales al viejo, hojas miradas. **13.ª vuelta enviada al revisor**; con ✔ → `python -X utf8 parches.py pon P12A P14A` y avisar a Tlacuache.
- **13.ª vuelta: P12A ✔ y P14A ✔ → INSTALADAS. LAS 24 TOMAS ESTÁN INSTALADAS Y CON ✔ (25-dic).** Cambios: P12A 11,83-fin · P14A ver abajo. Menor que queda: P14A 6,00 (un jabalí gira de golpe entre polvo; ~5,2-6,07 se rehace con `rumboSuave` si un día se reabre), 5,40/5,57 más chicos, 13,27-13,50 dos encimados.

## 10. Cierre (25-dic): video subido y programado (UZR5sj-hz_E, mar 29-dic 09:00)
- **Falla mía:** entregué las 24 tomas sin `render/<T>_sfx.json` y salían mudas; Tlacuache escribió los 255 sonidos en `../_sfx_tomas.py` (molde). En el siguiente video, la toma se entrega CON su `_sfx.json` (`[seg local, ruta, vol]`).
- **P13B a tirones:** empezaba a medio cuadro (289,55 s) en `efectos.py`; el render estaba bien. Los inicios de toma van alineados a 1/30 s.
