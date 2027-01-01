# What Mojang HID Under Minecraft's Ancient City — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: mapped_in_blocks · sáb 2-ene-2027 8:00 CDMX (14:00Z)
- estilo: secuencia_yt (gameplay de YouTube por beat + apoyos + 3 MG + Overgear) → doc: docs/estilo_secuencia_yt.md
- etapa: ✔ SUBIDO y PROGRAMADO https://youtu.be/Dcy4LaQz3fY · sáb 2-ene-2027 8:00 CDMX · pista propia en español ✔ · miniaturas es y es-US ✔ · prueba A/B de 3 ✔ · pantalla final (Herobrine + suscribirse desde 10:18) ✔ · tomas 3D y clips ✔
- siguiente: miniatura `salida/miniatura_sintexto.jpg` en los otros 19 idiomas (baja prioridad) → `fab.py yt miniatura_idioma Dcy4LaQz3fY`; sáb 2-ene comprobar que salió público y que la A/B dice «En curso»; medir a 48 h


## Sesiones (plan de tramos · «continúa el video <alias>» retoma aquí · protocolo docs/sesiones.md)
- alias: <frases con las que el usuario nombra este video>
- vista previa: <¿ver el principio antes de seguir? p. ej. «tras el min 1», «cada tramo», «solo al final»; render: `python fab.py <v> video --hasta <s>`>
- leer al empezar: <archivos además de este ESTADO.md: guía del kit, plan de tomas…>
| # | Tramo | Estado | Nota |
|---|---|---|---|
| 1 | <guion, voz, tiempo + kit + escenas …> | ⏳ siguiente | <plan propuesto al usuario y elegido por él> |
| 2 | <cierre: sfx → mezcla → render → final → verificar → miniatura → youtube.json> | pendiente | |

## Decisiones del episodio (preguntadas al usuario al empezar)
- duración total: · puestos de la lista: · vía de Overgear (M+/raids/PvP/leveling):
- Runa/Tamriel: campaña de suscripción en el guion (cifra real, meta, ~75 %): docs/estilo_secuencia_yt.md § CAMPAÑA
- REGLA DE ORO: leer docs/estilo_secuencia_yt.md § REGLA DE ORO antes de `efectos.py` (todas las capas suman); `fab.py <v> chequeo` antes de renderizar

## En curso (checkpoint por si la cuenta se agota: docs/sesiones.md §6; bórralo al cerrar el tramo)
- (qué estás haciendo · archivos que tocas · qué falta · comando largo lanzado y hora)

## Hecho
- (guion, voz, beats, busquedas, clips bajados, armado... con cifras)

## Falta
- [ ] ...

## Cómo retomar (comandos)
```
python fab.py estado <video>
python fab.py <video> bajar           baja lo que falte (rehacer: bajar 12,15 --rehacer | --q "otra búsqueda")
python fab.py <video> medios          hojas previews/medios_NN.jpg (MÍRALAS)
```

## Archivos clave
- `guion.py`, `beats.json`, `busquedas.json`, `fuentes.json` (de dónde sale cada clip), `medios/`, `salida/creditos.txt`

## Lecciones de este video (solo lo no obvio)
- ...

## Cierre (regla del 12-oct-2026)
- [ ] subido y PROGRAMADO en el hueco del canal sin preguntar (regla 20-oct), miniatura y registrado (`canales/<alias>.json`, BITACORA)
- [ ] HALLAZGOS y mejoras documentados en el manual/estilo (ver CLAUDE.md «CIERRE DE VIDEO»)

## Decisiones sin el usuario
- 31-dic: tema = la Ciudad Antigua y su cuarto secreto (relevo de la investigación R45; la lista de objetos solo tenía 1 puesto firme de 9). Meta: sáb 2-ene 8:00 CDMX (14:00Z).
- 31-dic: un solo comentario usado (Keraun); el de peaceboyjohn queda fuera, no venía al caso.

## En curso
- ◐ guion EN escrito y cotejado (95 frases, ~11 min) → voz Alex → seleccionar/idioma/tiempo → tomas vóxel con los planos reales (≥ 50 %) ∥ clips ∥ efectos (≥ 3 nuevos) ∥ miniaturas ∥ pista en español

