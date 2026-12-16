# PLAN de las tomas Atlas — tes_recompensas_nunca (16-dic-2026, subagente Atlas)

Tema: «15 recompensas de Skyrim que NUNCA debes tomar pronto» = únicos NIVELADOS (su poder se fija al nivel en que los
recibes). Idea fuerza visual de TODO el Atlas: **el objeto se congela en tu nivel mientras tú sigues subiendo.**
Estado: FASE 1 (infraestructura + modelos + propuesta). Las tomas se dirigen con `../timeline.json` real (fase 2).

## 0. Cuota (§R64) y reparto — se fija con el timeline real
- ~17 min ≈ 1 020 s → Atlas **205-305 s**; meta **≈ 240 s en 9 tomas** (≈ 26 s c/u).
- Una toma en el PRIMER MINUTO (el gancho = la mejor toma, §R61-7), **≥ 60 % del tiempo Atlas antes del 35 %** (≈ 357 s)
  y **NADA después del 70 %** (≈ 714 s). Orden de entrega si no llego a todas: gancho → las del primer 35 % (≥ 20 %).
- ≤ 20 s seguidos sin clip: las tomas de > 20 s se parten con un clip real del objeto en medio (corte en pausa de la voz).
- 3D grande (diorama con modelos / mundo real) ≈ 5 % del video (≤ 8 %): solo el gancho (Riften) y 1 toma más.

## 1. Formas ★ YA USADAS en el canal (no se repiten, §R58/U7)
Revisado en los JSON de `_atlas_tamriel`, `_atlas_tes_modelos`, `tes_tesoros_escondidos`, `tes_dialogos_cambian`.
- **Capas ★ ya gastadas (no volver a usar como ★):** equis_tesoro, pilares_t6, niebla_guerra_t1, peones, brillo_oculto_er1,
  lamina, zarpas, iconos_mapa_er1, tooltip, faro_t8, circulo_tinta_er1, ojos, icono_nevado_t5sol, aviso_mision, huellas,
  gota, anillos_puesto_t3, sello (haz), alfiler_t8, signo «?», jaula, pedazos_aldea_er, pergamino (vuela), pozo, region,
  pendon, puerta_celda, destello_b, empalizada (anillos de muro), remolino_pon_d, vetas_oro_e1, carta_cae_f, medallon_er7,
  mirada (rayo), estandarte, puerta (V/candado de los enanos), nova, rumor_dlg, retratos_dlg, anillo_razas, monedas_dlg,
  pasaporte_dlg, circulo_lobo, cara_cita, ventisca, luces/faroles, bandera, dragón que escupe fuego (demo), escritorio con
  velas de cuerno (demo).
- **Letreros (estilo/entrada) ya usados:** tinta/barrido · piedra/clavo · runa/gira · pergamino/desenrolla · cinta/gira ·
  placa/rebote · mision/escribe · cartel/clavo · oro/zoom · piedra/sube (tesoros). Libres: combinaciones nuevas
  (p. ej. runa/runas, oro/escribe, cinta/barrido…) o un estilo nuevo «hielo» (escarcha) para este video.
- **Cámaras ya usadas:** «Skyrim → baja a Soledad → aleja → cruza a Ventalia» (gancho diálogos), «Skyrim entero → sur →
  Falkreath → Cyrodiil → gruta → aleja» (gancho tesoros), la de la demo (papel → Carrera Blanca a ras → dragón → mini).
  Aquí: ninguna empieza en «Skyrim entero» ni repite «acerca → gira- → aleja» de at_p20; alternar órbita izq/der 25-40°.

