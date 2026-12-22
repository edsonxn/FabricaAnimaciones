# «Los verdaderos amos» · prueba de novela de lore de WoW (Ajolote, 21-dic-2026)
Encargo del camarada Edson: variante con historias de lore en forma de novela, personajes actuados con el kit 3D, prueba de ~25 s con
escenarios, pláticas, combates y ciudades. Es una PRUEBA: no hay canal, no se sube y nada del kit cambia si no la aprueba.

## La historia (una sola, tres causas encadenadas)
Un orco Roca Negra confiesa quién lo manda → el magistrado Solomon lleva la noticia a Ventormenta → Bolvar pide pruebas y mira a Lady
Prestor → Prestor, sola, proyecta la sombra de lo que es.

**Fuente:** misiones «The True Masters» 4183-4186 y «Messenger to Stormwind» 120-121 (classicdb.ch, warcraft.wiki.gg). Real: el Vuelo Negro
controla a los Roca Negra; Solomon suplica tropas; Bolvar contesta «Dragons? Impossible!», pide pruebas y remite a Lady Prestor; Katrana
Prestor es Onyxia disfrazada.
**Dramatización:** Solomon va en persona (en el juego la carta la lleva el jugador); la confesión del orco; todas las líneas salvo la de
Bolvar; la sombra de dragón (solo la ve el espectador: en la historia nadie lo sabe todavía).

## Decisiones sin el usuario
- Dura ~30 s y no 25: con seis líneas de diálogo, recortar más quitaba las reacciones.
- Voces de la biblioteca pública de ElevenLabs (nada de clones ni Zabra), en `voces_elegidas.json`; el orco, medio tono y pico más grave.
- Música y efectos del cliente del juego (wow.export). Los rugidos son los del dragón genérico: Onyxia no tiene carpeta propia de sonido.
- Los labios no tienen formas por letra: la quijada sigue el volumen de la voz.

## Archivos
`toma.py` (dirección) → `villa|entrada|trono|noche.json` · `voces.py`, `procesa_voz.py` → `audio/voz`, `voz.json` · `mezcla.py` ·
`montar.py` → `salida/` · `prueba.sh` (cuadros sueltos en turno) · motor: `nucleo/atlas3d/capas_novela.js`, `novela.py`, `recorta_wmo.py`

## Revisión pre-render (revisor aparte, Opus, `docs/revisor_atlas.md`)
- Vuelta 1 (r1): villa ✗, entrada ✗, trono ✗ → sombras, caída del orco, distancia de la pelea, vacío bajo la muralla, miradas.
- Vuelta 2 (r2/r3): noche ✔; villa ✗ (boca del orco fuera de cuadro), entrada ✗ (agua plana), trono ✗ (guardias del fondo) → corregido.
- Vuelta 3 (r4/r5): **revisión pre-render ✔ villa · ✔ trono · ✔ noche**. Menores que se quedan: 16,4 asoma la hombrera de Bolvar; el ala de la sombra se funde con el arco.
- Vuelta 4 (r6): **✔ entrada**, con las cinco estatuas del Valle de los Héroes (modelos `statue*.m2`, posición y giro de `stormwind.wmo`).

## Render 1080p (RTX 4060)
villa 258 cuadros en 508 s · trono 396 en 63 s · noche 153 en 28 s · entrada 51 en 15 s = 858 cuadros en 614 s (~10 min).
**Por qué la villa tardó tanto:** es Villa del Lago casi entera: 7 859 piezas sueltas y 1,2 M de triángulos (el trono: 67 piezas y 43 mil), dibujadas 16 veces
por cuadro (`pro` muestras=16), más 5 faroles con luz. La GPU no registró otro trabajo encima (`guardian.log`). No es por ser exterior: Ventormenta también lo es y va a 0,29 s
por cuadro. Se bajaría recortando lo que no sale en cámara y juntando mallas por material; sin probar.

## Comprobado en el MP4 (`salida/los_verdaderos_amos_PRUEBA.mp4`, 30,2 s, 1920×1080, 30 fps)
- Hoja de toda la duración: `salida/hoja_cuadros.jpg`. Sin negros ni congelados salvo el «Continuará…» del final.
- Whisper large-v3 sobre la mezcla final: las seis frases, palabra por palabra. Voz 17,5 dB sobre la música; -14,3 LUFS, pico -2,3 dBFS.
- Crítico sin contexto (vio cuadros cada 0,5 s y leyó las frases; no oyó el audio): contó la historia completa y acertó quién dice cada frase; vería el siguiente.

## Flojo (sin arreglar)
- 0-4 s: la pelea empieza lejos, no se sabe qué está en juego y el golpe que derrota al orco no se ve claro. Es el gancho y lo más débil.
- 10,8-13,5: Solomon parece enojado más que desesperado, no pide tropas y su cuerpo es de forzudo (el modelo del juego).
- 16-20: la cara de Prestor sale neutra: el modelo no tiene gestos de malicia; empezar más cerca y con la reacción de Bolvar.
- 10,5: Bolvar y Prestor, tiesos esperando turno; salón sin guardias. · 23,5: falta un respiro que diga «más tarde».
