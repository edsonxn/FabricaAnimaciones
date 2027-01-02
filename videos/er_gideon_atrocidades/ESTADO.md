# 5 atrocidades de GIDEON en las que fuiste su ESPÍA — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: runa_caida · meta: mar 5-ene-2027 12:00 CDMX (2027-01-05T18:00Z)
- estilo: secuencia_yt + Kit Atlas 3D 20-30 % → docs/estilo_secuencia_yt.md § Runa · docs/estilo_atlas3d.md · molde: videos/er_fia_atrocidades/
- etapa: voz ✔ (80/80, idioma OK) · tiempos ✔ 1017 s · 5 animaciones nuevas ✔ · 118 efectos ✔ · música OST ✔ · faltan clips, tomas 3D, mezcla y MASTER
- siguiente: bajar clips cuando YouTube deje (sin cookies) → `asignar_clips.py`; con Tamriel fuera de la fila, tomas del Atlas (probar primero T5); después promesas, mezcla, chequeo y MASTER

## Sesiones (protocolo docs/sesiones.md)
- alias: «el de Gideon», «er_gideon_atrocidades»
- leer al empezar: este archivo · dossier.md · atlas/PLAN_ATLAS.md · canales/formula/runa_caida.md

## En curso
- ◐ **1-ene 22:45 · SUBIDO en privado = `1JQwhqwVeww`** (MASTER con las citas oyéndose, −14,6 dB contra −17,1 de la voz; candados ✔). Miniaturas de los 5 idiomas ✔ 22:57. En curso en Studio (tab-14): pista EN (a las 22:54 no la aceptó: «aún se está procesando», reintentar) (`salida/audio_en_subir.m4a`), A/B (B y C), anuncios + mid-roll + cuestionario, pantalla final → `yt publicar runa_caida 1JQwhqwVeww private --programar 2027-01-05T18:00:00Z`.
- ◐ **1-ene 22:32 · MASTER revisado a ojo ✔ (105 cuadros, 10 orillas).** La cita de Gideon (928,4-934,9) y la del gancho (6,95-12,5) NO sonaban: `video_paralelo` no hace `audio/ambiente.wav`. Arreglado en `nucleo/mezcla.py` (lo rehace sola) y `doblaje.py` (lo copia); música agachada en las dos citas; parecido con la grabación del juego 0,99. En curso: `_cierre.sh` (final + citas, en la fila) y `_ingles.sh`. Sigue: candados → subir privada → Studio → programar 5-ene 12:00.
- ◐ **1-ene 21:23 · hoja de efectos ✔ (0 encimes) y chequeo ✔.** Cambiados 9 planos que se veían repetidos (capullo desde arriba, Nepheli sentada) y el medio segundo negro de la escena 75; fotos 3,6 %, recortes 2,3 %. **MASTER en la fila** (`_master.log`: video → final → verificar → citas → mezcla EN). Sigue: mirar hoja de orillas, oír «Miquéla», subir privada, Studio, programar 2027-01-05T18:00Z.
- ◐ **1-ene 21:00 · EFECTOS + MEZCLA ✔ (−14,4 LUFS; voz 13,4 dB arriba), créditos ✔, `control_calidad.md` ✔.** En la fila: `fx hoja` + `chequeo` (`_hojachq.log`). Sigue: mirar la hoja → `video_paralelo --n 4` + `final` + `verificar` → `_citas.py` (en turno) → voz EN `mezclar` → subir y Studio.
- **1-ene 19:05 · TODOS LOS CLIPS PUESTOS ✔** p1_5 = Lusat, Sellen, su bola de cabezas (captura 2,9 s), un Sinluz y Gideon, del banco (YouTube cerró). 135 de 135, repetidos [], fotos 2,3 %, recortes 2,3 %, voz del juego puesta. Corriendo: `_promesas.py` (carril) y `fx --sin-montaje` + `mezcla` RETIRADOS de la fila 19:05 para no estorbar las pruebas del concurso: formarlos en cuanto acaben. **Promesas 01-07 MIRADAS ✔ 19:15** (Miquella de la expansión puesto en scene-128; fotos 2,7 %). Sigue: fx+mezcla → `_nivel_fx.py` → control_calidad → créditos → chequeo → MASTER.
- **1-ene 18:16 · ORILLAS DE TOMAS ✔** (`asignar_clips.py orillas`, traído de wow_atajos): FOTO_mesa ya no asoma en ninguna entrada/salida (`previews/orillas_b.jpg`). Orden tras cambiar el plan: `cortar` → `orillas` → `seco` → `colocar` → `_voz_juego.py`. Repetidos [] · fotos 2,0 % · recortes 1,8 %.
- **1-ene 18:02 · VOZ DEL JUEGO MONTADA ✔** en scene-001/002/124 (`_voz_juego.py`; `ambiente_por` .9): en 928,4 «…safer to destroy it» y 931,8-934,9 «Miquella is the one thing…», antes de que vuelva la voz (936,6). Repetir `_voz_juego.py` tras CADA `colocar`. Recortadas las barras negras de 0P6s22aqOnc (`CAJA`). Falta: p1_5 (Lusat/Sellen) y oír las citas en la mezcla final.
- **1-ene 17:47:** Malenia ya sale en movimiento (S7_XlGFe7ZE) en p2_3 y p2_4, sin su foto. Colocado y medido: tramos repetidos 0, fotos 2,6 %, recortes 1,8 %. Único hueco: p1_5 (Haspi/Lusat/Sellen, 12,9 s), espera qrHVvsFSNJo, MlJ1ZRr-8hI, cBjnddYuLwA. Antes de chequeo: anotar «clips repetidos revisados ✔» (Gideon es el tema).
- **1-ene 17:46:** p1b_2 = `0P6s22aqOnc`: «But perhaps it would be safer to destroy it» con subtítulo de 49,2 a 52,6 s. Plan nuevo (bloque «17:50» de `_plan_clips.py`), colocado (`_col.log`). Solo queda repetido p1_5 (Haspi/Lusat/Sellen, 12,9 s) y p4b_1 0,4. Falta su audio `bodega/_voz/0P6s22aqOnc.m4a` (en espera de que YouTube suelte), luego afinar inicio, `SRC['scene-124']` y correr `_voz_juego.py`.
- **1-ene 16:18:** tramos repetidos cambiados en `_plan_clips.py` (bloque 16:15) y recortados; FALTA `colocar`. p1b_2 («Escúchalo», scene-124): la frase «safer to destroy it» NO sale en OKtLcC76vDo, _RnAiV_mGZ4 ni QiBbpaIssO0 778-916 (subtítulos mirados) → pedidos `0P6s22aqOnc 40-183` y `MEPEggPCmZ0 0-66`; si tampoco, regrabar p1b_2 sin «Escúchalo» y mostrarla como texto citado.
- **1-ene 16:08 · hojas de promesas 01-07 miradas:** bien, salvo SIN CLIP en scene-112, 113 (Radahn/Rykard/capullo, los tapa en parte la animación), 117 y 118 (Haspi · Lusat · Sellen) y 124 (voz de Gideon). Foto de Malenia en 10:15-10:27 y de Ensha en 8:57. Repetidos a la vista (§R95, `python nucleo/candados_entrega.py er_gideon_atrocidades`): GUjC 33-35, eBgw 27-30, SaDO 214-217 y 232-234, Huip 2327-2330 → cambiar segundos. QiBb en 14 momentos = Gideon en su despacho, es el tema.
- ◐ [1-ene 15:42] `_promesas.py` escrito (80 promesas). Corriendo `colocar` + `_promesas.py` en el carril (`_prom.log`) para ver ya qué falla; se repite cuando entren los clips pendientes.
- ◐ [1-ene 15:37] Plan con hechizos robados (Rykard, Malenia), armadura de Gideon, Melina en llamas y lago de sangre: fotos 4.4 %, repite ~7 s. Cortado ✔. Falta que bajen Ensha, Malenia, Radahn, Sellen/Lusat y `OKtLcC76vDo` (voz de p1b_2); YouTube pidió pausa 15:33, el descargador sigue solo. Luego `colocar` → voz del juego → promesas → fx + mezcla.
- ◐ [1-ene 15:10] Llegaron `rTz4PyJYphw` (capital en ceniza y pelea con Gideon) y `j2pqoZYSy7E` (Seluvis y el frasco): en el plan, FOTOS 4.4 % (cumple). Cortando (`_cortar3.log`). Provisional: p2_5 repite los Dos Dedos de p2_2 hasta que baje `Pu8C0kStHvk`. Sigue faltando Malenia, Radahn, Ensha, Sellen/Lusat y `OKtLcC76vDo`.
- ◐ [1-ene 14:44] LLEGÓ `QiBbpaIssO0` 1080p (todas las charlas de Gideon) y `Huip3TdEOdU`: acomodados al final de `_plan_clips.py` (cada frase con la charla donde él lo dice). Faltan de `_bodega`: Malenia, Radahn, Godrick, Ensha, Ctr0r/qMPd4 (Gideon en la ceniza), Lusat/Sellen, y **OKtLcC76vDo = la línea «safer to destroy it» de p1b_2 (sin ella no hay remate; _RnAiV_mGZ4 NO la trae)**. Los crudos vienen SIN audio: al acabar la descarga, `yt-dlp -f ba` de QiBb y OKtL a `bodega/_voz/<id>.m4a` y `_voz_juego.py` tras `colocar`; poner `ambiente_por` .9 en scene-001/002/124.
- ◐ (1-ene 14:36) PLAN B retirado (§R92): fotos del plan 16 % → 6,9 % (tope 5 %) con clips del banco (ZAH_, RNL_, BAN_, `_banco_ids.json`). Cortando y ensayando (`_cortar.log`). Faltan clips de Malenia (p2_3/p2_4), Radahn (p1_2), Godrick (p2_2/p4_1), Ensha (p3c_0) y Nepheli (p4_1): ya están primero en `_tramos.txt`; sin mirar `U-IMQVYeI8s@8-195` y `SaDOaZn0OQ0@166-294`. Si no alcanza, se recorre la fecha: nada de fotos de relleno.
- (01-Jan 11:44) PLAN B escrito: `FOTOS` al final de `_plan_clips.py` cubre 30 frases con capturas oficiales en movimiento (`_fotos.py`, 85 tomas); gana el clip real en cuanto una frase del PLAN deje de estar «POR MIRAR». SIN plan B a propósito: las de Gideon y Nepheli hablando (intro_0, introb_0, p4_2-4, p4b_0, p4b_2-5, p3b_*, p3c_1-3, p2_1, p2_7, p2b_3, p2c_0, p2c_2, cierre_*, p1_3, p1_5, p1b_*, p1c_0-1, p1c_6): necesitan video. Cortes en `_cortar.log`.
- Hojas `fia_01-06` MIRADAS: del video de Fia solo sirven `L:er_fia_atrocidades/scene-058` (la mesa, 0-4 s), `060` y `066` (pasillos de la Mesa Redonda), `106` (Árbol Áureo) y `120` (pelea con Parches, cierre_0); lo demás es de Fia.
- (1-ene 11:34) YouTube sigue rechazando `QiBbpaIssO0` (la voz de Gideon): `_bodega.py` corre en segundo plano e insiste cada 16 min. RESPALDO listo: 44 capturas oficiales en `pantallas/` (`_wiki_fotos.py`; incluye el DESPACHO VACÍO de p5b_3) → `_fotos.py` = ~70 clips FOTO_* en `bodega/_crudo/`; hojas `previews/fia_*.jpg` = clips limpios de er_fia reutilizables (`L:er_fia_atrocidades/scene-NNN`).
- (1-ene 11:34) Sonidos de las tomas topados por dB propios (`_sfx_niveles.py` → `_vol_toma` en `efectos.py`; respaldo `efectos.bak1ene.py`); tras la mezcla correr `_nivel_fx.py`.
- (1-ene 08:56) `asignar_clips.py` ya es el de cod_armas (corta desde `bodega/_crudo`); plan en `_plan_clips.py` con TAPA de las tomas y todo «POR MIRAR»; el viejo quedo en `asignar_clips_viejo.py` y `plan_frases_31dic.json`. Siguiente: al bajar, mirar hojas y poner cortes.
- [31-dic 15:00] Voz, tiempos, efectos y música CERRADOS; no hay procesos corriendo. `beats.json` ya lleva los cortes de `_cortes.py`: NO volver a correr `beats` ni `_cortes.py`.

