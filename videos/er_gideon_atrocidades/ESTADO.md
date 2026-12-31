# 5 atrocidades de GIDEON en las que fuiste su ESPÍA — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: runa_caida · meta: mar 5-ene-2027 12:00 CDMX (2027-01-05T18:00Z)
- estilo: secuencia_yt + Kit Atlas 3D 20-30 % → docs/estilo_secuencia_yt.md § Runa · docs/estilo_atlas3d.md · molde: videos/er_fia_atrocidades/
- etapa: voz grabada (80/80, sin transcribir) · pegatinas, tarjetas, plan de clips y plan Atlas listos · nada descargado ni renderizado
- siguiente: con la GPU libre, `python nucleo/atlas3d/turno.py --yo er_gideon_atrocidades "python fab.py er_gideon_atrocidades seleccionar"` → `python nucleo/idioma_voz.py er_gideon_atrocidades` → `tiempo`

## Sesiones (protocolo docs/sesiones.md)
- alias: «el de Gideon», «er_gideon_atrocidades»
- leer al empezar: este archivo · dossier.md · atlas/PLAN_ATLAS.md · canales/formula/runa_caida.md

## En curso
- [31-dic] Tramo sin GPU CERRADO; no hay procesos corriendo.

## Decisiones sin el usuario (§R79)
- 31-dic · Voz: UNA pasada, 2 803 créditos (cuenta 4: 51 888 → ~49 088). No regrabar todo; solo la frase que falle.
- 31-dic · DURACIÓN: sale en ~16:45 (929 s de voz + pausas), no en los 19-20 min que anota `guion.py`. No se rellenó: no se tocan los datos. Que lo decida el hilo director.
- 31-dic · Tres videos sugeridos son de canales vetados y NO se usan: nVLhjB2o-ps (Jason's), UlCFIxbBR6g (Stelazios), 2EFRSPIDjTQ (Shirrako). Sustitutos en `plan_clips.py`.
- 31-dic · El capullo va en el GANCHO del Atlas: el N.º 1 cae en el último 30 %, donde §R64 no deja Atlas.
- 31-dic · Tarjetas que caducan (> 10 días) si se corre la fecha: Víctor desde el 6-ene, Ofm desde el 7-ene.

## Comentarios (tarjeta = la que LEE la voz; cotejados con su texto real; `yt repetidos` OK)
Erwin p5b_2 · Reinier p4b_3 · Carlos p3_6 · Jorge p3b_5 · Ofm p2_4 · Víctor p2c_2 · Haspi p1_5 (ids en `guion.py`, imágenes `pegatinas/com_<id>.png`)

## Animaciones nuevas (§R48: propuestas, sin programar; acabado de `nucleo/mg_er.py`, Garamond y oro; ninguna existe en el kit)
1. **`interruptor_inutil`** (p2b_4, ~12:11) · DATO: los hechizos de Rykard, Malenia y Mohg dependen de a quién mataste, no de lo que contaste. Tres filas con su cara y dos palancas: «Lo venciste» y «Se lo contaste». La segunda sube y baja y no pasa nada; al bajar la primera, el hechizo prende. Remate: la segunda palanca se cae: no tenía cable.
2. **`dia_que_lo_supo`** (p2_7 → p2b_0, ~11:05) · DATO: no se sabe cuándo se enteró; sí cuándo te lo dijo (tras Morgott). Camino de tu partida (Mesa · primera Gran Runa · Dos Dedos · Morgott). La ficha «se enteró» va y viene en la niebla sin encajar; la ficha «te lo contó» cae a plomo y se clava en Morgott. El tramo recorrido se tiñe: lo que caminaste sin saber.
3. **`frasco_marioneta`** (p3b_2, ~7:45) · DATO: ni el frasco ni Seluvis dicen qué hace; Gideon dice «marioneta». La etiqueta del frasco está en blanco; al decir él la palabra, el líquido se ordena en hilos y forma una silueta de Nepheli colgada, que se deshace al agitarlo.
4. **`no_aparece`** (p5b_1, ~2:11; solo si T3 del Atlas no llega) · DATO: con la casa ardiendo habla del edificio y de sí mismo. Una lupa recorre tres renglones resumidos y enciende «la casa» y «él»; busca a Hewg y a Roderika y sus retratos quedan en gris: 0 resultados.
5. **`tarifa_informes`** (p1b_0 o p2_3) · DATO: Ley de causalidad por Miquella; Fortaleza divina por Malenia y el Árbol Hierático; pista de la otra mitad por el medallón. Libro de pagos: entra tu informe por la izquierda, sale el premio por la derecha y el sello dice «Pagado». El renglón de Miquella deja la casilla «para qué lo quería» vacía hasta p1c_0.

## Hecho (31-dic)
- `guion.py`: solo cambió el bloque de notas de los comentarios; ninguna frase.
- Voz `voz/cands/*_s1.wav`: sin tomas mudas, saturadas ni silencios > 1,2 s (medido por señal, NO escuchada ni transcrita).
- Pegatinas ~40 y `pantallas/` 15 de la wiki, cotejadas a ojo: `previews/pegatinas_check.jpg`. Fuentes en sus `_fuentes.txt`.
- `plan_clips.py` → `plan_frases.json`: 79 de 80 frases con clip (p1c_5 es tarjeta), 192 planos de 61 videos: 123 en segundos ya usados en otros `er_*`, 10 locales, 58 por mirar, 1 provisional.
- `atlas/PLAN_ATLAS.md`: 6 tomas, 252 s ≈ 25 % (22 % a la vista), 71 % antes del 35 %, acaba al 60 %.

## Falta
- [ ] seleccionar, idioma_voz, tiempo; oír «Miquéla» y las frases de intro y p1b_2
- [ ] bajar clips cuando YouTube deje de pedir verificación (sin cookies): `python asignar_clips.py` tras `tiempo`; mirar hojas de los marcados [cap] y [mirar]
- [ ] sin clip bueno: despacho VACÍO (p5b_3 → T3 del Atlas) y la Lectora de Dedos (p4_6)
- [ ] caras: Mohg sale casi tapado por los cuernos (sacarla de 3h5IIdRbqGc); Dolores solo existe como icono de marioneta
- [ ] voz del juego en intro y p1b_2: `ambiente_por` y medir en dB contra el narrador (Fia salió 12 dB abajo)
- [ ] `efectos.py` es la plantilla: poner `TEMA_PEG="er"`; `promesas.md`, `escenas.md`, `control_calidad.md`
- [ ] Atlas, OST, sfx, mezcla, video, final, verificar, miniatura con Flow + idiomas + A/B, `youtube.json`, subir

## Archivos clave
`guion.py` · `dossier.md` · `plan_clips.py` · `asignar_clips.py` · `atlas/PLAN_ATLAS.md` · `_tl_prov.json` (tiempos provisionales, NO es timeline)
Clips locales de Lusat, Sellen y las marionetas: `videos/er_sellen_atrocidades/medios/` (scene-004, 044, 048, 050, 058, 063, 065, 067, 078, 130, 136)