## 2. Modelos REALES extraídos (Skyrim SE, `nucleo/atlas3d/bethesda/`, §8.17) — `videos/_kit_atlas3d/modelos_tes/`
Rutas del `.nif` sacadas del `.esm` con `atlas/objetos_esm.py` (WEAP → MODL; ARMO → MOD2 = modelo de suelo). Script:
`atlas/sacar_modelos.py` (dentro de `turno.py`). Todos con `NIF_OPACO=1`. Revisión de texturas: `rev/prueba_objetos_*.jpg`.
| .glb | objeto (EDID del .esm) | nota |
|---|---|---|
| obj_escalofrio | Escalofrío / Chillrend (TG07Chillrend001-**006** = 6 versiones por nivel) | malla propia (cristal azul) |
| obj_hoja_ruisenor | Hoja del Ruiseñor (NightingaleBlade01-**05**) | |
| obj_arco_ruisenor | Arco del Ruiseñor (NightingaleBow01-05) | |
| obj_armadura_ruisenor | Armadura del Ruiseñor: torso + capucha + guantes + botas (modelos de suelo juntos) | |
| obj_espada_antigua | Hoja Pálida (dunFrostmereCryptPaleBlade01-05) **y** Hoja negra de Gauldur (dunFolgunthurMikrulSword02-06): las dos usan `draugrsword.nif` | el brillo de cada una = efecto nuestro |
| obj_hoja_negra_gauldur | `draugrmagicsword.nif` (el del Fantasma, dunAnsilvundGhostblade) | NO es la Hoja negra: solo si sale la Hoja fantasma |
| obj_arco_negro_gauldur | Arco negro de Gauldur (dunGeirmundSigdisBow02-06) | `draugrbowskinned.nif` |
| obj_daga_valdr | Daga de la Suerte de Valdr (dunMossMotherValdrDagger) | `steeldagger.nif` (con vaina) |
| obj_escudo_ensangrentados | Escudo de los Ensangrentados (dunTargeOfTheBloodedShield) | `spikedshield.nif` |
| obj_espada_harkon | Espada de Harkon (DLC1HarkonsSword, Dawnguard) | |
| obj_amuleto_articulacion | Amuleto de la Articulación (TGAmuletofArticulation01-07) | |
| obj_yelmo_yngol | Yelmo de Yngol (DunYngolBarrowSteelPlateHelmet) | |
| obj_amuleto_gauldur | Amuleto de Gauldur (dunGauldurAmulet) | los 3 fragmentos: `brokenamulet{top,middle,bottom}go` (por sacar si sale Gauldur) |
| cofre_noble · cofre_nordico · vitrina · placa_arma | utilería: cofre de clase alta, cofre nórdico de las ruinas, VITRINA grande (Escalofrío está en una vitrina de la Mansión Riftweald), placa de pared para armas | |
| aspen01 · aspen03 | álamos dorados de la Grieta (bosque de Riften) | + pinos/matorral/rocas de la demo |
| riften_ciudad | **Riften ENTERA** (RiftenWorld, refs en su sitio; centro 173600, −96400) | sale de `ciudad riften` |
Añadidos 00:35 tras `investigacion.md`: **hacha_1_hierro … hacha_8_daedrico** (hacha de guerra de los 8 materiales:
el Hacha de Carrera Blanca es genérica por nivel), **espada_hierro/acero/ebano/daedrica** (armas de thane), **obj_azote_dragones**
(`akaviri/bladessword.nif`, MQ203AkaviriKatana1-5), **obj_espada_miraak** + **obj_mascara_miraak** (Dragonborn),
**obj_aro_mago** (`circlets/circlet2_go.nif`, MG04Reward01-06). Escudo de Soledad: sin EDID propio encontrado → clip.
Notas de uso en la capa `modelo`: armas con **`escala` ≈ .02** (con `alto` salen gigantes), **`oculta="[Bb]lood|^Scb"`**
(Escalofrío, Ruiseñor y espada_antigua traen mallas de SANGRE moradas/verdes), escudo con `dy`/`nivel` (su malla va de
y −20 a 2: queda bajo el papel), la ciudad con **`nivel=0`** (ciudad.py ya resta el nivel del centro).

