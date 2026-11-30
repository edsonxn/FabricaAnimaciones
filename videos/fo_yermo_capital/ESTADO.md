# Qué pasó con el Yermo Capital después de Fallout 3 — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: radio_yermo (4.º largo) · hueco mié 2-dic-2026 12:00 CDMX (18:00Z; ciclo 7 d desde el 25-nov)
- estilo: secuencia_yt (receta de Tamriel; regla de oro `videos/tes_secretos_40/`) · kit `nucleo/mg_fo.py` · voz el Profeta + filtro radio modo B (`VOZ_FX`, como `videos/fo_enemigos_ocultos/guion.py`) · OST oficial de FO3/FO4 → doc: docs/estilo_secuencia_yt.md § Radio Yermo
- etapa: SUBIDO y programado · https://youtu.be/utVlOVSpMcE · sale mié 2-dic-2026 12:00 CDMX (18:00Z) · 17:08
- siguiente: métricas a 7 días (R45: ¿pasa de ~500 vistas? → acercar el ciclo) · Shorts recortados del largo

## Sesiones («continúa el video fo_yermo_capital» retoma aquí · protocolo docs/sesiones.md)
- alias: Yermo Capital, qué pasó después de Fallout 3
- UNA sesión directo al MASTER (R03); vista previa solo si él la pide
- leer al empezar: este ESTADO.md · `canales/formula/radio_yermo.md` § «FÓRMULA VIGENTE — 30-nov» · `docs/estilo_secuencia_yt.md` § Radio Yermo · `videos/fo_enemigos_ocultos/` (mapas de la wiki, guion de ejemplo)
| # | Tramo | Estado | Nota |
|---|---|---|---|
| 1 | todo hasta MASTER subido y programado | ☑ | 30-nov, una sesión; 3 renders por los subtítulos del juego |

## Decisiones (30-nov-2026; R45 hecha el mismo día, el usuario eligió el tema entre 3)
- Tema: qué fue del Yermo Capital tras Fallout 3: Hermandad de Acero (Lyons → Maxson y la Prydwen), Proyecto Pureza y el agua, Enclave, Rivet City, Megatón, Underworld, Paradise Falls, Los Pequeños Lamplight, Superhumanos… cada uno = un capítulo con su destino (lo que dicen FO3/Broken Steel/FO4/la serie). Gancho: el remaster de FO3 anunciado en julio (solo como dato, no noticia).
- Referencia de fuera: ghoul explains «What Happened To The Capital Wasteland After Fallout 3?» ×9,2 (240 k, 38 min, https://youtu.be/OPckNn1j2rE). En español no existe.
- Duración ~18 min EN CAPÍTULOS tipo lista (el lore de 39 min de refugios retuvo 38 %; NUNCA 54 %). Variable que cambia: «qué pasó después» en vez de lista de cosas.
- Título provisional: «Qué pasó con el Yermo Capital DESPUÉS de Fallout 3» (≤ 55, revisar con R08 antes de subir).
- Comentarios (R18/R46): leer los nuevos de los 3 largos y del Short antes del guion; ninguno repetido.
- Promesas visuales, ≥ 3 animaciones nuevas (R48), mapas originales con ícono (R44), citas comprobadas en la mezcla (regla de oro 10).

## Animaciones nuevas (R48, ≥ 3) — en `nucleo/mg_fo.py`, probadas en `previews/_prueba_mg.jpg` (`_prueba_mg.py`)
- `anios`: línea de tiempo del Pip-Boy (hitos a la misma distancia, «+N AÑOS» entre ellos, hito en barra elegida)
- `antes_despues`: REGISTRO de dos columnas FO3 → FO4: lo viejo se tacha, lo nuevo se escribe y parpadea «ACTUALIZADO»
- `holocinta`: reproductor de holocinta con onda, progreso y transcripción línea a línea (lo que dice un registro del juego)

## Lecciones (30-nov)
- `CAMARA` no recorta clips → `recorte_por` en guion.py con 10 px de margen sobre las cajas del OCR (doc: `estilo_secuencia_yt.md`).
- La pegatina «behemoth» de la wiki era Harry de Fallout 1: mirar la hoja de pegatinas siempre (R32).
- La cuenta 2 de ElevenLabs da 401 (pago fallido); la voz salió con la 3.

## En curso
- 30-nov ~15:15: ◐ voz 105/105 e idioma OK (2 frases más reescritas: intro_4 sin «Elder», c11_4 sin «Moira»); 119/119 clips (agente: `_fuentes.py`; 16 rehechos tras mirar medios y el OCR); 54 beats con CAMARA que deja fuera los subtítulos del juego en inglés; fx hoja revisada (agente): pegatina c7_behemoth era Harry de FO1 → FO3; `_panel` del kit a alfa .74; ~30 posiciones/focos corregidos. Miniatura Flow v1 → `salida/miniatura.jpg` (v2 = `miniatura_b.jpg`). `promesas.md`, `escenas.md`, `_youtube.py` listos. Sonidos nombrados: 5 avisos = falsos positivos («escucha», «emisora»), salvo «Danse grita…» sin clip del grito.
- 30-nov ~15:40: ◐ voz 105/105 (964.8 s; cuenta 2 de ElevenLabs da 401 = pago fallido, siguió con la 3); `efectos.py` escrito (58 pegatinas, 4 mapas, anios/antes_despues/holocinta); `armar_musica_ost.py` con 19 secciones FO3/FO4; `_youtube.py` adaptado (título «Fallout 3: qué pasó con el Yermo Capital DESPUÉS», 48 c). Falta: clips, fx hoja, render.
- 30-nov ~15:00: investigación HECHA (`_investigacion.md`, 14 cap. + epílogo, con URL); nombres en español comprobados en la wiki ES (Elder FO3 / Maestre FO4…); `guion.py` escrito; `yt repetidos` OK; coords de 25 lugares FO3 + 15 FO4 en `mapas/_coords.json` (marcadores de la wiki); OST 39/40 bajada. VOZ lanzada.
- 30-nov: investigación de lore con agente → `_investigacion.md`; OST bajando (`_bajar_ost.py`, `_ost.log`); mapas yermo_capital/commonwealth/punto_lookout copiados de fo_enemigos_ocultos; comentarios: 0 en 10 d → sin agradecimientos ni críticas; suscripción sin cifra alta (12 subs).
- 30-nov ~16:40: ◐ MASTER 1 traía los subtítulos del juego: `CAMARA` de efectos.py solo mueve imágenes fijas, NO recorta clips → `SECUENCIA["recorte_por"]` en guion.py (54 beats). MASTER 2 verificado (desfase 0, CER 0,56 %); hoja `previews/recorte_NN.jpg` (agente): faltaba margen (nombre del que habla en FO4 a y≈400/540, barras negras de origen en 054/060/061, 075 con el subtítulo entero) → 17 recortes con +10 px de margen, `video --rehacer` de 11 tramos (`_render3.log`).
- 30-nov ~17:15: ☑ MASTER final (desfase 0, CER 0,56 %), hojas `previews/recorte*_NN.jpg` sin texto del juego; `yt subir` con miniatura y .srt → utVlOVSpMcE, programado 2-dic 18:00Z; `publicados` y BITÁCORA al día.
