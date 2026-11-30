# mpm_nescafe — «Así se fabrica el Nescafé» + el pleito de Nestlé con los cafeticultores de Chiapas (Mil por Minuto, 4.º video) — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. -->
- canal: mil_por_minuto · PÚBLICO lun 30-nov-2026 ~17:15 CDMX (el usuario: «la noticia está caliente») · Monster pasó al vie 5-dic 15:00 CDMX
- estilo: SECUENCIA YT (16:9) + `nucleo/mg_docu.py` + `nucleo/mg_planta.py` → `canales/formula/mil_por_minuto.md` · modelo `videos/mpm_monster/`
- etapa: ✔ PÚBLICO desde el lun 30-nov ~17:15 CDMX (adelantado de 21:00 con el OK del usuario) → https://youtu.be/FHz5qcEXdWY (MASTER 11:47, 620 MB)
- siguiente: medir ≈ 7-dic contra Monster/Coca-Cola/Takis → ¿«noticia caliente» se vuelve regla? (memoria experimento-noticia-viral-caliente)

## Sesiones
- alias: «el video del Nescafé», «el de Nestlé y Chiapas», «mpm_nescafe»
- 30-nov (1): el usuario mandó la captura del desmentido de Nestlé (Honduras, FALSO) → pidió Short de 60 s → cambió a video LARGO para HOY.
  Se creó como `mpm_nescafe_short` y se renombró a `mpm_nescafe` (las junctions de E: conservan el nombre viejo: no importa).
  Mismo día: MASTER, promesas ✔, subido y programado. Para retomar: «continúa el video mpm_nescafe».

## Decisiones (Claude, 30-nov-2026)
- Ángulo: el gancho es el pleito (43 pesos/kg que dicen recibir contra hasta 580 en el súper) + el comunicado FALSO de Honduras;
  el cuerpo es cómo se fabrica el soluble (la firma del canal) y el remate es el negocio con datos (conversión grano → soluble: la diferencia
  real es menor de lo que parece, pero existe). Ni villana ni heroína. ~10 min (noticia: no 16-18).
- Monster (bAycg9yA0n4) reprogramado al vie 5-dic-2026 21:00Z (R24: nunca dos el mismo día; 96 h con este).
- Sin comentarios en el canal (0 en 21 d) → sin agradecimientos ni críticas; suscripción sin cifra.
- Captura del post de Nestlé: `fuentes/post_nestle_desmentido.jpg` (900×2000, del usuario).

## En curso (checkpoint)
- ✔ investigacion.md (agente; ADVERTENCIAS al final: no decir de qué es el kilo de 43 $, ni que Nestlé paga más/menos que Londres)
- ✔ guion.py (11 escenas) · ✔ voz (Brian C, idioma OK; cuenta 2 de ElevenLabs dio 401 → cuenta 3) · ✔ metraje_fuentes.md
- ✔ tiempo + beats (101) · ✔ busquedas.json (`_escribir_busquedas.py`) · ✔ bajar 101/101
- ✔ hojas medios revisadas (agente): 46 clips reemplazados (reporteros a cámara, rótulos MILENIO, subtítulos en inglés, frascos MAXWELL en
  `4G5LcVUcWAg` = planta de otra marca → placa EQUIPO DE REFERENCIA); 2.ª revisión: 29 más (segundos comprobados) + 6 clips propios
  (`_clips_propios.py`: comunicado falso 22-23, franja de frascos de archivo 34-37) + cintillo de AhoraMx recortado (9 clips) ✔
- ✔ música: 7 tramos de biblioteca (sin Lyria) · ✔ SFX · ✔ placas de origen (`_PLACAS`, 55 clips)
- ✔ mapa acortado (41 → 29 s) · ✔ embudo separado del ticket+balanza (45 s de MG seguidos → 23 + clip + 17)
- ✔ miniatura Flow v2 CON logo de Nestlé (el usuario) · ✔ youtube.json (título 49 car.) · ✔ promesas.md (27 ✔ en `previews/promesas_01-03.jpg`)
- ✔ hoja fx revisada (agente): 17 arreglos (sellos sin «SECRETARÍA DE SALUD» → `P.sellos(pie=)` en el núcleo, acentos, pasos)
- ✔ chequeo: ancla «El primero» caía en 1938 → arreglada · ✔ fx · ✔ mezcla (−14.08 LUFS, −1.05 dBTP) · ✔ video (2079 s) · ✔ final · ✔ verificar (CER 0,14 %, desfase 0)
- ✔ kit: `mg_planta` íconos de café (grano, tostador, columna, evaporador, aspersion, frio, frasco) + pieza «frasco»/«grano»;
  `mg_docu` adaptador `fx(esc)` + R48 nuevas: 35 `ticket`, 36 `balanza`, 37 `embudo` (catalogadas en docs/estilo_mg_docu.md)
- ✔ mapa base `mapas/sur_mx.jpg` (`_mapa_base.py`) + `mapas/lugares.json` (OSM) → `mapas/xy.json`
- ✔ pegatinas (Commons, `pegatinas/creditos.md`); Morgenthaler sin foto libre → no lleva pegatina
- ✔ subido FHz5qcEXdWY (público 2026-11-30T23:12:39Z; adelantado de 21:00 CDMX), miniatura + .srt; `publicados` + BITACORA + panel (/api/v2/obra) ✔

## Animaciones nuevas (R48)
- 35 `ticket` (súper: 225 g $159 / 400 g $225 → $562 a $707 el kilo) · 36 `balanza` (×2: «tramposa» y «con el grano») · 37 `embudo` (13 kg → 2.6 kg → 1 kg)

## Lecciones
- Anclas de texto cortas («El primero») caen en otra frase («El primero de abril de 1938») → anclar con la frase completa.
- Nunca `bajar --rehacer` mientras corre `fx` (PermissionError en medios/). Segundos fraccionarios en búsquedas fallan → enteros.
- Densidad quedó baja por la prisa: MG 7,0/min (canal 9,8) y pegatinas 1,1/min (canal 2,3). En la próxima noticia caliente, reservar 1 h para MG.
- `verificar` sale con código 1 si hay frases con CER > 2 % aunque sean solo números escritos distinto («1 de abril»/«primero»): leer el log, no el código.
