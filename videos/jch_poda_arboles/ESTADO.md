# La poda de los árboles de Juchipila (reel vertical) — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. -->
- canal: ninguno · perfil PERSONAL de Facebook de Edson (lo sube él) · ~90 s vertical · no va a YouTube
- estilo: 3D por código (three.js) = valle REAL de Juchipila en arcilla (datos de campana_dc_agua) + calle con la majagua; acabado a elegir entre 3 pruebas (`codigo/estilos.js`)
- etapa: ✔ MASTER (1-dic) `salida/jch_poda_arboles_MASTER.mp4` 1080x1920 99.7 s −14.5 LUFS · copia ligera `salida/jch_poda_arboles_facebook.mp4` (24.7 MB) · post en `salida/post_facebook.md` · Whisper medium sobre el MASTER 98.5 %
- siguiente: ✔ PUBLICADO 1-dic ~11:05 en su perfil → https://www.facebook.com/reel/1486083277044251/ (texto y 1.er comentario con 11 fuentes: `salida/post_facebook.md`; video subido = `salida/jch_poda_arboles_fb.mp4` 5 Mbps). Pendiente opcional: música Lyria definitiva si recarga saldo (402); el video dice «eso también aplica al gobierno» tras la multa → matiz art. 62 aclarado en el post

## Decisiones (Edson, 1-dic-2026)
- Tema: la poda drástica (desmoche) que el ayuntamiento hace cada año; crítica con datos. Investigación y fuentes: `investigacion.md`.
- El árbol arcoíris = MAJAGUA (flores amarillo → naranja → rojo en el día). Fotos suyas en `fotos/` (árbol aún sin podar, con botones).
- El video ABRE nombrando a Juchipila (gancho fuerte).
- SIN fotos de árboles podados (1-dic): solo animación; sus 3 fotos de la majagua, opcionales.
- Estilo: le interesa el 3D; pidió mezclar el ÓLEO de la paloma (`prueba_aves_conscientes/codigo/pintura.js`) pero menos marcado
  (trazos muy grandes, cuesta distinguir) con la ARCILLA (maqueta de `campana_dc_agua`). Pidió 3 pruebas de 10 s.

- ✔ ELEGIDA la prueba 1 (óleo suave) el 1-dic. Las otras dos quedan de referencia.

## Pruebas de estilo (mudas, 1080x1920, 10 s, misma escena)
1. ARCILLA AL ÓLEO SUAVE — todo pintado con pinceladas chicas + contorno por profundidad.
2. ARCILLA NÍTIDA + FONDO AL ÓLEO — lo cercano limpio, la pintura crece con la distancia (dA/dB en `pintar`).
3. ARCILLA EN GOUACHE — manchas planas, borde de pigmento, granulado y papel; pocas pinceladas.
Rehacer: `python codigo/render.py <1|2|3>` (~1-3 min) · cuadros: `python codigo/render.py <n> --cuadros 2 5.5 9.5` → `previews/`.

## Cómo está armado
- `codigo/datos_valle.py` → `codigo/valle.json` (relieve 351², calles, río, 4710 casas a ±3.2 km). 1 unidad = 10 m, EX 1.6.
- `codigo/poda.js`: toma 1 valle (0-3.3 s) · toma 2 calle (majagua procedural: 4 brazos con punto de corte, racimos de hojas
  de corazón instanciadas, flores que abren con fase de color, caída de brazos, aserrín, hojas sueltas) · rótulos nítidos encima.
- Cables de luz rozando la copa: la razón «oficial» de la poda; el guion debe reconocerla (art. 20 de la ley).
- ⚠ En `fotos/majagua_banqueta_cables.jpg` se ve una placa: difuminarla si se usa.

## Cómo rehacer
- Video mudo: `python codigo/render.py reel` (~3.5 min) · cuadros: `python codigo/render.py reel --cuadros 12.5 36.8` → `previews/`.
- Audio: `python codigo/mezcla.py` → `audio/mezcla.wav` (voz + música con ducking + 23 SFX amarrados a palabras de `codigo/tiempos.json`).
- MASTER: `ffmpeg -i salida/jch_poda_arboles_mudo.mp4 -i audio/mezcla.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5 -c:a aac -b:a 192k -shortest salida/jch_poda_arboles_MASTER.mp4`.

## Animaciones nuevas (R48)
1. Reloj de sol + flor que cambia de color (amarillo → naranja → rojo) con la hora del día.
2. Rebobinado de la calle pelona a la majagua entera.
3. Corte transversal: callo que cierra la herida chica y no la grande; hongos en repisa; el tronco se abre y enseña la pudrición.
4. Rebrotes en cámara rápida; el chupón mal pegado se troncha con el viento.
5. Batería de reservas con contador AÑO 1→10 y árbol que se seca.
6. Medidor de follaje con límite 30 % (se tiñe lo que se quita).
7. Termómetros sombra/sol (+2 → +5 °C) con mancha de calor.
8. Sellos de la ley sobre el escritorio; etiquetas «5 A 100 UMA» sobre cada árbol; sello «TAMBIÉN AL GOBIERNO».
9. Podador con escalera y pértiga quitando solo las ramas marcadas.

## Lecciones
- Rótulos (1-dic, pedido de Edson: «se ven alargados»): `malla` usaba `ch/cw/ASP` → letras 3.2× más altas; correcto `ch/cw*ASP`. Ahora letra **Luckiest Guy** (`codigo/fuentes/`) con relieve de plastilina, brillo y grano (`letraArcilla`), lienzo a la medida del texto y tamaño constante `PXS = 0.95`.
- La música se comía «la poda» (Whisper: «pora»): en tramos con música fuerte, ducking de 9 dB y base más baja; comprobar con Whisper medium por frase.
- `camC` debe llamar `updateMatrixWorld` antes de proyectar rótulos con `pant()`.
- Moving average con `np.convolve` de 12 k muestras = minutos; usar suma acumulada.

## Sesiones
| # | Tramo | Estado |
|---|---|---|
| 1 | investigación, fotos, 3 pruebas de estilo, guion, voz, escenas 3D, SFX (20 ElevenLabs cuenta 3, 529 créditos), mezcla, MASTER, rótulos rehechos, fuentes verificadas, publicado en Facebook | ✔ 1-dic |
