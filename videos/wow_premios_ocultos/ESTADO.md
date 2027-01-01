# 10 PREMIOS OCULTOS de WoW Forever y dónde están — ESTADO
<!-- Máx. 60 líneas. -->
- canal: cronicas_warcraft · estreno VIE 1-ene-2027 09:00 CDMX (2027-01-01T15:00:00Z; Edson, 31-dic: «saldrá mañana»)
- estilo: secuencia_yt + Kit Atlas 3D 20-30 % → docs/estilo_secuencia_yt.md, docs/estilo_atlas3d.md
- etapa: guion, voz, tiempos (886 s), efectos, música, SFX, textos de YouTube y promesas ✔ · clips colocándose (31-dic 9:30) · tomas 3D en cuadros (Gavilán) · miniatura en Flow
- siguiente: revisor aparte de las tomas → render en turno → `fx hoja` → mezcla → chequeo → MASTER → verificar → subir programado vie 1-ene 09:00

## Sesiones
- alias: «premios ocultos», «el de warcraft» · director: hilo de Tlacuache (la app no dejó abrir sesión aparte el 29-dic: Remote Control + recordatorios activos)
- leer al empezar: canales/formula/cronicas_warcraft.md § FÓRMULA VIGENTE 29-dic + AJUSTE; videos/wow_premios_viaje/premios.md y premios_B.md § Reservas

## Decisiones del episodio
- Tema elegido por Edson (29-dic: «dale, premios ocultos»). Si no salen 10 sólidos: bajar a 8 o pasar a «objetos que NUNCA debes vender», avisándole antes.
- 14-17 min · sin Overgear (no hay campaña) · voz el Profeta (corrige «Remy Eleven»: los tres últimos del canal van con una sola voz, el Profeta, desde el 9-dic) · coordenadas de cada premio EN PLACA · corregir lo de @bbcbeat (bolsa roja: robot 59.2, 91.5; plataforma 55.3, 95.5, Tanaris).
- Vetados: los 10 de wow_premios_viaje, lo ya contado en videos/wow_*, y los de Kadrath y del alemán («No calcar» en la fórmula).
- El guion no se graba antes del jue 31-dic 09:00 (lectura de 48 h de LI6kwQJiw-I; umbrales en la fórmula).
- ≥ 3 animaciones nuevas; escenas nuevas (nada copiado de wow_premios_viaje); mejorar gancho y cierre. Atlas al inicio, nada en el último 30 %.