Lugares con relieve REAL (celdas LAND del `.esm`; terreno.py; escala .000219; ×1,3):
- **Riften** `atlas/diorama/riften_*` + `riften_ciudad.glb` (502 refs): uv = ícono dibujado .877, .787; radio 6 200
  (con 11 000 la montaña del SE hacía una muralla); alto .705; **lago Honrich de AGUA**: `terreno.py` acepta ahora
  `agua_z` (XCLW = 10 624) + `agua_semilla` (solo el agua conectada; mejora ADITIVA, sin la clave sale como antes).
  Mansión Riftweald (`rtmercerfreys01`) en uv .88057, .78508, Y .54. Probado: `rev/hoja_prueba_riften.jpg`.
- **Carrera Blanca** `atlas/diorama/whiterun_*` + **`whiterun_rn_ciudad.glb`** (579 refs; centro 22 600, −3 600, nivel
  −3 156): uv = escudo DIBUJADO .544, .515 (el cálculo daba .4927 = encima del rótulo); alto .817. OJO: `whiterun_ciudad.glb`
  es el de la demo `_atlas_tes_modelos` (otro centro, 27 297, −3 488): ciudad.py lo pisó al sacar el nuestro → restaurado
  byte a byte y el nuestro renombrado `_rn_`; `sacar_modelos.py` ya escribe `whiterun_rn_ciudad`. Prueba: `rev/prueba_whiterun/`.
Caras (`img/caras_src/`, UESP; recortar con `recorta_caras.py`): mercer, karliah, brynjolf, balgruuf, savos, valdr, vex, falk;
+ brynjolf/delvin/harkon ya recortadas en `img/`. Sin foto en UESP: Miraak (usar su máscara 3D), Gauldurson (draugr).

