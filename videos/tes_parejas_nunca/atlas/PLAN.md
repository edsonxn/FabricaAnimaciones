# PLAN de las tomas Atlas — tes_parejas_nunca (17-dic-2026, Gavilán)

Tema: «15 PAREJAS de Skyrim con las que NUNCA debes casarte» (cuenta regresiva 15 → 1; ~17 min; Profeta).
**Idea fuerza visual de TODO el Atlas: EL LAZO DE MARA.** El amuleto de Mara te ata a cada pareja con un cordón trenzado
de oro y hueso (el lazo de manos de las bodas nórdicas) tendido sobre el mapa entre TU casa / el Templo y SU pueblo. La
«trampa» de cada pareja es lo que le pasa a ESE lazo: se pone ROJO desde su lado y revienta, se enreda, tira de alguien
más, se queda colgando de una cama que no existe… Leyenda de color fija en todo el video:
**ORO = vínculo · ROJO = la trampa · GRIS = lo que pierdes (oro, bono, misión).**
Estado: FASE 1 (infraestructura + ★ del gancho + toma de prueba). Las tomas se dirigen con `../timeline.json` real (fase 2).

## 0. Cuota (§R64) y reparto — voz completa = 940 s (timeline.json; antes estimado ≈ 900 s (~15 min; CORRECCIÓN de Tlacuache 17-dic: los 657 s eran 76 de 104 frases)
- Atlas 20-30 % → **180-270 s; meta ≈ 230-245 s en 9 tomas** (≈ 26 s c/u).
- **≥ 60 % del Atlas antes del 35 % (≈ 315 s)**; **NADA después del 70 % (≈ 630 s)**. Se re-mide con timeline.json.
- Gancho Atlas en intro_2-4 (≈ 12-29 s estimado; ~20 s); los primeros segundos = gameplay + promesa.
- Tomas de 15-30 s separadas por clip; **≤ 20 s seguidos sin clip** (las de > 20 s se parten con un clip del candidato en
  una pausa de la voz). 3D grande: solo Riften (p10, 13,6 s = 1,4 %). El diorama del Colegio (p15) se descartó en la revisión del 17-dic: casi todo es mar y se veía un tambor oscuro.

## 1. Formas ★ YA USADAS en el canal (no se repiten, §R58/U7)
- Todas las de `tes_recompensas_nunca/atlas/PLAN.md` §1 (equis_tesoro … escritorio con velas) **más** las de recompensas:
  contador_hielo, tragaperras, etiquetas_nivel, armeria_comarcas, escalera_niveles, tramos_gemelos, colmillo_medidor,
  reloj_tramos, pedestal_recarga, balanza_monedas, clones_arco, cara_medalla (como ★; de apoyo §R44 sí), sello «PARA SIEMPRE».
- Del kit: `hilos` (cruceta de titiritero) y `hilo_rojo_t8` (lana roja con alfileres) → el lazo NO es un hilo recto con
  alfileres: es TRENZA 3D de dos hebras que se abre y revienta con chispas, y cada toma después cuenta otra cosa.
- **Letreros (estilo/entrada) usados en el canal:** tinta/barrido · piedra/clavo · runa/gira · pergamino/desenrolla ·
  cinta/gira · placa/rebote · mision/escribe · cartel/clavo · oro/zoom · piedra/sube · cartel/sube · cartel/zoom ·
  cinta/clavo · cinta/rebote · cinta/zoom · oro/barrido · oro/sube · pergamino/zoom · placa/desenrolla · placa/zoom ·
  runa/escribe · runa/sube · tinta/sube. **Aquí (nuevos):** oro/escribe (gancho), cartel/rebote, runa/barrido, tinta/clavo;
  para las demás: pergamino/clavo, piedra/escribe, mision/barrido, placa/clavo…
