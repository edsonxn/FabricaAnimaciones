# hog_pruebas — 3 pruebas de estilo para La Hoguera Juchipila (encargo externo)

**Cliente:** el dueño de **La Hoguera Juchipila, Zac.** (restaurante, facebook.com/lahoguera.jz, 1,9 mil seguidores). No es canal nuestro: no se sube a YouTube ni a nuestras páginas; se entrega el MASTER al usuario para que se lo mande.
**Encargo (el usuario, 14-nov-2026):** reeditar uno de SUS reels de historia gastronómica, con SU voz y su toma, pero con buena edición, para una «explosión de vistas» (historia, no comercial). **Crear un ESTILO NUEVO de animación que combine con su formato** y presentar **3 pruebas distintas de ~20 s cada una**; el usuario elige una.

## Su formato (visto en sus ~90 reels)
- Él (chef, camisa negra con logo «La Hoguera», jeans) habla a cámara de pie en el salón: **pared ROJA intensa**, ramas secas con luces, sillas de madera, piso de barro. Toma vertical fija, a veces punch-in.
- Rótulo quemado: **UNA palabra blanca en mayúsculas** a ~77 % de la altura, centrada (hay que quitarla o taparla: `nucleo/texto_clips.py` detecta texto quemado). Pegatinas sueltas (pez, molécula) encima.
- Vistas típicas 700-2,5 mil; las más vistas: «manteles» 6,7 mil (892027586931201), Scream 4,1 mil, otras 3,3 mil/3 mil. Historias: Özer «De Juchipila hasta Londres» 2,5 mil, Armin Meiwes 1,2 mil, pulpo asesino (sannakji) 961, miel de la locura 1 mil, Vatel 703, **fugu 1,1 mil (la base elegida)**.

## Base elegida: reel del pez globo (fugu / Bandō Mitsugorō VIII)
- https://www.facebook.com/reel/2202914546923014 → `fuente/fugu.mp4` (1440x2560, 30 fps, 46,7 s, audio original). `fuente/voz.wav` 16 kHz. Hoja: `previews/fuente_hoja.jpg`.
- Transcripción con tiempos por palabra: `fuente/palabras.json` (`transcribir.py`, faster-whisper large-v3).
- **Tramo de las pruebas: 0,00-20,60 s** (las 3 pruebas usan el MISMO tramo para compararlas):
  0,0-3,9 «Comer pez fugu en Japón es como jugar a la ruleta rusa en la mesa.» · 4,0-6,6 «Este pez contiene tetrodotoxina.» · 6,7-9,4 «Es un veneno mil veces más potente que el cianuro,» · 9,5-11,4 «para el cual no existe antídoto.» · 11,6-14,8 «En los años 70, el legendario actor de teatro kabuki,» · 15,0-16,0 «Bandō Mitsugorō,» · 16,2-19,1 «exigió que le sirvieran cuatro hígados de este pez,» · 19,1-20,6 «la parte más venenosa.»
- Ojo con los datos: fue en enero de 1975 en Kioto (Bandō Mitsugorō VIII, Tesoro Nacional Viviente); verificar antes de rotular años o cifras.

## Las 3 direcciones de estilo propuestas (pendiente programarlas)
1. **BRASA** (fuego y carbón, el nombre del lugar): él recortado con borde de luz naranja; detrás, ilustraciones en carbón sobre negro que se encienden por los bordes como papel quemándose; chispas y humo continuos; palabra clave marcada a fuego (hierro candente) en vez de su rótulo blanco; transiciones con llamarada.
2. **ROJO CÓMIC** (la pared roja como firma): todo en blanco y negro con trama de semitono excepto el ROJO (su pared, el veneno, el pez); viñetas de cómic que se abren alrededor de él, onomatopeyas, globos de texto con la cifra («×1000 CIANURO»).
3. **RECETARIO DE ÉPOCA** (para historias): papel viejo/libro de cocina, él dentro de un recuadro tipo grabado, ilustraciones a tinta (ukiyo-e para Japón), sellos, mapa de Japón con Kioto marcado, fichas del platillo.
Comunes: profundidad (nada de paneles planos), SFX sincronizados, música por debajo de su voz (la del original se conserva o se separa con Demucs), cada cosa que nombra se ve (fugu real, molécula, kabuki, Bandō Mitsugorō con foto real con licencia/Commons o Flow como ilustración), vertical 1080x1920.

