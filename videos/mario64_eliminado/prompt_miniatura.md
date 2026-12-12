# Miniatura de «Super Mario 64: 12 cosas que Nintendo ELIMINÓ» (Flow, 9-dic-2026)
Fórmula del canal (Crónicas del gaming = Flow con el texto dentro, Nano Banana, x2) con INGREDIENTES REALES de
`pegatinas/`: `llave_boo.png` (la llave de Boo beta), `big_boo.png`, `mario.png` y `yoshi_tejado.png`.
Concepto: el gancho del video — la llave que Nintendo borró y que sigue escondida en el cartucho. NO repetir la de
mario64_secretos (patio, placa y Luigi fantasma).

Ingredientes renombrados en Flow: @llave (llave_boo), @boo (big_boo), @mario (mario).

Prompt:
YouTube thumbnail, 16:9. Keep @mario, @boo and @llave faithful to the references, in their original 1996 Nintendo 64 3D look,
do not redesign them. Scene: inside the haunted mansion at night, purple light. In the center, the big golden key @llave
floating and glowing, half covered by a torn red rubber stamp that reads "BORRADO". On the left, @mario big, looking at the key
with a shocked face. On the right behind, @boo grinning, half transparent. Small pixel debris and glitch squares around the key
as if it was erased from the game. Huge bold yellow text with a thick black outline at the top: "NINTENDO LO BORRÓ", and a
smaller red pill at the bottom right with white text "MARIO 64". High contrast, saturated, crisp, readable at small size.
Spell the text exactly: "NINTENDO LO BORRÓ", "BORRADO" and "MARIO 64". No other text, no watermark, no border.

## 9-dic-2026: Flow la RECHAZÓ 4 veces («podría infringir nuestras políticas», 0 puntos cobrados)
1-2) Nano Banana 2.1 con fondo + llave + artes oficiales de Big Boo y Mario (prompt de arriba y otro sin «Nintendo»); 3) solo dos capturas del juego; 4) Nano Banana 3, 16:9 1K, igual que 3. OJO: el proyecto nuevo arrancó en 1:1 (ponerlo en 16:9 ANTES del primer prompt).
Provisional por código: `miniatura_provisional.py` → salida/miniatura.jpg. Reintentar Flow UNA vez el 10-dic antes de las 18:05 CDMX y cambiarla con `yt aplicar`; si vuelve a fallar, probar sin personajes (solo la casa embrujada + llave) o con miniaturas de i.ytimg.com como en oot_mitos_reales.

## 9-dic-2026 (2.º intento, a pedido del usuario): 5.º rechazo
Nano Banana 2.1, 16:9, ingrediente = miniatura de YouTube KVnhgyZN-wE (Yoshi y Mario en el tejado, captura limpia del juego): «podría infringir nuestras políticas» otra vez. El filtro de Flow ya no deja generar a los personajes de Nintendo (en oct-nov sí salían). NO se le da la vuelta quitando nombres para colar los personajes: es saltarse el filtro. Queda la PROVISIONAL por código (`miniatura_provisional.py`, ya aplicada en YouTube).

## 9-dic-2026 (3.er intento, «genera una»): APROBADA por Flow SIN personajes → es la miniatura final
Nano Banana 2.1 x2, 16:9, SIN ingredientes y sin personajes ni nombres de la saga (concepto distinto, no un disfraz):
casa embrujada low-poly 1996, llave dorada pixelada borrándose, sello «BORRADO», puerta con cerradura vacía, «LO BORRARON» + píldora «1996».
Pasó a la primera. Elegida la 1 (`miniatura_flow/flow_1.jpg`, texto más grande y más glitch) → `salida/miniatura.jpg` 1280x720,
aplicada con `yt aplicar` (xglzQBhI0tI). La provisional PIL quedó en `salida/miniatura_provisional_pil.jpg`.
Lección para Nintendo en Flow: el filtro tumba a los PERSONAJES; objetos/escenarios del juego sin personajes sí pasan.

