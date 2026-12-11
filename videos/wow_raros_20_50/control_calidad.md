# Control de calidad · wow_raros_20_50 (10-dic-2026)

Estándar: lo que dejó `wow_oro_60` (RGC §R61) + Atlas ≤ 30 % cargado al inicio (§R64). Cada casilla con su prueba; nada de memoria (§R04-9).
Mensajes del usuario en este hilo (9-dic): «objetos secretos o raros, o objetos y mobs rares» · «lo del lvl 60 no pega mucho» · «la gente reacciona mejor a las guías del 20 al 50» · eligió «Mobs raros 20-50».

## A. Guion (antes de `voz`)
- [x] Tema y tramo = lo que pidió: raros del 20 al 50, nada del 60 como gancho (el más alto es el Alma de Tanaris, 51; objeto req. 48).
- [x] Nombres es-MX de los tooltips de Wowhead Forever (investigación §5); los «(es ?)» la voz los DESCRIBE, no inventa nombre → revisado a mano.
- [x] «WoW Forever»/«el juego original», nunca «Classic» → grep (solo aparece en `evitar_canales`).
- [x] Atemporal: sin fechas ni «esta semana»; el hotfix de Mosh'gra va como «en las primeras semanas» → grep.
- [x] Sin fuentes en la voz (§R22): ni creadores ni Wowhead/Umbral → grep («según el reino» no cita fuente).
- [x] Cifras con unidad y de la ficha: % de botín solo con muestra ≥ 30 en cifra; muestras chicas (Jade 12, Diente partido 5, Humar 18) sin %; precio de la capa de Arash-ethis 12-33 g (Umbral, 10-dic); reaparición solo Humar «reportan 12-18 h».
- [x] Clases correctas: yelmo de malla a nivel 21 = guerrero o paladín (cazador y chamán llevan malla desde el 40); daga de Latimillo = pícaro/chamán/guerrero.
- [x] Comentarios: 5 gracias con remate (Psic, Mauricio, Neuropsi, TH3sato, Márcio) + 3 peticiones con broma amable (Luis Gerardo, Capi, Ramsés) + 2 críticas a su lógica (Dwien, Schicksal); ≤ 10 días al 12-dic; `fab.py yt repetidos` OK; dentro del punto, ninguno junto a Overgear; «todos se leen» solo en el cierre.
- [x] Overgear /9 tras el n.º 18 (palabra 586 ≈ min 4), primera frase enlazada con el élite del n.º 18; CRONICAS10.
- [x] Una voz (el Profeta), etiquetas solo `[deadpan]`/`[short pause]`; pide suscripción.
- [ ] `python nucleo/idioma_voz.py wow_raros_20_50` tras `seleccionar` (§R21).

## B. Imagen (antes del render)
- [ ] GANCHO = la mejor pieza del kit en los primeros segundos (Atlas o MG nueva); Atlas ≤ 30 %, ≥ 60 % en el primer 35 %, nada en el último 30 % (`chequeo`/`mapa`).
- [ ] Cada raro: mapa ORIGINAL de su zona con ícono en sus coordenadas de Wowhead Forever; letrero, losa y fondo de la MISMA zona.
- [ ] Tooltip real de Wowhead del objeto estrella al lado (con su nombre del tooltip) y foto de cómo se ve puesto si es equipable.
- [ ] Clip real del raro de su ZONA y de la versión original/Forever (investigación §3); p16 y p8 sin clip verificado → modelo 3D/tooltip grande + clips de la zona, nunca de otro juego/expansión.
- [ ] Tarjetas de comentario con la CARA/avatar y el texto real; tarjeta de PNJ con la cara del modelo (§R44).
- [ ] ≥ 3 animaciones NUEVAS (§R48) anotadas en `ESTADO.md` y sumadas a `mg_wow.py`; ninguna idéntica a oro_60/bandas.
- [ ] Promesas visuales (`promesas.md` + hoja) — lo que dice la voz se ve en ese momento (§R33).
- [ ] `FAB_FX_FINAL=1 fab.py wow_raros_20_50 fx hoja` mirada (§R04-8); `chequeo` sin ERROR.

## C. Sonido y entrega
- [ ] OST de la ZONA de cada raro; Overgear con su música de marca.
- [ ] Citas y sonidos nombrados comprobados en la mezcla FINAL (Whisper + `previews/citas_audio.mp3`).
- [ ] `verificar` + detectores (negro, congelado, franjas) con hoja limpia; MASTER cerrado en VLC durante `final`.
- [ ] Miniatura Flow (que parezca el juego, texto de Nano Banana); título 57 car. OK con `yt subir`.
- [ ] Subir y programar en el hueco (12-dic 09:00 o 13-dic si no llega), enlace /9 en la descripción, monetización (anuncios + mid-roll + cuestionario).