## Herramientas comprobadas (14-nov)
yt-dlp OK (Facebook sin cookies), faster-whisper + CUDA OK, rembg OK (`isnet-general-use`; para persona en video conviene matting por cuadro o un modelo de video), cv2 4.13. Copiar el patrón de `videos/duos_promo/` (videos reales del cliente + Demucs) y `docs/estilo_secuencia_fx.md`.

## En curso
**Checkpoint 14-nov-2026 ~11:40 (corte automático por contexto; sigue otra sesión).**

Hecho (todo en `videos/hog_pruebas/`, nada en `nucleo/`):
- `recortar.py` → `fuente/cuadros/c_%04d.jpg` (621 cuadros 1440x1100 = filas 15-58 % del original: ahí NO llegan el rótulo quemado ni las pegatinas del original, salvo la molécula entre 5,5 y 6,85 s, que `comun.persona()` desvanece desde la fila 850) + `fuente/alfa/` (rembg isnet, CPU). **No usar birefnet con rembg: se comió 12 GB de RAM y colgó la sesión.**
- `tomas.py` → `fuente/alfa_l/` (mate limpio sin ramas) + `medidas.json`; `tomas2.py` → `fuente/tomas.json` (7 tomas: escala, centro y tope de cabeza; primeros planos a escala ~1,0).
- `commons.py` (buscar/bajar de Wikimedia Commons, pausa de 6 s entre llamadas o da 429) → `img/` + `img/creditos.json`: fugu (CC BY-SA 4.0, Totti), hiroshige (CC0, MET), sharaku (CC0, MET), ttx (dominio público, Ben Mills), sashimi (CC BY 2.0, Raita Futo), plato, inflado. **`img/bando.jpg` viene de ja.wikipedia (dominio público en Japón, uso legítimo en EE. UU.; no está en Commons): avisar al usuario antes del video final.**
- Datos comprobados (Wikipedia en/ja): Bandō Mitsugorō VIII, 1906 – 16-ene-1975, Tesoro Nacional Viviente (1973), murió por fugu. Por eso los rótulos dicen «1975 · Kioto».
- `comun.py` (base: sprites premultiplicados, `persona()`, `texto()`, `pegar()`, `principal()` con `hoja` y `video` en 4 procesos, ~1 s/cuadro) y los 3 estilos: `brasa.py`, `comic.py`, `recetario.py`. Hojas de revisión en `previews/<estilo>_hoja.jpg`.
- `audio/voz_tramo.wav` (audio original 0-20,6 s) y `audio/_demucs/htdemucs/voz_tramo/vocals.wav` (su voz sola; el original trae fondo a −33 dB).
- **Renderizados con la voz original (sin música ni SFX nuestros):** `salida/prueba_brasa.mp4` y `salida/prueba_comic.mp4` (11:31, revisados en hoja: bien). `salida/prueba_recetario.mp4` lanzado a las ~11:40 (`python recetario.py video`, ~3 min) tras 8 arreglos que NO se han mirado.

