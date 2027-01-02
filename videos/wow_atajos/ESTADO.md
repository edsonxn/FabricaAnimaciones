# 12 ATAJOS de WoW Forever que te ahorran HORAS — ESTADO
- canal: cronicas_warcraft · meta: lun 4-ene-2027 09:00 (15:00Z), tope mar 5 CDMX
- estilo: secuencia_yt → docs/estilo_secuencia_yt.md (regla de oro)
- etapa: voz grabándose (31-dic ~16:20)
- siguiente: revisar la voz; pedir tomas Atlas (12, 10, 9, 8 y adelanto del 1) y clips con §3 del expediente

## Fuentes y tema
- canales/formula/_expedientes/wow_4ene.md (fichas es-MX + notas de Blizzard del 18-dic). Molde: videos/wow_premios_ocultos/.

## Decisiones sin el usuario (§R79)
- Tema: viaje/atajos; son ATAJOS, no «secretos»; nunca minutos exactos ahorrados ni «la Horda está a salvo en Dalaran».
- Sin Overgear (no hay campaña). Atlas 20-30 %, cargado al inicio, nada en el último 30 %.
- Sin clip: n.º 2 (fantasma), n.º 3 (abalorios) y paso del n.º 10 → modelo 3D/ficha/toma Atlas.
- Comentarios: 5 (3 gracias, 2 respuestas con ironía); los del estreno del 1-ene no entran por tiempo.
- Coordenadas solo en PLACAS.

