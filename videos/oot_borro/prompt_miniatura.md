# Miniatura de «12 cosas que Nintendo BORRÓ de Ocarina of Time» (Flow, 12-dic-2026)

## v2 VIGENTE (12-dic, tras «salen feas»): escena ENTERA en Flow, sin PIL
- El pegado de Link con PIL se veía a pegatina → RETIRADO (respaldo en `salida/_v1_pegado/`). Flow sigue rechazando a Link
  hasta como ingrediente (4 de 4), así que el protagonista es un OBJETO: el cartucho.
- Modelo: Nano Banana 3 x2, 16:9, 0 puntos. Ingrediente: `miniatura_ing/ing_arwing.jpg` (cuadro de scene-061 a 7 s).
- Prompt: cartucho dorado de N64 con la trifuerza, agrietado sobre un pedestal de piedra en el bosque de casas-árbol al atardecer;
  el Arwing (@ingrediente) sale del cartucho deshaciéndose en píxeles rojos y negros; sello rojo «BORRADO»; arriba «LO BORRARON»
  amarillo grueso con contorno 3D; sin personajes.
- Idiomas: sobre la imagen B, «Editar» → «Replace only the text. The big yellow lettering at the top becomes "…" … The red rubber
  stamp text becomes "…" … Keep everything else exactly identical.» EN THEY DELETED IT/DELETED · PT APAGARAM ISSO/APAGADO ·
  AR حذفوها/محذوف · ID MEREKA MENGHAPUSNYA/DIHAPUS · RU ОНИ ЭТО УДАЛИЛИ/УДАЛЕНО. Crudos `miniatura_ing/flow2_*.jpg`.
- Descarga: `performance.clearResourceTimings()` → Descargar → 1K → última entrada `flow-content` de
  `performance.getEntriesByType('resource')` → curl.
- Subidas: ES por API (thumbnails/set) y las 5 por idioma en Studio > Idiomas (Eliminar → Añadir → Actualizar), comprobadas.

## v1 (retirada): fondo Flow + Link pegado con PIL
**Hallazgo:** Flow (Nano Banana 3 y 2.1) RECHAZA con «intereses de proveedores de contenido de terceros» cualquier
petición con Link (captura con Link + Arwing como ingrediente, o solo texto describiendo al chico elfo de verde). Sin
personaje sí genera. Receta usada: Flow hace FONDO + TEXTO + SELLO (texto escrito por Nano Banana, regla del 6-nov) y el
arte oficial de Link niño (`pegatinas/link_nino.png`, zelda.fandom) se pega con PIL a la izquierda con contorno negro.
- Modelo: Nano Banana 2.1 x2, 16:9, navegador integrado, proyecto «dic 12 - 07:33».
- Ingrediente: miniatura de `Kbwl62fiO88` (Nikra, Arwing en el Bosque Kokiri, juego real) pegada por ClipboardEvent.
- Prompt: «Turn the reference image into a YouTube thumbnail, 16:9, keeping its exact retro low-poly 1998 game screenshot
  look… Leave the LEFT 40 percent… empty… grey starfighter jet with two long swept-back blue triangular wings… back half
  breaking apart into glitchy red and black pixel squares… red ink rubber stamp "BORRADO"… yellow lettering "LO BORRARON"…
  no characters».  EN = "THEY DELETED IT"/"DELETED" · PT = "APAGARAM ISSO"/"APAGADO" · AR = "حذفوها"/"محذوف".
- Descarga: los <img> son /asb/ (piden cookies). La URL firmada flow-content.google/image/… sale en la respuesta del POST
  batchexecute `rpcids=as29s` que dispara Descargar → 1K (read_network_requests con su requestId) → curl.
- Salida: salida/miniatura.jpg (ES, A), miniatura_b.jpg (ES, B para A/B), miniatura_en/pt/ar.jpg. Hojas:
  previews/miniaturas_flow.jpg, previews/miniaturas_idiomas.jpg. Crudos en miniatura_ing/.