- **Cámaras usadas:** gancho diálogos (Skyrim → Soledad → aleja → Ventalia), gancho tesoros (Skyrim entero → sur…), gancho
  recompensas (Riften desde el NE a ras hacia la casa de Mercer → sube), demo. **Aquí el gancho entra por el SUROESTE**,
  baja en contrapicado bajo el amuleto y SALE HACIA ARRIBA hasta Skyrim entero (al revés que los otros: termina, no empieza,
  en el mapa completo). Las demás alternan órbita izq/der 25-40° y ninguna empieza en «Skyrim entero».

## 2. Modelos REALES (Skyrim SE, §8.17) — `videos/_kit_atlas3d/modelos_tes/` (`atlas/sacar_modelos.py`, dentro de turno.py)
| .glb | qué | uso |
|---|---|---|
| obj_amuleto_mara | Amuleto de Mara (ReligiousMaraLove, `mara/maraamuletgo.nif`) | gancho (sube y suelta el lazo), cierre |
| obj_anillo_matrimonio | Anillo de matrimonio (MarriageBondofMatrimony, `goldringgo.nif`) | 11 Ysolda (anillo de Moira), 10 Mjoll |
| obj_corona_boda | corona de flores del vestido de boda (`weddingdress/wreathgo.nif`) | 9 Camila / 8 Anwen |
| cuenco_mara | brasero del Templo de Mara (2 refs en la plaza) | gancho (ya va dentro de `riften_ciudad.glb`) |
| colmillo_mamut · savia_arbol | colmillo de mamut (requisito de Ysolda) · savia de Árbol Somnoliento (su contrabando) | 11 |
| moneda_oro · bolsa_monedas | 1 moneda (la boda de Angrenor) · bolsa (Taarie / tienda) | 12, 2 |
| cama_noble_doble | cama doble noble | 8 Anwen (en el templo no hay camas), 6, 5 |
| altar_mara · estatua_mago | santuario de Mara · estatua del Colegio | gancho/cierre · 15-14 |
| riften_ciudad (+ diorama `riften_*`) | Riften entera con el Templo de Mara (copiado de recompensas) | gancho |
| colegio (diorama + ciudad) | Colegio de Hibernalia y el pueblo (mundo Tamriel, centro 116259, 111530) | DESCARTADO (17-dic, ilegible) |
| whiterun_ciudad | Carrera Blanca (ya extraída en recompensas) | 11 / 5 / 3 (solo si sobra cuota; si no, losa) |
Caras (§R44): `atlas/caras.py` (UESP `SR-npc-*`) → `atlas/recorta_caras.py` → `img/<slug>_cara.png`: Maramal + las 15 +
Farkas + Aerin + Dinya Balu.

## 3. Tomas FINALES (fase 2, timeline.json = 940 s; 70 % = 658 s; 35 % = 329 s) — 194 s = 21 %
| id | frases | de-a (s) | ★ |
|---|---|---|---|
| at_gancho | intro_2-4 | 16,6-36,5 | lazo_mara: amuleto de Mara + 16 cordones, 15 revientan, Markarth «Nº 1» |
| at_p15 | p15_1-2 | 83,2-102,3 | losa 2D de Hibernalia + eco_bucle «No debimos perturbar Saarthal» (el 3D del Colegio se descartó) |
| at_p14 | p14_1 | 118,8-132,9 | velo_verde + caballo/vaca/perro |
| at_p13 | p13_2-3 | 183,1-203,0 | Hrefna asoma en tus casas (Hjerim, Brisaprado, Colmenar); «MEIERAN · NO EXISTE» |
| at_p12 | p12_2-3 | 230,0-248,3 | moneda real; goteo_monedas «−1» + contador; llave real, Casa Aretino a medias |
| at_p11 | p11_1-2 | 280,6-300,4 | colmillo real; savia real viaja del Árbol Somnoliento al mercado; «150 MONEDAS» |
| at_p11b | p11_4 | 309,1-321,2 | anillo real viaja a la Arboleda de la Bruma; cuerva |
| at_p10 | p10_1-2 | 342,4-362,3 | 3D Riften (13,6 s): amuleto en su templo, Cercenadora real, «+ AERIN» «2 × 1», mudanza |
| at_p9 | p9_1 | 388,6-399,3 | garra dorada real vuela del túmulo a Cauce Boscoso |
| at_p8 | p8_2-3 | 457,4-472,9 | cama real FANTASMA en el templo de Dibella; «+15 % ✗» |
| at_p7 | p7_2 | 495,7-507,6 | saco de dormir real a la puerta del cuartel de Morthal |
| at_p6 | p6_2 | 552,7-565,5 | «TU CASA» / «SU CASA» → «= LA MISMA» |

