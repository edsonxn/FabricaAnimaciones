# _demo_atlas_poniente — DEMO del Kit Atlas 3D: Páramos de Poniente (3-dic-2026)

- canal: sin canal (demo del kit; NO se sube a YouTube ni se registra en ningún canal)
- encargo: sesión madre `local_723c4b0e…` (pedido del usuario): demo nueva, ~3 min, muy pulida, con U16 (zona enriquecida) y la regla nueva U17 (transiciones de la referencia `p1TG7lQpB7s`)
- tema: Páramos de Poniente → granjas abandonadas, Colina del Centinela, Arroyo de la Luna → los canteros que Ventormenta no pagó = Hermandad Defias (Edwin VanCleef) → Minas de la Muerte hasta el barco. **Nunca Bosque del Ocaso.**
- voz: Remy Eleven (clon cuenta 4 `85fXV7fDzTkc42RZ8wJT`, `eleven_v4_turbo`) · música: OST oficial de Westfall `R7FGebBI8JM` · SFX del juego
- salida: `salida/demo_atlas_poniente_MASTER.mp4` (1080p) → `verificar` → `avisar` → Rayo

## En curso
◐ 4-dic 11:35 · ARREGLO pedido por el usuario («revisa la primera escena… la posición de los mapas la pusiste mal… asegúrate
que no vuelva a pasar»): en A_reinos las losas de Elwynn y Poniente subían una zona al NORTE de la suya (Elwynn sobre «DEL
ESTE»). Causa: `PAPEL()` ponía `orla` .35 fija y `papel/reinos_base_orla.jpg` trae .15 → atlas.js estiraba la pintura ×1,31
desde el centro; las losas (en su u,v real) quedaban corridas. Arreglo: `PAPEL()` MIDE la orla de la textura (también en la
plantilla `wow_bandas_9dic/atlas/tomas.py`); `tomas.py` regenerado (solo cambia `A_reinos.json`: orla .35 → .15; las demás
iguales en contenido); `nucleo/atlas3d/chequeo.py` (12) da ERROR si la orla declarada ≠ la real o si una losa es de otro rect
(pasado por todos los videos del kit: solo fallaba esta toma); regla en `docs/estilo_atlas3d.md` (U15 «REGISTRO» y §6).
A_reinos re-renderizado (40 s, cuadros mirados: la losa calza con la frontera pintada) → MASTER rehecho por `turno.py`
(`_master_orla.log`). Respaldos en `atlas/_tomas_antes_orla/`. Falta: hoja de la primera escena, Rayo, commit.

✔ ENTREGADO (versión con el error de A_reinos) — 4-dic 09:58 · `salida/demo_atlas_poniente_MASTER.mp4` (1920x1080, 30 fps, 2:43,8, AAC 256k).
`verificar_demo.py` (= `nucleo/verificar.py` adaptado: Whisper large-v3 frase por frase sobre la mezcla FINAL): CER medio
1,3 %; las frases con CER > 2 % son nombres del juego que Whisper escribe a su modo también en la voz limpia (Sejade,
aldean, Nolstar Parrío, Berna, «rey» por «reino» al final), salvo una: el cañonazo de «su propia puerta» la tapaba
(+10 dB; Whisper oía «muerte») → movido 0,3 s después de la palabra (`capa2d.py`), mezcla rehecha con
`montaje.py --audio` (14 s, sin re-render) y la frase ya da CER 0. Desfase MP4 vs mezcla 0 ms. Hoja de 12 cuadros
decodificados (`previews/final_hoja.jpg`) mirada a mano: OK. `fab.py avisar` hecho. Rayo: la instancia abierta desde
el 3-dic tenía la tubería viva pero no ejecutaba los envíos (sin bitácora 30 h) → reiniciada; el MASTER quedó en el
buzón (teléfono fuera de la wifi). NO se sube a YouTube.

◐ anterior — 4-dic 08:25 · 10 tomas RENDERIZADAS (`atlas/render/`, 11-74 s cada una) y revisadas en cuadros de prueba
(`atlas/rev/`) y en el montaje compuesto (`atlas/rev_montaje/`). Arreglos tras mirar: sal de B en grano fino (no manchas
de nieve), hollín de C = brasas sueltas (no anillos), tarjeta de VanCleef = FOTO con su cara (el clip del camarote no la
muestra; §R44), «SIN PAGAR» de la factura cabe entero, B arde en «quemó» y se sala en «saló». `montaje.py`: la envolvente
de la voz para el ducking era `np.convolve` O(n·k) (≈ 30 min); ahora media móvil O(n), mezcla en 18 s. MASTER por `turno.py` el 4-dic.