## En curso
- ✔ **[1-ene 18:30] VERSIÓN FINAL PROGRAMADA: `https://youtu.be/MiFDg2aHIl4`, lun 4-ene 9:00 (comprobado por API).** Miniaturas en 5 idiomas, pista EN nuestra (procesando), anuncios + mid-roll, pantalla final (premios ocultos + mejor opción) y prueba A/B. `8nOXGqlcuXI` y `7dxNNa8Tuds` privadas, sin fecha, sin borrar. Falta: ver la pista EN en «Publicados» y quitar la automática en inglés si sale.
- **1-ene 18:10 · MASTER NUEVO ✔ (18:05) revisado entero** (Franclorn 6:06-6:16, orillas, repetidos [], fotos 4,9 %, recortes 14,1 %). ◐ SUBIENDO privado sin fecha (`_subir3.log`). Sigue: Studio completo → quitar fecha a `8nOXGqlcuXI` → dar 2027-01-04T15:00:00Z a la nueva → registro y commit.
- **1-ene 17:46 · FRANCLORN PUESTO:** p6_1 abre con el enano fantasma sobre su tumba (T9yfN-4dIo8 93,9 a media velocidad, `LENTO` en `_plan_clips.py`), a la izquierda de su tarjeta. Medido: repetidos 0, fotos 4,93 %, recortes 14,1 %. En la fila: `_reh2.log` (orillas) y detrás `_final.log` (364-379 y 474-484 + final + verificar). Luego: hojas, `nucleo/creditos.py`, subir privado sin fecha, Studio, relevo de 8nOXGqlcuXI, registrar, commit.
- **1-ene 17:30 · CAUSA de «ese clip se repite un montón»:** era el RELLENO que va debajo de las tomas 3D; se asomaba ~0,5 s antes de las 15 tomas y en el primer cuadro. `asignar_clips.py orillas` recorta la cola/cabeza del clip vecino (`bodega/_orillas/`, `reparto` las pone solas; correrlo tras `cortar` y antes de `colocar`). En marcha: `colocar` + `rehacer_tramos` de las orillas (`_col.log`, `_reh2.log`). Luego Franclorn (p6_1) y en el MISMO redibujo los tramos 474-484 y 365-378, `final`, `verificar`.
- **1-ene 16:18:** `colocar` ✔ (91/91; candado de repetidos 0 faltas; fotos 4,98 %, recortes 13,4 %). Rehaciendo 288 s en turno (`_reh.log`). Falta Franclorn en p6_1 → después `rehacer_tramos wow_atajos 365-378`, `final`, `verificar`.
- **1-ene 16:10 · Edson: «ese clip en el de atajos se repite un montón de veces» y «el clip de atrás debería mostrar al enano fantasma» (6:12).** pRgsxe7eRrg (Loch Modan) salía 26 planos / 61 s en 8 momentos → FUERA en `_plan_clips.py` (bloque 16:10; respaldo `_plan_clips.bak_rep.py`); entran Mulgore, barco de Ventormenta y banco (`L:<video>/scene-NNN` ya cae en X:\BancoClips). `python _rep.py` = repetidos a la vista en todo el video. Franclorn: bajándose con el descargador de Gideon (`../er_gideon_atrocidades/_tramos.txt`, 4 primeras líneas) → copiar a `bodega/_crudo` y ponerlo de 1.er plano en p6_1. Luego `colocar` → `rehacer_tramos` (turno) → `final` → `verificar` → subir nueva, quitar fecha a 8nOXGqlcuXI y dársela (2027-01-04T15:00Z).
- ✔ **[1-ene 15:35] REPARADO Y PROGRAMADO: `https://youtu.be/8nOXGqlcuXI`, lun 4-ene 9:00.** Miniaturas en 5 idiomas, pista EN nuestra (procesando), anuncios + mid-roll, pantalla final y prueba A/B, todo comprobado. La vieja `7dxNNa8Tuds` quedó privada, sin fecha y sin borrar. Falta: ver la pista EN en «Publicados» y quitar la automática en inglés si sale (al subir y ya público).
- **1-ene 13:28:** clips nuevos COLOCADOS ✔ 91/91 (fotos 4,98 %, recortes 12,9 %), créditos al día con `nucleo/creditos.py`, promesas miradas ✔ (6 hojas). En la fila: chequeo → MASTER → final → verificar (`_master3.log`). Sigue: citas, subir NUEVO con `--publicar 2027-01-04T15:00:00Z`, Studio completo, quitar fecha a `7dxNNa8Tuds` (privada, sin borrar).
- ◐ (1-ene 13:00) hojas de clips 01-05 miradas; tercera vuelta del plan escrita con Tanaris, Vista Eterna y Claros del Río ya bajados. CORTANDO (`_cortar.log`); luego `seco` → `colocar` → hojas → `mide_nitidez` → MASTER.
- **1-ene 12:50 ◐ plan de clips al 90 %:** `_plan_clips.py` tiene al final dos bloques nuevos (§R92); `_nitidez_plan.py` mide sin colocar: fotos 9,9 %, recortes 12,9 %. Faltan por bajar PI (p11), V_vp (p3 Tanaris), behX (p8_0), wvmr (p10), t5uj (p3): YouTube respondió «not a bot» a las 12:34 y el bajador reintenta solo. Al tenerlos: reasignar p11_0/1, p10_0/2/4, p8_0, p3_1-p3_4 → `cortar` → `seco` → `colocar`.
- ★ **Encargo completo y quién lo lleva: `REPARACION.md` (leerlo primero).**
- **(1-ene 12:25) REHACIENDO LOS CLIPS (§R92; Edson: «reparemos esas partes»).** La versión `7dxNNa8Tuds` (subida, privada, programada lun 4 9:00, Studio completo) tenía 39 % de fotos y 55 % de recortes. Hecho: respaldo en `_antes_nitidez/` y `salida/_v1/`; `CAJA` y recortes a mano quitados (cuadro completo con HUD). ◐ `_bodega.py` bajando los clips reales con el yt-dlp nuevo. Sigue: mirar hojas → cambiar los FOTO_* por cortes reales → `cortar`, `seco`, `colocar` → `candados_entrega.mide_nitidez` (fotos ≤ 5 %, recortes ≤ 25 %) → MASTER → subir NUEVO → miniaturas, pista EN (`salida/audio_en_subir.m4a` sirve, mismos tiempos), A/B, anuncios, pantalla final → quitar la fecha a la vieja (privada, SIN borrar). Si no alcanza: mar 5-ene.
- (1-ene 11:34) Clips 91/91 (capturas de Wowpedia con `_fotos.py` y `_wiki_fotos.py` donde YouTube no soltó), `chequeo` OK, Atlas 22 %, sonidos de tomas topados (`atlas/sfx_niveles.json`), mezcla -14,3 LUFS. MASTER dibujándose desde 11:27 (`_master.log`). Siguiente: hojas del MASTER → pista EN → subir y programar lun 4-ene 9:00 → Studio.
- (1-ene 10:42) Clips: p1 y p4 YA repartidos y mirados (EYNfcDPzp44 y 4LlbemDSS7Y); quedan 22 frases esperando descarga. Encuadre de EYN cerrado para sacar la barra (volver a `cortar`). Siguiente: conforme baje cada video → hoja → `_plan_clips.py` → `cortar`/`hoja`/`colocar`.
- (1-ene 10:10) cod_armas ya no necesita bajadas: `_tramos.txt` de allá se vació (copia `_tramos_guardados_1ene.txt`) y la bodega pasa a ESTE video; orden nuevo por frases que cubre cada video. Respaldo si YouTube no suelta: clips de Roca Negra y Cuna del Invierno en `X:/FabricaAnimaciones/videos/wow_bandas_9dic/medios` (hojas `previews/bandas_1..3.jpg`; BRD = 008-014, 063, 104-115, 124-147; nieve = 019-022, 026, 038, 042, 043, 195).
- voz lanzada en segundo plano → `_voz.log`; luego en turno `seleccionar` + `idioma_voz` y `tiempo`

## Falta
- [ ] seleccionar, idioma_voz, tiempo  - [ ] beats y clips (YouTube bloquea a ratos: no insistir)  - [ ] ≥ 3 animaciones nuevas y efectos
- [ ] promesas.md  - [ ] música OST  - [ ] mezcla, chequeo, MASTER  - [ ] miniaturas + idiomas + A/B  - [ ] subir, anuncios, pantalla final

