# Ajolote · jornada 2 del kit de reels de Juchipila (22:35 del 21-dic-2026)
Pedido: «metamos al ajolote a mejorar el kit 3d de estos videos de juchipila». Tope 3 puntos / 120 mil tokens de salida. Inicio: semana 8 %, sesión 263,127 de salida.
**Diagnóstico** (hoja `previews/heli.jpg` = `jch_monreal_heli`, el reel cuyo tono SÍ le gusta, y `videos/jch_feria_2027/previews/f3d_hoja.jpg`):
1. Maqueta del cañón (Blender): relieve real pero beige y pelón (saturación 0.27), sin árboles, casas ni sombras de nubes; pueblos = letrero acostado y cortado.
2. Helicóptero y carro diminutos: el protagonista no se ve en celular. Carretera = gusano naranja.
3. Plató Feria: vivo pero genérico, no es Juchipila. Boletín y comentarios = tarjetas planas 2D sobre video borroso.
**Plan:** `nucleo/face3d/canon.js` = plató «Cañón»: relieve real + ruta OSRM en three.js, vegetación, pueblos con casas e iglesia, letreros de carretera de pie, camioneta y helicóptero GRANDES, baches, y utilería de burla (boletín en espectacular que se agrieta, listón, atril). Opt-in; feria.js intacto.
**Prueba:** misma frase real de `jch_monreal_heli` (ruta + aire: «…la carretera se ve preciosa») vieja contra nueva → crítico a ciegas.
En paralelo: 2 subagentes investigan Morena → `docs/analisis_politico/2026-12-21_{zacatecas,federal}.md` → análisis + guion EN TEXTO (no producir sin su sí al tono).
**Resultado (23:15):** crítico a ciegas (`previews/critico_{A,B}.jpg`, A = nuevo): gana el nuevo «con claridad». Arreglos posteriores hechos: sello en renglón libre, 162 km (OSRM/línea recta de `jch_monreal_heli/guion.py`), letreros lejos de la camioneta, helicóptero más centrado. El «185/190» era el contador a medio subir. Render mudo de `canon` y `llegada` en la fila (`_render.log`). Recibo en `docs/ajolote_contratos.md`. CERRADO salvo mirar ese render.
