# _atlas_albion · prueba de 30 s de un canal de Albion Online (Ajolote, 24-dic-2026)
DEMO en inglés, 1080p. El canal NO existe; no se publica ni se sube. Contrato radical por encargo: tope 200 mil tokens de salida o 4 puntos semanales.
Al empezar: semanal 16 %, 5 h 2 %, salida 1 016 tokens.

## TERMINADO (25-dic-2026) · v2, detalles de Edson (es la vigente)
- **MASTER:** `salida/albion_prueba_30s_MASTER.mp4` · 31.95 s · -14.2 LUFS, pico -1.5 dB · Whisper: guion completo. La anterior quedó en `salida/albion_prueba_30s_MASTER_v1.mp4`. Gasto acumulado: 270,772 de 280 mil.
- **Armas:** los 8 guardias con las manos vacías y su arma del juego a la espalda; al abrirse el hoyo voltean y se llevan las manos a la cabeza. También el portero: recibía a los novatos con la espada en la mano y la voz dice que era un gremio amistoso.
- **Ciudades:** `calibra.py` ancla Caerleon y las dos estrellas pintadas en el mapa (portales de Bridgewatch y Lymhurst): escala 1.376 × 1.785, error < 1 px, 99 % de las zonas en su bioma (33 % por azar). La textura llega solo hasta y = 101.5 del mundo, NO hasta 408: entran Arthur's Rest, Merlyn's Rest, Bridgewatch Portal y Lymhurst Portal; quedan fuera Morgana's Rest y los portales de Thetford, Martlock y Fort Sterling. Rótulos 2D en `letras.py`, pegados al ancla de cada cuadro.
- **Nitidez:** cámara 13-17 % más lejos al inicio y al final; sin detalle inventado.
- **Alfombra y piso:** tinte `_Tint` leído del material: alfombra (.331, .08, .08), losa (.8, .667, .706). El brillo es ajuste NUESTRO: la losa va × 2 y la alfombra × 1 (con × 2 salía rojo vivo). El fondo del retrato final se recoloreó a rojo.
- **Revisor aparte** (hoja + guion con tiempos): ✔ sin fallos que bloqueen; la alfombra se bajó después de su revisión y se comprobó en el MASTER. Menores sin tocar: llama de la antorcha corrida a la izquierda (26 s), llamas de candelabro algo despegadas, oro muy amarillo en los cofres, fila alta de íconos cortada (~21 s), el letrero de la cifra tapa los pies de un guardia (3.8 s).

## ETAPA 2 (v1)
- **MASTER:** `salida/albion_prueba_30s_MASTER.mp4` · 31.95 s · 1080p30 · -14.2 LUFS, pico -1.5 dB · sin negros · Whisper sobre la mezcla final: guion completo («Outlands» lo oyó «Outlets» el modelo chico; la toma de voz sola dio 0.99).
- Edson: «Sí, rehazla» y tope de 240 mil tokens de salida. Gasto al cerrar: 235,933.
- **Del juego:** 18 personajes, sede de gremio T6, murallas, torres, portón, cofres, plata, alfombras, estantes, árboles, cactus, rocas, texturas del suelo y risco, mapa del mundo (512 px ampliado a 4K) e íconos.
- **Nuestro:** poses y animación, forma del trozo de terreno, letreros, nota y daga, llamas, luces, cielo, bruma, música y efectos. Tono de alfombra, costales y plata puestos a ojo.
- **Revisor aparte:** 1.ª pasada ✘ con 6 fallos; corregidos; 2.ª pasada ✔. Revisión pre-render ✔ T1.
- **No hecho:** crítico a ciegas viejo contra nuevo (sin tokens; nunca hubo MASTER viejo).
- **Rehacer:** `mapa_real.py` → `atlas/toma.py` → `cuadros.sh` (cuadros) o `render_master.sh` (MASTER), dentro de `turno.py`. Modelos en C:/FabricaPesados/albion, fuera de git.

