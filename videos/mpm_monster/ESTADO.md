# mpm_monster — «Así se FABRICA Monster Energy» (Mil por Minuto, 3.er video del canal) — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. -->
- canal: mil_por_minuto · hueco lun 30-nov-2026 15:00 CDMX (2026-11-30T21:00Z; ciclo 4 d desde Coca-Cola 26-nov)
- estilo: SECUENCIA YT + `nucleo/mg_planta.py` + ESCENAS 3D `nucleo/fabrica3d.py --producto lata` (arcilla + realista) → `canales/formula/mil_por_minuto.md` · modelo `videos/mpm_cocacola/`
- etapa: SUBIDO y PROGRAMADO lun 30-nov-2026 15:05 CDMX → https://youtu.be/bAycg9yA0n4 (private; MASTER 994.4 s, promesas 46/46 ✔)
- siguiente: medir ≈ 4-dic (impresiones/CTR contra Coca-Cola: ¿funcionó el gancho de curiosidad?) → fórmula de Mil por Minuto

## Sesiones
- alias: «el video de Monster», «el siguiente de Mil por Minuto», «mpm_monster»
- vista previa: ninguna (regla 5-nov: una sesión, directo al MASTER)
- leer al empezar: este ESTADO, `canales/formula/mil_por_minuto.md` § FÓRMULA VIGENTE (29-nov), `videos/mpm_cocacola/ESTADO.md` (cómo está armado + lecciones)
- 29-nov (1): R45 hecha (métricas 90 d + ideas --actualizar con 9 competidores fijos) → Monster elegido · `fab.py nuevo mpm_monster --yt` · kit 3D ampliado a LATAS · agentes de investigación y metraje lanzados.

- 29-nov (2): fx → MASTER → promesas → 3 clips cambiados → MASTER 2.ª → SUBIDO bAycg9yA0n4. Para retomar: «continúa el video mpm_monster».

## Decisiones (Claude, 29-nov-2026)
- Tema: Monster = señal en 2 canales de fuera (AI Factory ×1647, Fábricas del Mundo ×317) + nuestro público (hombres 25-34, MX, TV).
- Coca-Cola: 36 impresiones en 3 días, sin avisos (Studio «—») → YouTube casi no lo probó. Cambio de variable: gancho de CURIOSIDAD en título y miniatura (no la cifra), la cifra va dentro.
- Menos texto, más visual (usuario 25-nov): nada encima del 3D salvo el contador de esquina.
- 3D: `fabrica3d.py` nuevo `--producto lata` (lata negra con franja verde genérica, sin logos; la mesa sube la lata a la válvula; engargolado de la tapa; codificador láser en vez de etiquetadora) y toma nueva `embutido` (disco → copa → lata → impresa). Prueba en `tres_d/_prueba/hoja.jpg` y `hoja_emb.jpg`.

## En curso (checkpoint)
- ✔ render 2.ª pasada (17:40) tras cambiar 3 clips vistos en promesas: 053 doctor CBS → lata que se abre y se sirve; 010 Stevie Wonder → mercado de fruta Hansen's 1984; 085 foto de la menor → certificado CBS · `previews/promesas_cambios.jpg`
- ✔ subido + miniatura + .srt + programado 15:05 (15:00 chocaba 6 s con las 96 h) · publicados · BITACORA · panel
- ✔ MASTER 1.ª pasada (16:54) · citas de audio (regla 10) comprobadas · promesas_01..04 revisadas
- ✔ kit `mg_planta`: título de `cifra` medido con track y auto-achicado; `etiqueta` 96 px centrada en y=108 (acentos visibles)
- ✔ pantalla propia `_garra_666` (beat 114: ו = 6 ×3 = 18; 666 = תרס״ו) · pegatinas *_clara.png y sello_cafeina2.png
- ✔ voz + idioma_voz · tiempo/beats (133, 994.38 s) · música 9 tramos de biblioteca · SFX · 3D (general, embutido, tapadora, valvulas)
- ✔ pegatinas (29; faltan athy_planta, bobina, latas sin pintar → mapa / ícono) · `_fx_monster.py` (181 efectos, `_SIN_PLACA` lleno)
- ✔ clips: 125 por `bajar` + 5 de archivo < 720p (`_archivo.py`: Hansen's 1985, OXXO, 666) + 3 reintentos
- ✔ miniatura `salida/miniatura.jpg` («¿QUÉ HAY DENTRO?», `prompt_miniatura.md`; variante B rechazada por Flow → sin A/B)
- ✔ youtube.json con capítulos

## Lecciones
- Claves de forma en Blender se SUMAN respecto a la base: para encadenar disco → copa → lata, apagar «copa» mientras sube «lata».
- R21 con nombres propios: un nombre extranjero en su propio segmento de Whisper falla `idioma_voz` → meterlo dentro de una frase en español («uno se llama…, y el otro… se llama…»).
- Los tramos fijados a mano desde `metraje.md` fallaron en 59/133: revisar SIEMPRE las hojas de `medios` antes de `fx` (ver fórmula § Lecciones de producción).
- `mg_planta.cifra`: el título se mide con track y se achica; `cf()` del video en x=.42 y w=900 para no chocar con el contador de esquina.
- `mg_planta.etiqueta`: 96 px centrada en y=108; con 110 px el acento de la mayúscula caía en la franja.
- La trivia ya pone A/B/C: las opciones van sin «A · ».