✔ (31-dic 16:50) EFECTOS: `efectos.py` (110) + `fx_comun.py`, mirados uno por uno con `_hoja_suelta.py i/n [filtro]`. Comentario de vanfors: la tarjeta salía cortada (letras rusas más anchas) → arreglado en `nucleo/comentarios.py`.
## Animaciones nuevas
9 en `nucleo/mg_atajos.py`: poste (título) · tachado (camino largo contra atajo) · giro (barco de un sentido) · cruce (cuatro zonas) · salas (mazmorra desde arriba) · cadena (pasos) · cargas · muelles (la isla pasillo) · tarifa.
◐ VOZ: p3_1 reescrita (sonaba a inglés) y p9_2 con segunda toma; `_sel2.log` = selección, idioma, tiempos y beats en la fila.
- siguiente: tiempos → `python efectos.py` (que no falte ancla) → música OST → clips (`_bodega.log`) → tomas 3D → promesas → chequeo → MASTER.
- [x] TEXTOS: `_youtube.py` → `youtube.json` en 6 idiomas (nombres oficiales comprobados en Wowhead; correrlo tras clips y tras el render) · MÚSICA: `audio/wow/` con 12 temas y `musica_wow.py` listos (falta correr `fab.py wow_atajos musica` + `mezcla` con tiempos)
- MINIATURAS ✔ (31-dic, Flow Nano Banana 3, 0 puntos; sin subir): `salida/miniatura.jpg` «12 ATAJOS» (Nogg corre por el atajo dorado) + `_en/_pt/_ar/_id/_ru` · A/B `miniatura_ing/atlas_a.jpg` «CRUZA CAMINANDO» (Zephras con un barco volador en cada muelle) y `atlas_b.jpg` «SOLO SI MUERES» (Franclorn con la Llave de Forjatiniebla) · logo real pegado después · hoja `previews/miniaturas.jpg` · ingredientes `miniatura_ing/subir/` · proyecto https://flow.google.com/project/175ef823-c1e6-473a-ba01-0ea02267fd2f
- [31-dic 17:01] TIEMPOS ✔ 781,9 s (91 beats, NO recorrer `beats`) · efectos con tiempos reales: 95, ninguna ancla perdida · `audio/musica.wav` ✔ · 8 miniaturas ✔ · falta: clips, tomas Atlas, promesas, mezcla, chequeo, MASTER
- [31-dic 17:55] ◐ CLIPS con material propio nunca visto: 74 frases = 21 con clip (14 completas, 7 cortas) + 13 tapadas por el Atlas + 37 «POR MIRAR» (esperan `_tramos.txt`) + 3 sin plan (p3_1, p3_3, p3_4: pegatinas). 22 de 91 beats ya en `medios/` (`previews/medios_colocados.jpg`). Al bajar algo: `_hoja.py <id>` → cortes en `_plan_clips.py` → `asignar_clips.py cortar` → `hoja` → `colocar` (en carril_cpu; NO `beats` ni `bajar`). Si una toma del Atlas se mueve o se cae: cambiar `TAPA` y volver a `colocar`, porque debajo solo hay relleno.
- Pista en inglés (§R90): textos y voz ✔ (31-dic; `doblaje_en/`, 74 frases, 1 acelerada, 0 «NO CABE», 2 024 créditos); falta mezclar tras la mezcla original y subirla en Studio. Si cambian los tiempos: repetir `ajustar`. La descripción en-US aún dice «Narrated in Spanish».

- ⏳ 31-dic 19:33: pista en inglés SIN comprobar con Whisper (la revisión de idioma de `doblaje_en/` salió de la fila para dejar pasar a Minecraft). Volver a formarla en turno cuando salgan los cuadros de mc_ancient_city; después, mezclar la pista.
- 31-dic (Tlacuache): 10 de 17 tomas 3D montadas con sus letreros (`capa2d.py`, CAPA por toma, tiempos de `atlas/tomas/_eventos2d.json`); revisadas con `_hoja_tomas.py` (72 cuadros). Los letreros de G1, P12A, P11A, P10C, P8B, P6A y P5A ya están escritos y entran solos al dibujarse; mirarlos entonces.

- 31-dic 21:25: 17/17 tomas Atlas dibujadas; P12A y P10C miradas con letreros ✔. G1 y P8C se redibujan (personaje que brota): mirarlas al salir con _hoja_una.py.
- [x] 31-dic 21:50 17 de 17 tomas 3D cerradas; G1 y P8C nuevas miradas con letreros ✔ (Kalimdor/Reinos del Este ahora salen antes de las nubes). Faltan clips.
- [x] 31-dic 22:10 voz EN revisada con Whisper ✔ (74 frases, 0 alarmas). Falta mezclarla tras la mezcla original.