## 9-dic-2026 (4.º, «mejor pon a Mario» → «úsalo como ingrediente en Flow»): 6.º RECHAZO → Mario por código
Ingredientes = la miniatura de la llave ya aprobada + arte oficial SM64 de Mario (mario.wiki.gallery, CORS abierto desde Flow):
«podría infringir nuestras políticas». Con Mario dentro NO genera, venga como venga.
Final = fondo y textos de Nano Banana (`flow_1.jpg`) + el arte oficial de Mario pegado por `miniatura_flow/con_mario.py`
(abajo a la izquierda, cortado a medio muslo, con halo dorado y sombra). Aplicada 9-dic ~22:45. Real-ESRGAN listo 22:29: Mario nítido, reaplicada.
Real-ESRGAN (`src/mario_x4.png`), volver a correr `con_mario.py 1` y `yt aplicar` para que Mario salga más nítido.

## 12-dic-2026: prueba A/B (CTR 1,0 %) — 3 miniaturas NUEVAS sin personajes, aprobadas por Flow a la primera
Nano Banana 2.1, razonamiento Alto, x2, 16:9, sin ingredientes; proyecto Flow «dic 12 - 07:37». Ninguna nombra la saga.
Base común: «YouTube thumbnail, 16:9, that looks like a real screenshot of a 1996 Nintendo 64 3D platformer game: low-poly geometry,
blurry bilinear textures, bright saturated colors… No characters, no people, no logos. Spell exactly …; no other text».
1. `miniatura_ab/ab_1_pastel.jpg`: pastel gigante low-poly flotando como nivel, plataformas, moneda, marco dorado de cuadro, bordes
   en píxeles, sello «BORRADO», texto «ERA UN NIVEL» (#7 del video).
2. `miniatura_ab/ab_2_codigo.jpg`: castillo blanco de techos rojos con la mitad derecha deshecha en malla verde y código hexadecimal,
   sello «BORRADO», texto «EN EL CÓDIGO» (completa al título «Mario 64 escondía…»).
3. `miniatura_ab/ab_3_fuego.jpg`: bola de fuego low-poly volando hacia la cámara en el patio del castillo, sello «BORRADO»,
   texto «TENÍA FUEGO» (#3 del video).
Subidas a Studio > Experimentos A/B > Solo miniatura (las 3 nuevas; la de la llave fuera).

## 12-dic-2026 (tarde): v2 VIGENTE — escena ENTERA en Flow, sin PIL (el usuario: «salen feas»)
- Retirada la de Mario pegado con PIL (`salida/_v1_pegado/miniatura_con_mario.jpg`) y BORRADO el experimento A/B de las 3 planas
  (pastel/código/fuego; llevaba horas, sin datos). Misma receta que oot_borro: un OBJETO protagonista que Flow acepta.
- Nano Banana 3 x2, 16:9, sin ingredientes, proyecto Flow «dic 12 - 07:33». Prompt: salón de la mansión embrujada de noche, luz
  de luna morada, velas flotando, telarañas; cartucho dorado con estrella amarilla agrietado sobre pedestal de madera; la llave
  dorada sale del cartucho deshaciéndose en píxeles rojos y negros; sello «BORRADO»; píldora «1996»; sin personajes ni fantasmas.
- El título «LO BORRARON» la dejaba gemela de oot_borro → «Editar»: «SIGUE AHÍ» (la llave sigue en el cartucho = gancho del video).
- Idiomas con «Editar» encadenado: EN IT'S STILL THERE/DELETED · PT AINDA ESTÁ LÁ/APAGADO · AR ما زال هناك/محذوف ·
  ID MASIH ADA/DIHAPUS · RU ОНО ВСЁ ЕЩЁ ТАМ/УДАЛЕНО. Crudos `miniatura_v2/flow_*.jpg`; salida/miniatura*.jpg 1280x720.
- Subidas en Studio (principal + 5 idiomas), comprobadas al recargar. ID y RU no tenían título (doblaje falló): se les puso
  «Super Mario 64: 12 hal yang DIHAPUS Nintendo» y «Super Mario 64: 12 вещей, которые Nintendo УДАЛИЛА».