**Cierre 14-nov-2026 ~12:10, sesión 3 (Fable 5.2): LAS 3 PRUEBAS ENTREGADAS, falta que el usuario elija.**
- `salida/prueba_brasa.mp4`, `prueba_comic.mp4`, `prueba_recetario.mp4`: 1080x1920, 20,6 s, 618 cuadros cada una (comprobado con ffprobe), con SU audio original (sin música ni SFX nuestros). Hojas finales revisadas: `previews/<estilo>_final.jpg`.
- Mandadas por Rayo a las 12:10 (el teléfono estaba fuera de la wifi: fueron por el buzón). La tele estaba apagada: aviso por voz.
- **Los mp4 de Brasa y Rojo cómic de las 11:31 estaban TRUNCADOS** (11,2 s y 16,5 s): Brasa tronaba en el cuadro 264 (`barras()`: la columna del fugu crecía más que la textura de 690 px) y el render seguía con lo que hubiera. **Lección: tras `video`, contar cuadros con ffprobe (deben ser 618) y sacar la hoja DEL MP4, no solo del código.**
- `comun.persona()`: (a) `_SIN_BARRIDO` sostiene el cuadro limpio en los 3-5 cuadros de zoom borroso de cada corte del original (126-131, 204-209, 352-355; ahí el mate fallaba y salía una cabecita flotando); (b) apertura morfológica del mate para quitar rebabas rojas de las ramas pegadas al pelo.
- `recetario.py`: estampa kabuki más chica, nombre de Bandō y «Tesoro Nacional Viviente» sin chocar, plato de sashimi sin pisar el encabezado, sello 毒 a la izquierda bajo los hígados, «Kioto, Japón» hasta 13,9 s, «la parte más venenosa» a 72. `brasa.py`: columna del fugu más baja (ya no se encima con «×1000»), «BANDŌ MITSUGORŌ» a 98 y «LA PARTE MÁS VENENOSA» a 84 (tocaban los bordes). `comic.py`: «¡LA MÁS VENENOSA!» a 100 (la cortaba la viñeta).

**18-nov-2026: al cliente le gustó RECETARIO** (lo dijo el usuario). Siguiente: video completo de 46,7 s en Recetario. El kit cómic se usó aparte en `videos/hog_nuevo/` (otro creador).

### ✅ VIDEO COMPLETO EN RECETARIO — ENTREGADO 18-nov-2026 11:57
**`salida/recetario_completo.mp4` (copia `salida/LaHoguera_fugu_recetario.mp4`) mandado al usuario por Rayo (WiFi).** 1080x1920, 1440 cuadros, 48,0 s (ffprobe), −14,2 LUFS, pico −2,4 dBTP. Hojas revisadas: `previews/recetario_hoja.jpg` (cuadros finales, 3 rondas) y `previews/recetario_mp4_hoja.jpg` (del MP4).
- **Pendiente de avisar al cliente:** `img/bando.jpg` (foto de Bandō Mitsugorō VIII) viene de ja.wikipedia: dominio público en Japón, uso legítimo en EE. UU.; no está en Commons. Resto de imágenes con licencia libre en `img/creditos.json` (CC BY-SA del fugu de Totti y del cuchillo de Benlisquare, CC BY 2.0 del sashimi: si el cliente quiere, crédito en la descripción del reel).
- Cómo quedó: 5 páginas del recetario con pase de hoja (`TFS = 11.77, 20.62, 29.32, 38.35`). Pág. 3: nota «¡PELIGRO! hígado de fugu» + sello 危 · cuatro hígados que se llevan unos palillos · reloj que corre · lámina de Gray (pulmones) que se tiñe de rojo · foto de Bandō con listón de luto «† 16 de enero de 1975». Pág. 4: decreto 法令 + sello 法 · licencia «ふぐ調理師» + sello 免許 · conteo japonés con 正 · plato de sashimi + sello 可. Pág. 5: «la alta cocina» · balanza manjar/letal que se inclina · cuchillo yanagiba en grabado con corte rojo · cierre: sello 終 + «La Hoguera / historias que se cuentan en la mesa» (él se desvanece al acabarse su toma, 46,75 s).
- Audio (`mezcla.py`): su voz con Demucs (`audio/_demucs/htdemucs/voz_completa/vocals.wav`) + música de la biblioteca `sopa_instantanea__lyria_tramo2` (koto, shamisen, shakuhachi, taiko; cliente externo, no la oyó nuestro público) con «ducking» + SFX por código (papel, pase de hoja, sellos de madera, pluma, palillos, reloj, campana grave, cuchillo).
- Código: `comun.persona()` sigue el centro x de la cabeza por cuadro (`CXS`) y `_SIN_BARRIDO` cubre los cortes 624-629 y 888-894; `recetario.py` = video completo (`--prueba` = el de 20,6 s); `principal(..., archivo=, procesos=)`.
- Lecciones: (1) en la hoja de cuadros finales salió que varias frases manuscritas se iban ANTES de terminar de escribirse (`mano()` con `t0 + dur > t1`): comprobar siempre `t0 + dur + 0.3 < t1`. (2) La foto del cuchillo venía en diagonal: girar con `transf(rot>0)` = sentido horario. (3) La PC no aguanta un render de 4 partes + otra cosa (mate, hoja): las partes mueren por memoria; nada más mientras renderiza.