## 3. Propuesta de tomas (10) — casadas con `guion.py` (estimado 2,3 palabras/s ≈ 1 020 s; se ajusta con timeline.json)
Receta `_ref_forsaken` (§R73) en todas las de 3D. Leyenda de color (U21): **azul hielo = fijado**, **oro = lo que tendrías
al nivel alto**, **rojo = no lo tomes aún**. ★ = capa NUEVA (no existe en el canal).
| T | frase (estimado) | lugar | qué se ve | ★ nueva |
|---|---|---|---|---|
| T1 GANCHO | intro f0 (0-15 s) «antes del nivel once… cinco puntos… treinta… seis veces más. Para siempre.» | Riften brota (lago de agua real, álamos) → cámara a ras hacia la Mansión Riftweald → la Desgarradora gélida real flota ante la puerta | dos placas de pie: **TU NIVEL** (oro) sube 9 → 46; **DESGARRADORA** se queda en 5 y la ESCARCHA la cubre en 1 s (ramas de cristal + esquirlas 3D que caen), «PARA SIEMPRE» agrietado; al 46 asoma un 30 fantasma en oro (×6) | **`contador_hielo`** (YA PROGRAMADA en atlas.js + registro en `chequeo.py`/`tomas.py`; probada en `rev/prueba_riften/`: escarcha, esquirlas, «PARA SIEMPRE», número siempre legible; `fantasma=["AL 46: 30", t]`) |
| T2 | intro f1-f2 (15-33 s) «se quedan con el nivel… el juego no te avisa… quince recompensas» | papel de Skyrim entero inclinado (sin brotar) | los 15 lugares de la lista se encienden en cuenta regresiva (15 → 1), cada uno con un **candado de rueda** cuyo dial marca el nivel que lo fija | ★ `candados_nivel` |
| T3 | p15 f1-f3 (≈ 46-75 s) amuleto: 7 versiones al azar, guardar/recargar | Riften de nuevo pero desde el lago, a ras, hacia la Cisterna (otra cámara) | el Amuleto real gira en una **ruleta de 7 casillas** (5 % … 35 %); cae en 5 %, **flecha de recarga** la vuelve a girar → 35 % | ★ `ruleta_recarga` |
| T4 | p14 f1-f4 (≈ 92-140 s; se parte con clip) «las nueve comarcas, cada una con su arma» (respuesta a Hugo: PROMESA visual) | papel: las 9 comarcas suben en losa una a una | sobre cada losa, el arma real de pie (hierro → ébano según una aguja de nivel); **la Grieta: soporte VACÍO con «?»** que se queda en negro | ★ `armeria_comarcas` |
| T5 | p13 f1-f3 (≈ 145-180 s) hacha por nivel: hierro 1 … daédrico 47 | Carrera Blanca brota (relieve real + ciudad) → Cuenca del Dragón | **escalera de 8 hachas reales** (peldaños con su nivel 1/4/7/13/20/28/37/47); una ficha «TU NIVEL ~6» se para en el acero; el peldaño 47 en rojo | ★ `escalera_material` |
| T6 | p12 f2-f3 (≈ 215-235 s) 10 % → 30 %; 32-39 = idéntico | papel en Soledad (Palacio Azul) | 5 barras de tramo; las de 25-31 y 32-39 se **funden en una sola** con un «=» | ★ `tramos_gemelos` |
| T7 | p11 f1-f3 (≈ 260-290 s) templo de Refugio Celestial, 20 → 40 contra dragones | la Aguja de Karth (Marca) brota; katana real sobre la mesa de la armería | **sombra de dragón** que cruza el mapa y un medidor 20 → 40 que solo se llena con el nivel (19 / 46) | ★ `sombra_dragon` |
| T8 | p10 f1-f3 (≈ 340-375 s) Miraak: 3 tramos, se fija al APARECER el cadáver | papel → borde de Solstheim (al NE) | espada + máscara reales sobre un **reloj de 3 sectores** (≤44 / 45-59 / 60+); la aguja se congela solo cuando cae el cadáver | ★ `reloj_tramos` |
| T9 | p9 f1-f3 (≈ 390-420 s) Cripta del Páramo Gélido; pedestal que recarga | el Pálido, losa fría | Filo Lívido real en su pedestal; **anillo de carga** que se rellena al posarla | ★ `pedestal_carga` |
| T10 | p5 f3 (≈ 670-690 s, antes del 70 %) «se fija la primera vez que el juego genera la mazmorra» | papel: Folgunthur, Sala de Geirmund, Saarthal, Roca de la Cuenca | las 4 mazmorras se **encienden A LA VEZ** unidas por un hilo azul (avance del n.º 1 sin destriparlo) | ★ `mazmorras_enlazadas` |
Cuenta: T1 15 + T2 18 + T3 22 + T4 26 + T5 25 + T6 16 + T7 22 + T8 22 + T9 18 + T10 16 ≈ **200-240 s ≈ 20-24 %**;
T1-T7 (≈ 145 s) caen antes del 35 % → ≥ 60 % ✔; nada después de T10. Las de > 20 s llevan ventana de clip (U13).
3D grande solo en T1 (Riften) y T5 (Carrera Blanca), ≤ 14 s cada tramo.
Orden de entrega si no llego a todas: T1 → T4 → T5 → T3 → T2 → T7 → (≥ 20 % con T1-T7) → T8-T10.

## 4. Qué necesito del hilo director
1. `timeline.json` real (inicio/fin de cada frase) y el `guion.py` CONGELADO de intro…p5 (si cambia una frase de T1-T10, avisar).
2. Qué tramos van a pantalla completa con clip (para no tapar clips buenos) y las ventanas de MG suyas en intro…p5.
3. Confirmar que **no** pone Atlas en p4-cierre (70 %+) y que T4 (las 9 comarcas) cumple la promesa a Hugo (p14 f4).
4. Nombres en pantalla tal como los dice la voz: «Desgarradora gélida», «Hoja de Falkreath»… (uso los de `investigacion.md`).

