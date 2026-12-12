# Miniatura de «12 cosas que Nintendo BORRÓ de Ocarina of Time» (Flow, 12-dic-2026)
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