#### (histórico) En curso: VIDEO COMPLETO EN RECETARIO (checkpoint 18-nov-2026 ~11:45, corte por contexto)
**Checkpoint 18-nov ~11:40 (sesión 5, Opus 5.5):** mate 1401/1401 ✓; `tomas.py` + `tomas2.py` con `CORTES` nuevos (627, 741, 892, 1001, 1170) ✓; `_SIN_BARRIDO` + 624-629 y 888-894 ✓; `comun.persona()` ahora sigue el centro x de la cabeza por cuadro (`CXS`, suavizado por toma) y `LIM_EXTRA`/`NCUAD`; `principal(..., archivo=, procesos=)`. `recetario.py` = video completo de 48 s por defecto (`--prueba` = el de 20,6 s), páginas 3-5 programadas (cambios de hoja en `TFS`). `mezcla.py` (voz Demucs + `audio/musica_src.wav` = biblioteca `sopa_instantanea__lyria_tramo2`, koto/shakuhachi/taiko + SFX por código). Falta: Demucs de `audio/voz_completa.wav` → `mezcla.py` → hoja de cuadros finales → arreglos → `python recetario.py video` → `salida/recetario_completo.mp4` (1440 cuadros) → hoja del MP4 → Rayo.
Pedido del usuario (18-nov): terminar el de La Hoguera en Recetario, completo, y mandarlo por Rayo.
Hecho:
- `recortar.py` ahora con `DUR = 46.7` y prioridad baja → `fuente/cuadros/` tiene 1401 cuadros. **Mate en marcha** (`python recortar.py mate i 3`, 3 procesos lanzados ~11:35; iban 876/1401 a las 11:45; logs `previews/_mate_*.log`; si alguno murió por memoria, relanzar: salta los hechos).
- Imágenes nuevas: `img/pulmones.jpg` (Gray 490 en español, dominio público), `img/cuchillo.jpg` (yanagiba, CC BY-SA 4.0 Benlisquare); créditos en `img/creditos.json`. Commons da 429 seguido: pausas largas.
- Transcripción ya en `fuente/palabras.json` (hasta 46,3 s). Fuente 20,5-46,7 s revisada (`previews/fuente_resto.jpg`): planos abiertos 24,5-29,5 s (él chico), rótulo quemado a ~77 % (fuera de la ventana), **pegatina de calavera ~28,9-29,4 s que entra en la ventana** (cortar el mate por abajo como la molécula, `lim` en `comun.persona()`, y taparla con algo pegado).
Falta, en orden:
1. `python tomas.py` (mates limpios + medidas + cortes) → poner los cortes nuevos en `CORTES` de `tomas2.py` y correrlo; añadir a `_SIN_BARRIDO` los cuadros de zoom borroso de los cortes nuevos; `DUR` de `comun.py` a ~48,0 (46,3 voz + cierre).
2. Guion visual (páginas nuevas del recetario, «se pasa la hoja» como en 11,77 s): **pág. 3 (20,6-29,44)** nota de advertencia del chef con sello 危 + mano «a pesar de las advertencias» · 22,64 los cuatro hígados se van comiendo (palillos a tinta) «decidió consumirlos» · 24,56 reloj a tinta con manecillas que corren «unas horas después» · 26,06 `pulmones` en grabado con mancha roja que se extiende «parálisis» · 28,08 foto de Bandō con listón negro «† 16 de enero de 1975» (respetuoso; tapa la calavera). **pág. 4 (29,44-38,6)** decreto con sello 法 «leyes más estrictas» · 33,18 licencia con sello 免許 «licencia especial» · 35,46 palitos de conteo a tinta «años de entrenamiento» · 36,98 vuelve el plato de sashimi «pueden servir este platillo». **pág. 5 (38,6-fin)** «alta cocina» con floritura · 40,0 balanza a tinta: sashimi «manjar» vs calavera «letal» (rojo) que se inclina · 43,24 `cuchillo` en grabado que cruza con un corte rojo fino «la precisión del cuchillo» · cierre ~46,4: sello おわり + «LA HOGUERA». No rotular fechas de leyes (no verificadas).
3. Audio: voz original completa (`fuente/fugu.mp4`) + música por debajo (biblioteca `python fab.py biblioteca sugerir hog_pruebas`; **E: se colgó el 18-nov**: si no responde, avisar y usar SFX por código como `videos/hog_nuevo/mezcla.py`) + SFX (sellos, papel, pluma) → `audio/mezcla_recetario.wav`; `principal()` ya la usa si existe. Ajustar `N`/salida a `salida/recetario_completo.mp4` (no pisar la prueba).
4. Regla 8: hoja de cuadros finales de TODO, arreglar, render (esperar a que no haya otro render), ffprobe de cuadros, hoja del MP4, **mandar por Rayo**, avisar del crédito de `img/bando.jpg` (ja.wikipedia).