## Animaciones nuevas (R48), en `nucleo/mg_mc_ciudad.py` (31-dic, hoja `previews_mg.jpg`, sin textos cortados)
- `dial` (llave_0-1) · `horno` con la resta 8-7=1 (llave_3-5) · `archivos` con los planos reales (casas_1-2) · `perdida` (marco_6-7) · `notas` (portal_2) · `codigo` (nombre_2-4).
- `doblaje_es/textos_es.json` ✔ 95 frases (se edita en `_textos.py`). Voz ES ✔ grabada (95, `doblaje_es/voz/crudo`). Falta ajustar a `huecos.txt` cuando haya tiempos.
- Clips: `_tramos.txt` (7 videos) baja solo después de los de Tamriel (`_bodega.log`).
- SIGUE: voz revisada (`_sel.log`) → `efectos.py` → clips → promesas → mezcla → chequeo → MASTER el vie 1-ene.

- [x] 31-dic 20:04 montadas T6 y T11 (`_hoja_tomas.py` → `previews/tomas_1.jpg`); la receta de la nevera pasó a letrero porque la toma ya enseña la comida. Las demás entran solas al aparecer en `atlas/final/_lista.json`.

- [x] 31-dic 20:15 tomas T2, T12 y T15 vistas con mis letreros (5 de 14 montadas, 143 s). Fuera «contador 200» (repetía la toma) y el libro de The Rift (tapaba a los illagers hablando por señas) → «rotulo señas».

- 31-dic 21:09: plan de clips escrito (_plan_clips.py: cBCG… + capturas de la wiki con _fotos.py + 6 s del warden de mc_mobs_secretos y 8 s de Herobrine); fotos reales de Dungeons II y el Sift sobre T13 (_WIKI en efectos.py). Falta: mirar previews/clips_*.jpg y `asignar_clips.py colocar`; mansión (ErfOdkeC--0) y warden real (Z07oNUv9-Bk) en la fila de descargas.

- 31-dic 21:13: las 14 tomas 3D dibujadas y miradas con letreros; clips de los huecos mirados en previews/clips_01-03.jpg (colocándose). Mezcla y hoja de efectos formadas en la fila (_mezcla.log). Miniatura Atlas pedida al agente de Flow. Sigue: promesas, _youtube.py, chequeo, MASTER, mezcla ES, subir.

- 31-dic 21:19: 74/74 beats con clip, promesas miradas ✔ (previews/prom_a.jpg, prom_b.jpg); youtube.json rehecho con 3 miniaturas A/B (atlas_a «LOOK BELOW»). Falta imagen de la mansión (413,6-419,4). En la fila: fx -> mezcla -> niveles -> hoja (_mezcla.log). Sigue: chequeo, MASTER, mezcla ES, subir.

- 31-dic 21:25: 48 sonidos 3D tapaban la voz: bajados con _bajas.json (factor por sonido) y a mano sensor/ocho_notas/portal_abre; las demo_* SÍ se oyen (fx_voz.wav, -14 a -20 dB en final). Mezcla nueva + chequeo en la fila (_mezcla2.log); hoja fx en _hojafx.log.

- 31-dic 21:30: hoja fx (previews/fx_01-04.jpg) mirada ✔; «SOUND KILLS YOU» (474 s) bajado a y=.5 porque chocaba con RECREATION.

- 31-dic 21:38: **MASTER EN LA FILA** (`_master.log`: fx → mezcla → video en paralelo n=4 → final → verificar → voz ES). Si se cortó por la suspensión, volver a formar lo que falte.
- Cuota Atlas 74 % ✔ (faltaba copiar `atlas/final/_lista.json` a `atlas/tomas/`). Textos en 21 idiomas: `idiomas_extra.py` + `_youtube.py`; 19 usan `salida/miniatura_sintexto.jpg` (la hace el agente de miniaturas). Decisión: sin foto de la woodland mansion si no baja (el nombre ya sale en pantalla); `Z07oNUv9-Bk` descartado (casi negro, subtítulos).
- [x] 31-dic 21:45 8 clips del cuarto secreto cambiados por jE67im87Xa0 (claros, mirados en previews/nuevos.jpg); 74/74. Falta previews/citas_audio.mp3, se saca del MASTER.
- [x] 31-dic 22:07 MASTER ✔ 636,4 s revisado (hojas m_0..3, sin negros/congelados/franjas, «SOUND KILLS YOU» ya no se encima, sonido final tras «don't run» −9 a −17 dB, previews/citas_audio.mp3) y pista ES ✔ salida/mc_ancient_audio_es.m4a. Subiendo privado → 2027-01-02T14:00Z (_subir.log). Falta en Studio: pista ES, miniaturas de idiomas, A/B, pantalla final a Herobrine 1QC6hfh2y0s; registrar y commit.
- ✔ 1-ene 09:33 · Studio > Idiomas: «Español» = nuestra voz, «Publicada»; el doblaje automático «Español (Estados Unidos)» retirado (queda en «Borrador»), comprobado al recargar. Regla: RGC §R90 (1-ene).
