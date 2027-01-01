# Lo que falta sacar del juego · «Una más y me duermo»
Todo en versión VANILLA (Classic Era), con `exp/exporta.py`, que ya abre Classic, saca y cierra. Los números de PNJ son de memoria: se confirman en Wowhead Classic antes de pedirlos.
Los `o1_*` que había (85-124 MB) son los modelos NUEVOS de retail: no se usan.

## Ya pedidos para la escena 3 (sirven para todo el capítulo)
Orcos: THRALLDOS (`thral`), VIEJOSABIO (`sabio`), MIOMIO (`mio`), dos de relleno (`orcon`, `orca`) · Trols: TOMASGARCIA (`tomas`), SINSUEÑO novato (`sinsu`), CURITA (`curita`), dos de relleno (`trolon`, `trola`) · jabalí · nueve armas de nivel 1 · terreno del Valle de los Retos.

## Falta
| Qué | Dónde está | Escenas |
|---|---|---|
| **ZOG y sus peones** (Peón vago) | PNJ 10556; en vanilla el peón es el orco `character/orc/male` vestido de PNJ | 5, 12 |
| **KALTUNK** | PNJ 10176, orco vestido de PNJ | 2 |
| Capataz Thazz'ril (dueño de la cachiporra) | PNJ 11378 | 5 |
| **Familiar vil** (hacen falta 20 copias) | `creature/imp/imp.m2` | 6, 8, 11 |
| **YARROG** | PNJ 3183, orco brujo | 10, 11 |
| SINSUEÑO de nivel 60 | `sinsu` con armadura de banda y hombreras enteras | 10 |
| Lobo de montar | `creature/direwolf/ridingdirewolf.m2` | 10 |
| Escórpido | `creature/scorpion/scorpion.m2` | fondo del valle, 6 |
| Gorro rosa | `item/objectcomponents/head/helm_cloth_*_orm.m2`, teñido | 6 a 12 |
| Pantalones rasgados (el ícono y puestos) | falta confirmar el nombre y el premio REAL de «Medallón del Filo Ardiente» y «Peones vagos» | 12 |
| Cachiporra de la misión | `item/objectcomponents/weapon/club_1h_*` | 5, 8, 12 |
| Toga, garra, pata de escórpido, agua (íconos) | íconos de la interfaz | 6 |
| **Cueva del Filo Ardiente** | viene pegada al terreno del valle: revisar en las casillas 39-40_32-34 | 7, 8, 10 |
| Guarida de los novatos (chozas, hoguera) | `kalimdor/buildings/*`, `orctents/orctent.m2`, `orcbonfire.m2`; también viene con el terreno | 2, 5 |
| Playa de Durotar | casillas de la costa este, por pedir | 11 |
| Árbol torcido | `durotartree01`-`08` | 7 |
| Pedestal de crear personaje orco | pantalla de creación de Classic (`interface/glues/models/ui_orc`) | 1 |

## Hecho a mano (el juego no lo trae)
Jarra de CURITA, montoncito de tierra y terrones (`utileria_o.py`). Faltan: letrero «AQUÍ NO ES», hoja de la misión, mesa puesta de TOMASGARCIA, pez en el gorro, pájaro en el puño.

## Sonidos que faltan para las otras escenas
Voces del peón (`creature/peon/peon*`) · familiar vil · campanada de la Horda (`doodad/belltollhorde`) · alarma del reloj · chapuzones · muertes de orco y trol · botín, monedas y dados · conjuros. De la lista del libreto, `citymusic/orgrimmar/*` NO aparece con ese nombre en la lista del cliente: hay que buscarla con otro.

## 31-dic-2026 13:45
- Pedidos en `exp/exporta2.py`: todo lo de la tabla menos el capataz (no sale en `planos.py`), más pez, platón, tarro, mesa, banca, fogón, leña, tocón, pergamino y pájaro (todos de vanilla: ya no se hacen a mano).
- La costa de la escena 11 viene en la casilla 40_33 (ya sacada); árboles, tapetes, antorchas y cercas orcas, también. La cueva se busca en 39_32 / 40_32.