Falta (lista vieja):
1. ~~Que el usuario elija estilo~~ → **Recetario**.
2. Video completo (46,7 s) en ese estilo: guion visual del tramo 20,6-46,7 s (`fuente/palabras.json`), música (biblioteca/Lyria) y SFX bajo `audio/_demucs/htdemucs/voz_tramo/vocals.wav` (hay que separar la voz del audio completo) → `audio/mezcla_<estilo>.wav`; kit a `nucleo/` + `docs/estilo_<nombre>.md` + fila en CLAUDE.md.
3. Mejoras para el video final: (a) **seguir la cabeza por cuadro** (centro y escala suavizados) en vez de un centro fijo por toma: en la toma 290-353 él entra corrido ~160 px a la derecha y se va centrando; (b) avisar al cliente que `img/bando.jpg` viene de ja.wikipedia (dominio público en Japón, no está en Commons); (c) márgenes: ningún rótulo a menos de ~60 px del borde (zona segura de Reels).

## Sesiones
- ◐ 14-nov-2026 (Opus 5.5): investigación + base + transcripción; el usuario cambió a Fable 5.2 antes de programar los estilos.
- ◐ 14-nov-2026 (Fable 5.2): recorte de su figura, imágenes libres, base común y los 3 estilos programados; Brasa y Rojo cómic renderizados, Recetario renderizando. Falta revisar Recetario y mandar las 3 por Rayo.
- ✅ 14-nov-2026 (Fable 5.2, sesión 3): Recetario corregido, encontrados y arreglados los mp4 truncados y la cabecita flotante de los cortes; las 3 pruebas completas (20,6 s) revisadas en hoja final y mandadas por Rayo. Siguiente: el usuario elige estilo → video completo de 46,7 s.
- ✅ 18-nov-2026 (Opus 5.5, sesión 5): mate terminado, tomas con cortes nuevos, seguimiento de cabeza, páginas 3-5, mezcla, 3 rondas de hoja y arreglos, render (1440 cuadros) y mandado por Rayo. Falta solo avisar al cliente del crédito de `img/bando.jpg`.
- ◐ 18-nov-2026 (Opus 5.5): el cliente eligió Recetario; cuadros 0-46,7 s, mate en marcha, imágenes nuevas y guion visual apuntado. Corte por contexto: sigue otra sesión.