## En curso
- **31-dic 11:36: MASTER ✔ (15:07) y SUBIDO: MNY1NqLXvKs, programado 1-ene 09:00 CDMX (15:00Z).** Los 4 pedazos corregidos vistos en el MASTER ✔, sin tirones en las 14 tomas (`_tirones.py`), subtítulos ✔. Anuncios + mid-roll ✔ (11:41, «Adecuado»). Miniaturas por idioma (5) y A/B N·A1·A2 ✔ 11:49 (arranca sola al publicarse). Pantalla final ✔ 11:52 (Hdn0w6qBLNo + mejor opción + Suscribirse). Nada pendiente en Studio.
- **1-ene 09:15: PÚBLICO ✔** (salió 09:00:37; comprobado por API), prueba A/B «En curso…», anuncios «Activada» con mid-roll marcado. Umbral a 3 días (4-ene): ≥ 8 000 vistas hispanas y ≥ 18 MXN por mil.
- **31-dic 11:35:** imagen completa vista de punta a punta ✔ (hojas `previews/rev2/`). Corregido y rehaciéndose (`_paso4.log`): scene-053 y el arranque de scene-054 (el jugador abría su mapa y salían franjas negras, 449-455 s; originales en `bodega/_scene-05N_con_mapa.mp4`) y las dos brújulas de coordenadas largas (216-223 y 509-515 s; ancho real en `mg_ocultos.brujula`).
- **31-dic 11:20:** 14/14 tomas Atlas ✔ · paso 1 (chequeo, efectos, mezcla) ✔ 11:03 · `promesas.md` 0 FALTA · hoja de efectos mirada (177) ✔ · ◐ paso 2 (imagen, 17/21 tramos; esos 17 mirados en `previews/rev/`) · paso 3 (`final` + `verificar`) formado detrás. Sigue: mirar el MASTER entero y subirlo para el 1-ene 15:00Z.
- **31-dic 10:30:** revisor ✔ en 13 de 14 tomas (P5A espera ver su cuadro de 12,1 s). Ritmo medido: ~500 s de Atlas por hora, las 14 caben de sobra hoy. Render: 1.ª tanda (P8A P8B P7A P7B P6A P9A P10C) en curso, 2.ª (G1 P10A P10B P9B P9C P4A) formada. Letreros sobre las tomas = `capa2d.py` (62, siguen su ancla; hojas `previews/capa2d_0*.jpg` miradas), conectados en `efectos.py`; chequeo del Atlas 0 ERROR. ◐ En la fila: `fx hoja` y `mezcla` (`_fxhoja.log`). SIGUE: P5A → `_promesas.py` → `_master.sh 1`, `2`, `3` (cada uno en turno.py) → mirar entero → subir.
- **31-dic 08:20, Edson: «Yermo en paralelo con warcraft y en cuanto acaben sigues con runa».** Lectura de LI6kwQJiw-I a las 47 h: 4 492 vistas (umbral ≤ 4 500: se retiran los «15 FARMEOS del X al Y»; no cambia este video). ◐ Voz por API · ◐ subagente Gavilán en `atlas/` (sin GPU) · ◐ subagente de clips y pegatinas en `bodega/` y `pegatinas/`. La GPU es de Yermo.
- 30-dic: guion.py escrito: 81 frases, ~14,6 min, 5 personas agradecidas o corregidas, 2 críticas con burla, `yt repetidos` OK. `PLACAS` = coordenadas que van escritas en pantalla. Tooltips de los 13 objetos releídos hoy en Wowhead Forever: coinciden.
- Ojo: plataforma de la bolsa roja = al SUROESTE del robot (la fórmula decía sur). Lazo infernal: se empieza al 45, se equipa al 50.
- Tarjeta de camilichos93: la grosería va tapada.
- 30-dic: `clips.md` + `clips.json` ✔ (81 frases: 39 con lo exacto, 18 fondo de zona, 15 dudosas, 9 sin clip). Con los videos se corrigieron p1_3, p3_5 (Skonk ataca en la cata), p4_0, p5_3 (Fenwick cuelga de un árbol), p6_1 (sin «plataforma») y p8_5.
- SIN CLIP → 3D o pegatina: Aullanieblas, silbato y su lobo · mascotas y huevo · sierra lanzada · anillo y collar · pichel en uso · espada-hélice · lazo y eslabones · grabado · maza encendida · sacerdote y robot · Dawn Waker. Las tomas Atlas se eligen entre estos (p10, p7, p5, p4 primero).
- Pendiente: ver a 1080p los 467 del robot (`L2khCHrHFX0` 27-29); en `XztAXwcfKME` y `DOnqzdPPmjc` confirmar el corte.

## Animaciones nuevas (nucleo/mg_ocultos.py)
- trampilla (título de puesto) · brújula con coordenadas · enfría (uso y espera) · paso (velocidad por zona) · compras (lista de Skonk) · envío (robot de entregas) · mitad (reputación) · nota (mensajes en el suelo)

## Decisiones sin el usuario (31-dic)
- YouTube pidió «no eres un robot» y no se rodea: los huecos se llenan con tramos reales de la misma zona (`_prestados.py`, `_extras.py`) antes de repetir un clip.

## Hecho
- Investigación §R45 (29-dic) y carpeta creada.

## Falta
- [x] premios · [x] guion · [ ] voz (tras el 31-dic) · [x] plan de clips · [ ] cortar clips · [ ] Atlas (revisor §R78) · [ ] animaciones · [ ] chequeo, MASTER, subida, Studio, miniaturas A/B e idiomas

## Lista final (29-dic)
✔ `premios.md`: 10 puestos, enseñada a Edson. SIGUE: guion de 14-17 min (sin Overgear, corrección de @bbcbeat). La voz se graba solo tras leer las 48 h de `LI6kwQJiw-I` (jue 31, 09:00).

- ◐ 31-dic 09:55 · CLIPS colocados (103) y hojas 3-5 miradas ✔; p4 ya con el mapa original. Miniaturas ✔ (N principal, A1/A2 para la A/B). Tomas Atlas: Gavilán corrigiendo + revisor aparte. SIGUE: render de las tomas con ✔ → `fx hoja` → promesas → mezcla → MASTER → subir vie 1-ene 09:00.

- 31-dic 10:12 · Al subirlo: reponer en `prioridad.json` el paso de fo_misiones_crueles, tes_desaparecidos y novela_vancleef (hasta = hasta_normal).