◐ parcial — 3-dic 22:14 · CHECKPOINT POR APAGADO DE LA PC (aviso del usuario):
- QUEDÓ EN: paso 5 de 8 (tomas). Los 4 mapas ×4 (ESRGAN en CPU) TERMINADOS y `atlas/papel/` regenerado con ellos
  (`papel.py --hojas`). Ningún render lanzado; ningún turno de GPU mío en cola (el 30776 lo cerré).
- Workflow `disenar-tomas-3d` run `wf_0b7e8f92-42a`: 7 directores TERMINARON (su código está en disco:
  `atlas/_dirigir/<toma>/seccion_*.py` + `capas_*.js`/`capa_*.js` + `capa2d_*.py`; E1 y F con versión `v2/`); el
  crítico dejó `atlas/_dirigir/_critico/chequeo.txt`; al apagar seguía 1 revisión (journal con 9 resultados).
- RETOMAR (en este mismo hilo): `Workflow({resumeFromRunId: "wf_0b7e8f92-42a", scriptPath: <el mismo>})` reusa lo
  hecho y solo repite la revisión cortada. Si no se puede reanudar: armar `atlas/tomas.py` a mano con las 7
  `seccion_*.py` (la `v2/` donde exista) + agregar SOLO las capas nuevas a `nucleo/atlas3d/atlas.js`, luego
  `PYTHONUTF8=1 python videos/_demo_atlas_poniente/atlas/tomas.py` y
  `python nucleo/atlas3d/chequeo.py videos/_demo_atlas_poniente/atlas/tomas --previos videos/wow_bandas_9dic/atlas/tomas videos/_kit_atlas3d videos/_atlas_tamriel/atlas/tomas videos/_atlas_yermo/atlas/tomas videos/fo_mojave_despues/atlas/tomas`
  hasta 0 ERROR → render por toma: `python nucleo/atlas3d/turno.py --yo _demo_atlas_poniente "python nucleo/atlas3d/render.py videos/_demo_atlas_poniente/atlas/tomas/<T>.json videos/_demo_atlas_poniente/atlas/render/<T>.mp4"`
  → completar `capa2d.py` (piezas ancladas de los `capa2d_*.py` de cada director) y destapa/niebla de D_viaje en
  `montaje.py` → `python videos/_demo_atlas_poniente/montaje.py --cuadros` → MASTER por turno → verificar → avisar → Rayo → commit.

◐ anterior — 3-dic 20:05:
- HECHO: U17 en docs + piezas (`nucleo/mg_atlas.py`, `nucleo/atlas3d/viaje.py`). Guion ALARGADO a 20 frases (6 nuevas,
  todas de `_investigacion.md`: reloj de los Cejade, campos quemados y salados + retirada de la guardia, VanCleef echa a
  los granjeros / minas de oro / gnolls Zarparrío, el barco sin nombre y su puerta, la carta sin enviar a Baros Alexston,
  Gryan y la cabeza de VanCleef). Voz Remy (cuenta 4) + Whisper → `voz/frases.json`: 149,4 s de voz, fin 162,2 s (≈ 2:45
  de video). `atlas/_voz_tomas.txt` (palabras por toma). Clips reales: 20 en `clips/` (`clips.json`, `_hoja.jpg`
  revisada). Utilería: 24 GLB + `guardtower_set1.glb` (torre REAL de la Colina, zona 56.89, 47.18). Mundo real
  `wx/mundo/arroyo.glb` (31 MB). OST bajada.
- EN MARCHA: Workflow `disenar-tomas-3d` (run `wf_0b7e8f92-42a`, 7 tomas); ESRGAN ×4 en CPU de poniente/minas_1/
  minas_2/ocaso (`_reescalar_cpu.log`; turno de GPU 30776 sigue en cola por si llega antes).
- PENDIENTE: `papel.py --hojas` con los 4k → pegar tomas en `atlas/tomas.py` → chequeo → render por turno → montaje.
- wow.export se colgó 2 veces exportando doodads (29_51 a las 18:46 y 30_51 a las 19:23): 30_51/30_52 no hacen falta
  (la torre salió en 29_51).