## Historial
**(24-dic, ya resuelto) Edson rechazó el aspecto.** Sus palabras: «el ajolote hizo un kit que no parece a juego de albion debes usar objetos reales de albion para el mapa y personajes eso parece una caricatura random».
- **Rechazado:** el mapa dibujado por nosotros y los personajes/objetos low-poly de `nucleo/atlas3d/albion/albion.js`. No se renderiza ni se pule más. No existe MASTER.
- **Se conserva:** guion con fuentes, voz `zane3`, 8 efectos, música, mezcla (`audio.py`), letreros (`letras.py`), tiempos (`T` en `atlas/toma.py`) y la dirección de cámara. Nada borrado.
- **Cómo quedó:** dos tandas de cuadros vistas (`previews/_c1.jpg`, `previews/_c2.jpg`; con letreros `_rev_a.jpg`, `_rev_b.jpg`). Revisor aparte: ✘, 4 correcciones; hechas en el código, nunca vistas. La tercera tanda (`atlas/c3`) se retiró de la fila sin correr.
- **Gasto:** 120 407 tokens de salida al parar, del tope de 200 mil (60 %).
- **ETAPA 1 (24-dic, noche): modelos REALES.** Edson lo decidió avisado del riesgo de cuenta (`INVESTIGACION.md` § «Modelos reales») e instaló el juego. Herramientas en `C:/FabricaPesados/albion/` (fuera de git): `indice.py` (100 511 nombres → `indice.json`), `pmsh.py` + `personaje.py` (armaduras de `CustomMeshes`, formato sin cifrar ya descifrado: malla, pesos, 30 huesos), `saca.py lista.json` (prefabs y texturas de `resources.assets` → `glb/`, `tex/`), `glb.py`, `ref/` = 11 capturas oficiales de Steam. Los `GameData/*.bin` vienen cifrados: NO se tocan.
- **ETAPA 1 TERMINADA (25-dic):** hoja `previews/_reales.jpg` (modelos reales en el Atlas junto a capturas oficiales). Módulo `nucleo/atlas3d/albion/muestra.js`, toma `atlas/muestra.py`; los GLB se leen por el enlace `modelos/` → `C:/FabricaPesados/albion` (fuera de git con `.git/info/exclude`).
  - Salieron: 3 personajes T8 (placas set 1, cuero set 3, tela set 2), sedes de gremio t4/t6/t8, 3 árboles + roca + suelo + riscos de estepa «dead», puerta de castillo de bosque «dead» (extraída, sin ver en el Atlas), 2 cofres, mapa del mundo plano (512×1024) y 3 mapas de zona (1024).
  - Flojo: el mapa del mundo EN 3D (captura `s02`) no salió, en el índice solo está su sombreador `shader/albion/worldmap/continent`; el plano se ve borroso de cerca (reescalar). Los riscos son piezas para encajar: sueltos se ven huecos y todavía no sirven. La espada atraviesa el suelo (posar la mano). Personajes en pose fija, sin animar.
  - Color: tinte del material × 2 en gamma (`TINTE` de `muestra.js`) SUPUESTO por parecido con las capturas, no leído del sombreador. En la roca el alfa/tinte es a ojo. `bri` 1.7 y 2.4 salen iguales a la vista.
  - Gasto: 161 mil acumulados (41 mil en la ETAPA 1). Quedan ~39 mil del tope de 200 mil.
- **ETAPA 2 (rehacer la toma con estas piezas): NO empezada, no cabe en lo que queda.** Cotización estimada, no medida: 60-75 mil tokens → ampliar el tope a ~235 mil. Se conservan guion, voz, tiempos y audio.
  - ✔ personaje de placas T8 armado y posado (`glb/pj_placas.glb`), falta su textura · ◐ `saca.py lista1.json` formado en `turno.py` (log `saca1.log`): sede de gremio T4/T6/T8, árboles y riscos de estepa «dead», suelo, cofres, mapa del mundo.
  - Sigue: GLB en el Atlas junto a capturas → `previews/_reales.jpg`.

## Guion final y fuente de cada hecho
| Frase | Fuente | Qué NO consta |
|---|---|---|
| In 2020, an Albion guild lost over a billion silver. Nobody drew a sword. | [M] [B] [P]: más de mil millones de silver en objetos; robo desde dentro, sin pelea | la cifra es la que contó quien robó: en pantalla «REPORTED VALUE» |
| These are the Outlands. Die here, and you lose everything you carry. | [K] [F]: zonas negras = «full loot», se pierde equipo e inventario | las ciudades de descanso son zona segura |
| So players build guilds. And guilds fill vaults. | [B]: el botín salió de los almacenes del gremio | si fueron bóveda, cofres o isla: por eso «DRAMATIZED» |
| Fricks was a friendly one. New players, welcome. | [B]: gremio amable con novatos | dónde tenía su base: no se afirma |
| One member earned their trust, all the way to officer. | [M]: subió poco a poco hasta oficial | cuánto tardó: no se dice |
| Then the loot began to disappear. | [M] [B] [P] | el modo exacto |
| The thief left a note: it was the plan all along. | [M]: nota en Discord diciendo que estaba planeado | es lo que dice la nota; en Reddit hay quien cree que fue venganza |
| In Albion, the deadliest weapon is trust. | remate nuestro | – |

