# 15 recompensas de Skyrim que NUNCA debes tomar pronto — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: cronicas_tamriel · meta: **mié 16-dic 12:00 CDMX (2026-12-16T18:00:00Z)** (ciclo 3 d tras diálogos del dom 13-dic) · ~17 min (voz: solo cuenta 4 de ElevenLabs, 4 036 créditos)
- estilo: secuencia_yt de Tamriel (gameplay Skyrim por beat + MG `nucleo/mg_tes.py` + pegatinas) + KIT ATLAS 3D 20-30 % cargado al inicio (§R64, receta `_ref_forsaken` §R73, modelos del juego §8.17) + CLIPS REALES del objeto nombrado (§R69) · voz SOLO el Profeta · OST oficial de Skyrim sin canto → docs: estilo_secuencia_yt.md § Tamriel + § REGLA DE ORO · estilo_atlas3d.md
- etapa: voz ✔ · clips 113 (revisión §R69/§R71 por subagente) · música OST ✔ · efectos.py ✔ (85 FX, 3 MG nuevos) · Atlas en curso (subagente) · miniatura en Flow
- siguiente: seleccionar + idioma_voz + tiempo → beats → `python _busquedas.py` (ya escrito) → bajar ∥ Atlas (subagente) con timeline real

## Animaciones nuevas (R48)
- `T.fijacion` (dónde se fija de verdad: «LO RECOGES» vs «SE FIJA AQUÍ» con candado de hielo) — p7 armadura de Ruiseñor, p3 Desgarradora.
- `T.congelado` (el contador TU NIVEL sigue y el objeto se congela; fantasma «PODÍA SER») — p4 Aro de mago.
- `T.cascada` (disparadores → 4 mazmorras a la vez → armas congeladas) — p1 Saarthal.

## Sesiones (una sesión, directo al MASTER · «continúa el video tes_recompensas_nunca» retoma aquí)
- 16-dic ~00:15: arranque (sesión lateral; el usuario duerme: «Arranca tamriel para publicarlo mañana a la hora que toca»). Claude elige tema con datos (§R66).
- alias: recompensas, el de las recompensas, Tamriel del 16-dic
- receta de pasos = `videos/tes_dialogos_cambian/ESTADO.md` y `videos/tes_tesoros_escondidos/ESTADO.md`
- 16-dic ~03:45: **SUBIDO** https://youtu.be/1L6rFFaTdPQ · privado, se publica mié 16-dic 12:01 CDMX (18:01Z; a las 12:00 en punto el candado de 72 h chocaba por 7 s con a7o0junj0rM, publicado 18:00:07Z) · título/descripción en-US, pt-BR, ar por API · .srt · monetización Activada + mid-roll (comprobado al recargar) → `yt monetizado` hecho.
- **PENDIENTE:** miniaturas por idioma (en-US `salida/miniatura_en.jpg`, pt-BR `miniatura_pt.jpg`, ar `miniatura_ar.jpg`) en Studio > Idiomas > nombre del idioma > Miniatura > Añadir; la subida del archivo desde el navegador integrado pide aprobación en la app (el usuario por Remote Control no la vio). Luego `python fab.py yt miniatura_idioma 1L6rFFaTdPQ`.

## Lecciones (16-dic)
- Anclas con frases que se repiten en el guion enganchan la 1.ª aparición: FX estirados 300 s y camafeo en el gancho. Usar siempre frase única (o `(texto, desfase)` de una frase única).
- `mg_tes.multiplicador` mostraba «23,899» mientras contaba (float < 100 → 3 decimales con coma = parecían miles): ahora entero si base y mults lo son.
- Clips 4:3 con laterales negros → `recorte_por` en `guion.py`, no rehacer el clip.
- `peg_estilos` `_icono` pierde el alfa en recortes muy transparentes (cadena del amuleto < 17 % opaca): mejor fondo radial oscuro propio.
- Cuestionario de idoneidad de Studio cambió (16-dic): gameplay normal = «Nada de lo anterior» (docs/publicacion.md).

## Decisiones del episodio (16-dic-2026, R45)
- Datos: `canales/metricas/cronicas_tamriel_2026-12-16.json` (90 d: 345 639 vistas, 46,7 % visto, 7 800 subs) · `ideas --actualizar` (16-dic) · comentarios (46 nuevos desde el 11-dic).
- Hipótesis del 8-dic: tesoros ESCONDIDOS = 7 350 vistas a 6 d (≈ ×2,9 sobre la mediana 2 501, 50,7 % visto) → NO llegó a ×5 → el motor sigue siendo la ADVERTENCIA (NUNCA 28 630 · PIERDES 22 885 · HACES MAL 16 691) → tema 3 de la fórmula. Diálogos va bien (5 545 a 2,3 d, 51 %), pero es descubrimiento.
- Tema: «15 recompensas de Skyrim que NUNCA debes tomar pronto» (53 car., R08) = objetos ÚNICOS NIVELADOS: su poder se fija al nivel en que los recibes (UESP «Leveled Items»). Fuera: SmackerUnknown «Your FIRST Choice in Skyrim Actually Matters» ×2,24 (16 170/día), «This Skyrim Ring Can Make Every Spell Free» ×2,8, KriK «El bastón que casi todos pierden» ×6,1. Polaridad NUNCA + concreto (§ CAMBIOS 12-dic).
- Evitar (R28): lo de tes_pierdes_siempre, tes_tesoros_escondidos (p3 ya trató un objeto nivelado: no repetirlo), tes_armas_poderosas, tes_armaduras_poderosas, tes_haces_mal. @pacholenycocusulew3631 ya citado en tesoros → NO se vuelve a nombrar (R46).