Antes de 329 s: 123 s (63 %). Ninguna > 20 s. Entre toma y toma, clip.

## 4. Qué necesito del hilo director (fase 2)
1. `../timeline.json` real (voz final) y el guion congelado (`guion.py`): sobre todo la intro (palabras del gancho desde
   ~20 s) y los n.º 15 → 8.
2. Qué tramos llevan clip real (para partir las tomas > 20 s en una pausa) y la duración final del video (cuota §R64).
3. Los nombres EXACTOS que dice la voz (Ventalia/Carrera Blanca/Hibernalia/Cauce Boscoso…, Camila vs. Camilla) para los
   letreros; y si el gancho conserva «Maramal», «doscientas» y «divorcio».
4. Confirmar que no hay Atlas después del 70 % y que el gancho va a los ~20 s.

## 5. Toma de PRUEBA (fase 1) — `at_gancho` con timeline ESTIMADO (`atlas/_timeline_estimado.py` lee `guion.py` congelado)
- 17-dic 08:00, respuesta de Tlacuache: la intro NO nombra Riften (frase 0 = divorcio). El gancho Atlas va en **intro_2-4**
  (≈ 12-29 s estimado; el número real sale con timeline.json) y **reglas_0** («Todo empieza en Riften… Maramal… doscientas»)
  queda como CLIP real de Maramal en el templo: dos tomas Atlas seguidas (gancho 17 s + Templo 12 s) romperían «≤ 20 s sin
  clip» y «tomas separadas por clip». El diorama de Riften se guarda para **p10 Mjoll (Casa de Aerin)**.
- Reservado a MG (sin Atlas): reglas_1-3 y toda frase de comentario (Nicolás p15_3, Ander p14_5, Abraham p13, cr1,
  José p11, Racing p10, Mario p9). Dentro de cada ventana Tlacuache solo pone el aviso del número (y = .13): nada mío arriba.
- Prueba v1 (texto provisional con Riften, 07:21): el lazo funciona (trenza, onda roja, chispas, brasa) pero el diorama de
  Riften con 2 000 álamos tapó la cámara a ras (amuleto invisible) y los cordones a 80 de distancia salían gruesos (.26).
  Lecciones: cámara a ras SOLO sobre el agua/la plaza abierta y árboles ≤ 900; grosor lejano ≤ .12.
- Prueba v2: `../previews/atlas_prueba.jpg` (cuadros sueltos en `atlas/rev/prueba/`).
- Prueba v2-v7 (guion congelado, intro_2-4, 07:40-08:35): la luz de 2 600 quemaba el papel (→ 14); `giro` con claves en
  `modelo` da NaN y el modelo desaparece (→ número fijo); el amuleto `go` viene acostado: **`tumba=90`** (con −90 sale de
  cabeza) y se escala con **`ancho`** (con `alto` sale gigante: su alto0 es el grosor); cordones .16 lejos se leen bien.
  Hoja final: `../previews/atlas_prueba.jpg` (v7). Pendiente al re-anclar: el amuleto podría ser más grande en el arranque.
- `tomas/_lista.json` NO se deja con tiempos estimados (se borró): se escribe en la fase 2 con timeline.json.
- Ritmo medido (fase 1): 1 toma de prueba + infraestructura en ~1 h 45 min, casi todo esperando la fila de GPU (cada
  vuelta de cuadros = 4-25 min de espera por los renders de wow_hardcore_reglas; render propio de 17 cuadros < 1 min).
  Fase 2 estimada: ~25-35 min por toma con la fila libre → 9 tomas ≈ 4-5 h; si la fila sigue llena, más.