## Formas 3D (una fila por toma; ninguna repetida de wow_bandas_9dic, _kit_atlas3d, _atlas_tamriel, _atlas_yermo, fo_mojave_despues)
| Toma | Tramo | Forma | ★ |
|---|---|---|---|
| A_reinos | 0:00-0:13 | papel M del continente → retroceso que ENDEREZA (U17) → Elwynn y Poniente en losa | parcelas rayadas del mapa en oro hasta la costa; cosecha en arco a Ventormenta; apagón en «O…» |
| B_granjas | 0:15-0:51 | losa de zona con minis REALES en su coordenada; recorrido S→Cejade→Saldean→Colina→fuera hacia Ventormenta | carreta de los Cejade huye; destello del reloj; vecinas a fantasma; torre sube del icono; 3 flechas de la Milicia; campos arden y se salan; guardia sale de Poniente |
| C_albaniles | 0:55-1:33 | papel de región DE ÉPOCA; Ventormenta como sublosa del mapa M de Elwynn | muralla sillar a sillar borra el hollín; sillar que mata a la reina; éxodo de sillares a Poniente y tinte Defias |
| D_viaje (+ gemela papel) | 1:32-1:38 | VIAJE U17: el mundo real de wow.export (Arroyo de la Luna) se destapa desde el destino → niebla → clip | remolino de polvo por la calle vacía que la mina se traga; vagoneta que se hunde bajo la losa |
| E1_minas | 1:39-1:48 | mapa de mazmorra 1 en losa, túneles con utilería de las Minas | vetas de oro en ola; fragua con chispas; barriles de pólvora |
| E2_cala | 1:55-2:11 | mapa de mazmorra 2; el barco DIBUJADO se despega del agua como su propia losa | puerta de mar en esquema que se abre y se cierra; placa de nombre VACÍA |
| F_carta | 2:18-2:29 | papel de región con dos rutas que se quedan a medias | la carta muere en el borde de Poniente y Baros en la puerta de Ventormenta |
| F_regreso (+ gemela papel) | 2:34-2:44 | REGRESO U17: diorama pintado de Poniente → papel por disuelve | factura que rueda desde los campos quemados hasta Arroyo con SIN PAGAR; inventario de la ruina |

3D grande total: 6,6 s (D_viaje mundo real + F_regreso diorama). Chequeo 4-dic: 10 tomas · 0 ERROR · 4 AVISO
(pieza `region` repetida en A con otro papel; D termina en 3D bajo la niebla; las dos gemelas rasantes no se ven solas).

## Animaciones nuevas (R48 / U17)
10 capas nuevas en `nucleo/atlas3d/atlas.js` (solo agregadas, bloque «_demo_atlas_poniente»): `campos_quemados_b` (el
rayado del mapa arde con frente, brasas, humo y costra de sal), `destello_b` (destello de objeto de misión dentro de la
casa), `remolino_pon_d` (remolino de polvo que recorre el mundo real), `vetas_oro_e1` (vetas que se encienden en ola por
los túneles), `chispas_e1` (fragua con chispas y luz que parpadea), `compuerta_e2` (puerta de mar en esquema que se abre
y se cierra), `sillares_calb` (muralla que se levanta sillar a sillar y borra el hollín), `exodo_calb` (sillares que se
van dando saltos y se hunden con onda), `carta_cae_f` (carta que cae y se queda a medio camino), `factura_rollo_f` (rollo
que rueda y se desenrolla con SIN PAGAR escrito a mano). Más las piezas U17 de `nucleo/mg_atlas.py` (destapa,
niebla_corte, funde) y `nucleo/atlas3d/viaje.py` (endereza, escalonar).

Riesgos que quedan (notas del crítico que no se aplicaron): mesa del cartógrafo (§4.0) sin usar; nova repetida en C;
piel del gnoll de Crestagrana en lugar de la de Zarparrío; halo del barco tapado en E2; dos explosiones seguidas E1→E2;
bandidos de Molsen solo con bandera.

## Sesiones
- 3-dic: arranque (mapas, papel, referencia, investigación y clips en paralelo); guion a 20 frases y voz; mapas ×4;
  directores de las 7 tomas. 22:14 corte por apagado de la PC → retomar con «continúa el video _demo_atlas_poniente».
- 4-dic: retomado del checkpoint; chequeo 0 ERROR; 10 tomas renderizadas por `turno.py`; arreglos de sal, hollín,
  tarjeta de VanCleef con cara y «SIN PAGAR»; ducking O(n) en `montaje.py`; MASTER 2:43,8; verificar (CER 1,3 %, el
  cañonazo de «puerta» movido); avisar; Rayo (buzón); commit. Lección para el kit: no usar `np.convolve` con núcleos de
  miles de muestras sobre audio de minutos (media móvil por `cumsum`); y medir en la mezcla FINAL qué SFX tapa una
  palabra clave antes de dar por buena la voz.
