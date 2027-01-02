# 20 OBJETOS de Skyrim que NUNCA debes vender
Crónicas de Tamriel · sale el mié 6-ene-2027 12:00 (`--publicar 2027-01-06T18:08:00Z`) · 20-22 min (§R91) · dos voces (§R90) · clips nítidos, sin fotos de relleno (§R92)

## En curso
- **1-ene 20:08:** miniaturas miradas por el director ✔ (8 + 8 de Yermo). `garra_coral.png` era la garra DORADA → cambiada por «TESV Dragon Claw Coral.png».
- ✔ **1-ene 20:06 · MINIATURAS (agente de Flow):** TERMINADAS, nada subido. `salida/miniatura.jpg` «VALE 0 / NO LO VENDAS» (Urag en su mesa y el Pergamino antiguo) + `miniatura_{en,pt,ru,id,ar}.jpg` · A/B: `miniatura_ing/atlas_a.jpg` «ERA UNA LLAVE» (Atlas a la vista) y `miniatura_ing/alterna_b.jpg` «NO SE LO VENDAS» (Belethor y el corazón de daedra). Flow: https://flow.google.com/project/c9c099f5-e666-4be7-9ddd-28577addcc85
- **19:23 (1-ene) EFECTOS ✔ escritos y vistos** (`efectos.py`, 144 efectos, 0 encimes: `python _encimes.py`; cuadros sin GPU: `python _ver_fx.py <k> <n> [nombre]` + `hoja` → `previews/fxs_*.jpg`). 7 MG nuevos en `nucleo/mg_tes_tienda.py`; `fx --seco` sin errores. Las tomas 3D entran solas cuando exista su mp4 en `atlas/salida/`. Falta: clips (descanso de YouTube hasta ~20:17) → `_plan_clips.py`, música, miniaturas, ✔ del revisor a las 7 tomas.
- ◐ 1-ene 19:17: `nucleo/mg_tes_tienda.py` ESCRITO (etiqueta, fragua, animales, tercio, cajas, recompra, recibo) y visto en `previews/mg_hoja.jpg` (`_mg_prueba.py`). 89 pegatinas en `pegatinas/`. Falta la tarjeta de @alesan251 y escribir `efectos.py` (ayudantes de `tes_desaparecidos/efectos.py` l.1-95).
- ◐ Revisor aparte: las 7 tomas ✘; correcciones mandadas al director `ac313a5637ffc900a` a las 19:17 (corrige, cuadros de los segundos marcados y p10, otra revisión). NO dibujar antes.
- **1-ene 16:20 · VOZ EN ✔** 145/145 en `doblaje_en/voz/final`; falta `doblaje.py tes_nunca_vender en mezclar` tras la mezcla original. 4 agradecimientos con nombres en español = falsa alarma de idioma.
- ◐ [1-ene 15:37] Voz 145/145 ✔, `tiempo` y `beats` ✔ (1 269 s), `youtube.json` ✔. EN MARCHA: tomas 3D (agente ac313a5637ffc900a → `atlas/ESTADO_ATLAS.md`), voz EN (agente de doblaje), clips (esperan al descargador de Runa). Sigue: mirar clips → `_plan_clips.py` → efectos (≥ 3 nuevas) → miniaturas.
- ◐ (1-ene 14:36) Voz grabada, 2 frases regrabadas; en la fila `seleccionar` + `_oye_idioma.py` (`_sel2.log`). `_tramos.txt` escrito (31 videos); `_espera_bodega.sh` los baja en cuanto acabe el descargador de Runa (`_bodega.log`). Sigue: `tiempo` → `_youtube.py` → mirar clips → `_plan_clips.py` → tomas 3D.
- 1-ene 12:45: dossier ✔ · guion ✔ (2 967 palabras, ~22 min) · sigue: `yt repetidos` → voz → bajar clips (`_tramos.txt`, §3 del dossier) → tomas 3D (17, 15-14, 12, 10, 7).
- El n.º 7 lleva la animación más nueva: los círculos de distancia del disfraz según la raza.
- 1-ene 12:45: `yt repetidos` OK; voz ◐ grabándose (`_voz.log`); después `seleccionar` + `idioma_voz` + `tiempo` (en turno). `_bodega.py` y `asignar_clips.py` ya copiados; NO bajar clips mientras bajen los de atajos y Gideon (YouTube rechaza por exceso).
- Créditos (1-ene): cuenta 4 con 31 712 hasta el 16-ene; un video de 22 min a dos voces ≈ 8 000.
- Textos de YouTube en 6 idiomas: `_youtube.py` listo; correrlo tras `tiempo` (toma los capítulos solos) y otra vez con `CREDITOS` lleno. Todavía no hay `youtube.json` a propósito.
