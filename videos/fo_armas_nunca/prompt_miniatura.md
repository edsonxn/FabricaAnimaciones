# Miniatura — fo_armas_nunca (Flow, Nano Banana 3, 16:9) · 19-dic-2026
Serie Radio Yermo: letras gruesas blancas + amarillas a la IZQUIERDA y escena del juego a la derecha (como `fo_24_horas` y `fo_lugares_perturbadores`).
Gancho = el arma n.º 1: The Faderator (rifle Gauss) en la sala secreta del programador (Mentats Test Level), con el cofre abierto
y destellos verdes de los 168 disparos por segundo. Tiene que parecer Fallout New Vegas (gráficos del juego), no una peli 3D.

Ingredientes (renombrados, en este orden; archivos en `pegatinas/_src/`, de fallout.wiki):
- `@sala` = `l_mentats.jpg` (captura del Mentats Test Level, New Vegas)
- `@rifle` = `a_faderator.png` (rifle Gauss de New Vegas = modelo del Faderator)

## Prompt (ES)
YouTube thumbnail, 16:9. Use @sala as the background: the hidden developer test room from Fallout New Vegas, keep the exact in-game
graphics (game screenshot look), no HUD, dim vault-style lighting with a few giant rats in the distance. In the right half, close to the
camera and slightly tilted, the rifle from @rifle floating above an open metal weapon crate, glowing with electric green energy, with
a burst of green gauss projectiles and sparks firing out of its barrel toward the left. Dramatic toxic green, amber and black lighting,
high contrast, slight vignette. On the LEFT third, bold, eye-catching YouTube thumbnail lettering with a thick black outline, three
lines stacked: "15 ARMAS" in bright yellow and biggest, "QUE NUNCA" in white, and "DEBISTE TENER" in bright yellow.
Spell exactly: 15 ARMAS / QUE NUNCA / DEBISTE TENER. No other text, no logos, no watermark.

## Prompt (EN / PT-BR / AR, §R70) — misma escena (Fotogramas/Editar sobre la ES), solo cambian las letras
- EN: "15 WEAPONS" / "YOU WERE NEVER" / "MEANT TO HAVE".
- PT-BR: "15 ARMAS" / "QUE VOCÊ NUNCA" / "DEVIA TER".
- AR: "١٥ سلاحًا" / "لم يكن" / "يجب أن تملكها" (Arabic lettering, right-to-left, placed on the LEFT third).

## Revisión
- Letras exactas y legibles a 320 px; se reconoce un rifle de Fallout y la sala; nada de HUD inventado ni logos.
- `salida/miniatura.jpg`, `salida/miniatura_en.jpg`, `salida/miniatura_pt.jpg`, `salida/miniatura_ar.jpg` (1280x720, < 2 MB).
- Descarga SIN «Descargar»: URL firmada (`batchexecute` `rpcids=ogiZ0b` en read_network_requests) + curl (docs/flow_prompts.md §5).

## Tres nuevas con el Atlas a la vista + prueba A/B (24-dic, pedido de Edson: «haz otras 3 para el de Radio Yermo»)
- Receta §R85: ingredientes sueltos en Flow (`miniatura_ing/atlas5/ingredientes/fo_*.jpg`): mapa Pip-Boy real (Yermo Capital / Mojave), escenario de la toma Atlas (T1 Searchlight, T3 Jacobstown), modelo del juego sobre gris. Nano Banana 3, 16:9, x2: 6 de 6 sin errores.
- `1_prime.jpg` «VALE / 9 MILLONES» (Liberty Prime y su láser, 9 674 000 chapas, p9) · `2_granada.jpg` «GRANADA / BENDITA» (p15) · `3_lily.jpg` «NI MUERTA / LA SUELTA» (p13, reserva).
- A/B «Solo miniatura» guardada en Studio y comprobada al recargar: vigente + 1 + 2. `salida/miniatura.jpg` sin cambios. Leer el ganador cuando termine y anotarlo en `canales/formula/radio_yermo.md`.