## En curso (checkpoint)
- 16-dic 03:32: MASTER ✔ `salida/tes_recompensas_nunca_MASTER.mp4` (16:35, 1080p) · verificar: candados OK, CER 0,7 %, congelados = menús de inventario a propósito, negro 975,6 = fundido a la pantalla final · contador del multiplicador entero (mg_tes.multiplicador; tramo 784-807 rehecho) · ◐ `yt subir … private --publicar 2026-12-16T18:00:00Z` corriendo.
- 16-dic 03:12: Atlas r8 ✔ (gancho/p12/p14 arreglados, revisado _final_r8.jpg) · promesas 42/42 ✅ · chequeo 0 ⛔ · recorte_por 037/084/086 (4:3) y 095 · ◐ RENDER MASTER lanzado (turno: fx --sin-montaje → ambiente → mezcla → video_paralelo --n 4 → final → verificar; log `_render.log`).
- 16-dic 03:25: promesas.md ✔ (42; 3 ◐ = tomas Atlas en re-render: at_gancho, at_p12, at_p14) · fx hoja revisada: añadido carrusel de las 4 hojas de thane (p14_1), pegatina del amuleto rota (_icono pierde el alfa: cadena fina < 17 % opaca) → `pegatinas/amuleto_icono.png` sobre fondo oscuro, fuera el título «clones» que caía en el aro (666 s). Espera: 3 tomas del subagente Atlas → chequeo → render.
- 16-dic 03:00: Atlas ✔ 12 tomas, 212 s = 22 % (cuota OK, chequeo 0 ERROR, repetidos 0; hoja previews/atlas_hoja.jpg) · pedidos al subagente: at_p12 (etiquetas montadas + Escudo de Soledad a 203,7 s) y at_gancho («PARA SIEMPRE» translúcido, §R72) · efectos.py: anclas repetidas arregladas (versiones Ruiseñor 261→589 y mapa/multiplicador «Antes del nivel doce»; camafeo Mercer caía en el gancho), fuera lo que duplicaba al Atlas (pv Colegio + título en at_intro2, rel escudo, barras botas = balanza at_p7, niveles arco negro = clones at_p5), Hugo 4,0 s en su hueco · fx --seco 92 FX OK · {GAMEPLAY} relleno (44 canales) · _promesas.py corriendo.
- 16-dic 02:35: clips ✔ — subagente rehizo 60/113 (detalle y dudosos en `_revision_clips.md`), OCR solo con texto del juego, medios_01-06 nuevos (revisé 02 y 04 a ojo: bien). Falta: Atlas (07:30) → promesas → chequeo → fx hoja → render. Nota núcleo: `nucleo/texto_clips.py:392` se cae al imprimir «⚠» en consola cp1252 (correr con PYTHONIOENCODING=utf-8).
- 16-dic 02:00: chequeo (sin Atlas ni promesas) → pistas de OCR/congelados/negros pasadas al revisor de clips · 4 mapas 2D en ventana (p6 Irkngthand, p5 Geirmund, p3 Riftweald, p2 Folgunthur; coords de atlas/coords.json sobre mapas/skyrim.jpg) · fx --seco OK. Espera: clips (subagente) y Atlas (avance 05:30, entrega 07:30).
- 16-dic 01:30: miniaturas ✔ ES/en-US/pt-BR/ar (Flow agente, Nano Banana 3, proyecto 845d02ca; `previews/miniaturas_4.jpg`; 2K originales `salida/_mini_*_2k.jpg`).
- 16-dic 01:25: efectos.py escrito (fx --seco OK: 85 FX, 25 SFX) · MG nuevos `fijacion`, `congelado`, `cascada` en mg_tes.py (prueba en previews/_mg_nuevos.jpg) · musica.wav (OST sin canto) · _promesas.py listo (42; correr tras clips + Atlas) · subagente revisa/rehace clips (`_revision_clips.md`) · miniatura: Flow agente, proyecto 845d02ca, prompt_miniatura.md.
- 16-dic ~02:00: voz 97/97 + seleccionar + idioma OK · tiempo 975,6 s · 113 beats · `bajar` corriendo · youtube.json (ES + en-US/pt-BR/ar) · 10 tarjetas com_ · 55 pegatinas Fandom revisadas (previews/pegatinas.jpg) · ahora: 3 MG nuevos en mg_tes.py + efectos.py.
- 16-dic 00:45: investigacion.md (UESP) · guion v1 · `yt repetidos` OK (10 comentarios) · voz lanzada por turno.py. Sesión Atlas: la app no deja abrirla (Remote Control + sesión hija; el padre tampoco) → **Atlas lo hace un subagente Opus** del hilo (fase 1: base + modelos + PLAN en `atlas/PLAN.md`; fase 2 con el timeline).
- ElevenLabs: solo cuenta 4 (4 036 créditos al arrancar); una toma por frase. Al terminar la voz, avisar el saldo a la sesión principal (doblaje de Herobrine en espera).
