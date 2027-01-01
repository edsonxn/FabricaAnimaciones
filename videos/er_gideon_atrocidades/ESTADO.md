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