- [P] Massively OP, 10-sep-2020: <https://massivelyop.com/2020/09/10/albion-online-player-steals-an-in-game-billions-worth-of-assets-from-a-guild-in-a-self-described-long-con/>
- [M] mein-mmo, 11-sep-2020: <https://mein-mmo.de/en/player-sneaks-into-mmorpg-guild-when-everyone-trusts-him-he-coldly-robs-them,546470>
- [B] MMOBomb, 11-sep-2020: <https://www.mmobomb.com/news/albion-online-player-loots-guild-proper-gameplay-bannable-offense>
- [K] Keengamer: <https://www.keengamer.com/articles/guides/albion-online-everything-you-need-to-know/section/20-albion-online-black-zone-roaming-best-activities-and-tips/>
- [F] Albion Free Market: <https://albionfreemarket.com/articles/view/albion-online-guide-to-zones-and-flagging>

## Voz
**Zane - Calm, Suspenseful Storyteller**, `G4MBEL8urIiRY12lcDzS`, `eleven_v4_turbo`, cuenta 4, estabilidad .5, semilla 23 (`voz/zane3`). Whisper: inglés 0.99, texto completo. Descartadas: zane2 (otra toma), verdict2 (menos grave), markvale.

## Qué es oficial y qué es nuestro
- **Oficial:** 21 íconos en la maqueta (`render.albiononline.com`); posición, nombre, bioma y salidas de las 418 zonas (`ao-data/ao-bin-dumps`).
- **Nuestro:** el dibujo del mapa (`mapa.py`), todo el 3D (`nucleo/atlas3d/albion/albion.js`), el estandarte «F» (no es el emblema real de Fricks), letreros.
- **Música:** Lyria propia `er_miquella_atrocidades__lyria_tramo5` (biblioteca de la Fábrica). Efectos: 8 nuevos de ElevenLabs (170 créditos) y biblioteca.

## Decisiones sin el usuario
- Infiltrado con «they», sin apodo; nota sin texto literal (solo garabatos y «LONG CON», término de la prensa).
- Mapa propio: el sitio oficial responde 403 y no se fuerza.
- Sin clips del juego: para gameplay puro habría que pedir permiso o grabarlo; en 30 s la maqueta cuenta la historia entera.

## Modelos 3D reales del juego: lo que dice el contrato
Leído en la EULA de Steam de Albion Online (Sandbox Interactive): <https://store.steampowered.com/eula/761890_eula_0>, texto comprobado directamente el 24-dic.
- **§4.2.2:** uso comercial del servicio prohibido salvo lo que permitan los términos o las reglas del juego; promocionar el juego en YouTube, Twitch y similares SÍ está permitido, y pueden retirar ese permiso cuando quieran avisando por escrito.
- **§13.2:** prohíbe copiar o modificar el juego, entero o en parte, más allá de lo necesario para usarlo bien; prohíbe subir contenido protegido sin derecho; y el contenido propio del usuario solo se puede reproducir si no lleva partes del juego. Esto último choca en apariencia con §4.2.2: conviene que Sandbox lo aclare por escrito.
- **§13.3:** prohíbe usar programas que permitan «data mining» o que capturen datos del juego. Extraer modelos con AssetStudio/AssetRipper cae de lleno aquí; el castigo previsto es sobre la cuenta (§14, bloqueo y cierre). Antes se había anotado solo §13.2: quedaba corto.
- Ojo: las posiciones de zonas (`ao-data/ao-bin-dumps`) también salen de datos extraídos por terceros.
- **Técnica (sin probar):** juego Unity; cliente de Steam 761890 + AssetStudio/AssetRipper → GLB. `albion.js` acepta un GLB por pieza en `modelos` (torre, tienda, barril, cofre), conectado y sin probar.
- **Permiso:** press@albiononline.com o support@albiononline.com.