## 5. TOMAS REALES (FASE 2, 16-dic 01:30) — con timeline.json (975,6 s)
| toma | de-a (s globales) | frase | ★ (capa nueva en `atlas.js`) |
|---|---|---|---|
| at_gancho | 0,0-14,3 | intro_0/1 | `contador_hielo` (Escalofrío real, TU NIVEL sube, la placa se congela) |
| at_intro2 | 21,8-39,9 | intro_2/3 | `etiquetas_nivel` (15 etiquetas colgadas en cuenta atrás que se voltean con su nivel) + siluetas de 2 armas atadas al Colegio |
| at_p15 | 48,0-66,1 | p15_1/2 | `tragaperras` (rodillo con las 7 versiones del amuleto, frena en 5 % y 35 %) + Brynjolf + amuleto real |
| at_p14 | 111,9-131,8 | p14_3/4 | `armeria_comarcas` (pedestal + arma REAL en cada capital; Riften vacía). Hueco Hugo 120,6-124,6 con la cámara alejándose |
| at_p13 | 137,0-156,3 | p13_1/2 | `escalera_niveles` (8 hachas REALES 1…47, ficha TU NIVEL se para en acero) + Carrera Blanca brota + Balgruuf |
| at_p12 | 202,9-222,9 | p12_2/3 | `tramos_gemelos` (columnas 10-15-20-20-30 %, las dos de 20 se funden «=») + Falk |
| at_p11 | 251,5-271,0 | p11_1/2 | `colmillo_medidor` (+20 / fantasma +40 / descarga fija) + katana real + dragón |
| at_p10 | 322,2-340,8 | p10_1/2 | `reloj_tramos` (3 sectores) + espada y máscara REALES de Miraak, Solstheim |
| at_p10b | 347,1-358,7 | p10_3 | el reloj VUELVE (`vuelve`) + `sello` en otro papel (runas de Apocrypha = el cadáver que fija) |
| at_p9 | 378,7-398,7 | p9_2/3 | `pedestal_recarga` (anillo de carga se gasta y se llena al bajar el Filo Lívido) |
| at_p7 | 488,8-506,8 | p7_2/3 | `balanza_monedas` (295 vs 5434, sello ×18) |
| at_p5 | 631,7-646,0 | p5_2 | `clones_arco` (Arco negro REAL se desdobla en 5 clones, uno por tramo UESP: 8/10 · 8/15 · 14/20 · 14/25 · 14/30) |
Cambios del coordinador aplicados: sin `mazmorras_enlazadas`; T2 sin candados; arriba del cuadro libre para «Número N».

### 5.1 Estado de entrega (16-dic 02:55)
- 12 tomas renderizadas en `render/` (lotes `_r1`…`_r7`); `_lista.json` con de/a globales. Atlas 211,6 s = 21,7 % (piso 20 %); 69,8 % antes de 341 s; nada después de 646 s.
- `chequeo.py` 0 ERROR · `repetidos.py` 0 reciclajes.
- Lección (atlas.js `ADJUNTOS`): una malla de Bethesda llamada `helm_*`/`head_*` (cascos, máscaras de sacerdote dragón) se OCULTA como adjunto de WoW sin hueso → poner `adjuntos="tal cual"` en la capa `modelo`.
- Lección: máscaras/cascos de Bethesda ya vienen de pie (Y arriba): sin `tumba`; miran a -Z → `giro≈180` para que la cara mire a cámara (FrontSide: de espaldas no se ve).
- El Amuleto de la Articulación real es casi todo cadena: en 3D se lee como un aro dorado fino (queda como acento; el dato lo lleva la tragaperras).
- 03:05 arreglos del coordinador (lote `_r8`, mismo de/a): at_gancho sello «PARA SIEMPRE» opaco y abajo, el 5 sube y se lee; at_p12 etiqueta única «NV 25-39» al fundirse + «ESPERAR: +0» al sur + Escudo de Soledad (pegatina en medallón) en 0,6-2,6 s; at_p14 armas salen de oeste a este (10,8-17,2 s) con `tam` 3,6 y `rotulo` ,5, cámara cenital (incl 62-63, dist 108-113) sin borde negro ni letreros cortados.