## Decisiones sin el usuario (§R79)
- 31-dic · Voz: UNA pasada, 2 803 créditos (cuenta 4: 51 888 → ~49 088). No regrabar todo; solo la frase que falle.
- 31-dic · DURACIÓN: sale en ~16:45 (929 s de voz + pausas), no en los 19-20 min que anota `guion.py`. No se rellenó: no se tocan los datos. Que lo decida el hilo director.
- 31-dic · Tres videos sugeridos son de canales vetados y NO se usan: nVLhjB2o-ps (Jason's), UlCFIxbBR6g (Stelazios), 2EFRSPIDjTQ (Shirrako). Sustitutos en `plan_clips.py`.
- 31-dic · El capullo va en el GANCHO del Atlas: el N.º 1 cae en el último 30 %, donde §R64 no deja Atlas.
- 31-dic · Tarjetas que caducan (> 10 días) si se corre la fecha: Víctor desde el 6-ene, Ofm desde el 7-ene.

## Comentarios (tarjeta = la que LEE la voz; cotejados con su texto real; `yt repetidos` OK)
Erwin p5b_2 · Reinier p4b_3 · Carlos p3_6 · Jorge p3b_5 · Ofm p2_4 · Víctor p2c_2 · Haspi p1_5 (ids en `guion.py`, imágenes `pegatinas/com_<id>.png`)

## Animaciones nuevas (§R48; HECHAS en `nucleo/mg_er_gideon.py`, hoja `previews/ef_3-5.jpg`)
`frasco_marioneta` p3b_2 · `dia_que_lo_supo` p2_7→p2b_0 · `interruptor_inutil` p2b_4 · `ojos_omnisciente` p1_2→p1_3 · `tarifa_informes` p1b_0. (`no_aparece` se cambió por `ojos_omnisciente`.)
Los efectos envueltos en `st("Tn", …)` desaparecen solos cuando exista esa toma del Atlas: al llegar cada una, revisar qué NO rotula su HUD.

## Hecho (31-dic)
- `guion.py`: solo cambió el bloque de notas de los comentarios; ninguna frase.
- Voz `voz/cands/*_s1.wav`: sin tomas mudas, saturadas ni silencios > 1,2 s (medido por señal, NO escuchada ni transcrita).
- Pegatinas ~40 y `pantallas/` 15 de la wiki, cotejadas a ojo: `previews/pegatinas_check.jpg`. Fuentes en sus `_fuentes.txt`.
- `plan_clips.py` → `plan_frases.json`: 79 de 80 frases con clip (p1c_5 es tarjeta), 192 planos de 61 videos: 123 en segundos ya usados en otros `er_*`, 10 locales, 58 por mirar, 1 provisional.
- `atlas/PLAN_ATLAS.md`: 6 tomas, 252 s ≈ 25 % (22 % a la vista), 71 % antes del 35 %, acaba al 60 %.

## Falta
- [x] textos: `_youtube.py` → `youtube.json` en 6 idiomas (31-dic; correrlo otra vez con los clips) · miniaturas encargadas al agente de Flow
- [x] seleccionar, idioma_voz, tiempo
- [ ] oír «Miquéla» y las frases de intro y p1b_2
- [ ] bajar clips cuando YouTube deje de pedir verificación (sin cookies): `python asignar_clips.py` tras `tiempo`; mirar hojas de los marcados [cap] y [mirar]
- [ ] sin clip bueno: despacho VACÍO (p5b_3 → T3 del Atlas) y la Lectora de Dedos (p4_6)
- [ ] caras: Mohg sale casi tapado por los cuernos (sacarla de 3h5IIdRbqGc); Dolores solo existe como icono de marioneta
- [ ] voz del juego en intro y p1b_2: `ambiente_por` y medir en dB contra el narrador (Fia salió 12 dB abajo)
- [x] `efectos.py` (revisión sin GPU: `_hoja_efectos.py`) y `armar_musica_ost.py` (lee audio/ost de er_fia y er_sellen: no borrarlos)
- [ ] `promesas.md`, `escenas.md`, `control_calidad.md`
- [ ] Atlas, sfx, mezcla, video, final, verificar, miniatura con Flow + idiomas + A/B, `youtube.json`, subir

## Archivos clave
`guion.py` · `dossier.md` · `plan_clips.py` · `asignar_clips.py` · `atlas/PLAN_ATLAS.md` · `_tl_prov.json` (tiempos provisionales, NO es timeline)
Clips locales de Lusat, Sellen y las marionetas: `videos/er_sellen_atrocidades/medios/` (scene-004, 044, 048, 050, 058, 063, 065, 067, 078, 130, 136)
- MINIATURAS ✔ (31-dic, Flow Nano Banana 3, 0 puntos; sin subir): `salida/miniatura.jpg` «TÚ FUISTE SU ESPÍA» (Gideon recibe tu informe en el despacho) + `_en/_pt/_ar/_id/_ru` · A/B `salida/miniatura_B.jpg` (capullo de Miquella) y `miniatura_C.jpg` (Atlas a la vista: mapa con hilos dorados) · hoja `previews/miniaturas.jpg` · ingredientes `miniatura_ing/subir/` · proyecto https://flow.google.com/project/876f2683-1e54-467c-bee8-f0e1cc39d0fd
- Pista en inglés (§R90): textos y voz ✔ 31-dic (`doblaje_en/`, 80/80 frases, 1 acelerada ×1.01, 0 «NO CABE», 2 733 créditos, cuenta 2); falta mezclar tras la mezcla original (`nucleo/doblaje.py … en mezclar` en `turno.py`), oírla/pasarla por Whisper y subirla en Studio (y quitar «Narrated in Spanish» de la descripción EN).

- ⏳ 31-dic 19:33: pista en inglés SIN comprobar con Whisper (la revisión de idioma de `doblaje_en/` salió de la fila para dejar pasar a Minecraft). Volver a formarla en turno cuando salgan los cuadros de mc_ancient_city; después, mezclar la pista.
- 31-dic (Tlacuache): 9 tomas 3D montadas y revisadas con mis efectos (`_hoja_tomas.py`, 67 cuadros). Quitada la pegatina de Hewg (ya sale en 3D). OBLIGATORIO al poner clips: 3 reales encima de las tomas: 70.85-77.94 (la Forja, el Árbol Áureo arde), 280.99-284.14 (Nepheli y Gideon), 412.80-418.50 (gente tranquila). Más de ~4 s extra encima baja el 3D del 20 %. Los sonidos de las tomas no los ha oído nadie.
- [x] 31-dic 22:10 voz EN revisada con Whisper ✔ (1 alarma = «Crónicas de Tamriel» en español dentro de la frase, correcta). Falta mezclarla tras la mezcla original.
- 31-dic 22:42: lista de descarga `_tramos.txt` (56 videos, los 3 obligatorios y el gancho primero) y `_bodega.py`; se baja solo detrás de cod_armas y wow_atajos (`_bodega.log`). Si se corta: `cd videos/er_gideon_atrocidades && python -X utf8 _bodega.py > _bodega.log`.

- **1-ene 22:57 ✅ STUDIO COMPLETO y PROGRAMADO mar 5-ene 12:00 (1JQwhqwVeww):** miniaturas ×5, pista EN «Procesando…», anuncios + mid-roll + cuestionario, pantalla final 16:57-17:17 (último vídeo a la izquierda, mejor opción a la derecha), A/B de 3. Falta: recontar votos de la fila el 3-ene; ver la pista EN en «Publicados» y quitar la automática en inglés si sale (al procesar y ya público).
