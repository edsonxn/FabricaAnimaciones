# Investigación — SKYRIM con IA en tiempo real (1-dic-2026)
La voz NO cita fuentes (R22); cada dato se ve en pantalla desde su fuente (regla de oro 9).

## Lo nuestro
- Grabación OBS `E:\videos grabados\2026-12-01 13-34-02.mp4` (5:40, 1080p30, una pista mic+juego, −35,4 LUFS).
- Prueba técnica sin nombre del dueño del canal (D:\EddaSkyrim; NUNCA «Edda» en el video): plugin SKSE + puente Python → ElevenLabs Agents
  (LLM Claude Sonnet, TTS eleven_v4_turbo), streaming, interrupción, varias voces en la misma plática, labios, 6 herramientas
  (unirse_al_grupo, dejar_el_grupo, seguir, esperar, intercambiar_objetos, dejar_de_pelear) + 35 gestos (`crear_agente.py` ACCIONES).
  Contexto real que manda el juego (`puente/estado.json`): «Lugar: Posada El gigante dormido. Hora: 12:33. Salud de Crónicas: 100%.
  Embry está a 2 m… Personas cerca… Orgnar (voz Hombre, 6 m)…». Personalidad de Embry en `puente/personaje_embry.md`.
- Hecha el 30-nov-2026 entre 16:50 (.venv) y 23:09 (último cambio) = «en una tarde».
- Costo (`puente/gasto.py`, API de ElevenLabs): 22 pláticas, 61,3 min, 27 425 créditos (~447/min), LLM 0,59 USD. Plan Creator de la
  cuenta: 131 000 créditos/mes → 131 000 / 447 ≈ 293 min ≈ 4,9 h. Durante la grabación la cuenta llegó a 131 000/131 000 (renueva 16-dic).
- Latencias medidas en la onda (fin de la voz del jugador → inicio de la voz del NPC), sin cortes: 1,35 · 1,75 · 2,45 · 2,7 · 3,0 · 3,5 ·
  3,55 · 3,65 · 4,0 s → mín 1,35, máx 4,0, mediana 3,0. Lo más lento: el primer saludo al grupo (4,0); lo más rápido: al final (1,35, 1,75).
- Canal: «¿Jugar Skyrim con Inteligencia Artificial? Tutorial Paso a Paso…» 55 580 vistas; «¡Juega SKYRIM con inteligencia artificial en
  Menos de 15 Minutos!…» 48 608 (hace ~720 días; `canales/metricas/ideas/cronicas_tamriel.md`). 7 280 suscriptores al 30-nov.

### Segunda y tercera grabación (1-dic, afuera de la tienda; el usuario recargó 10 USD en la cuenta 4 = 55 000 cr)
- `E:\videos grabados\2026-12-01 14-09-38.mp4` (2:20) = modo LISTO (Sonnet 5.5, reasoning_effort null = el modelo pensaba): Gerdur tarda
  5,75 s («Necesitamos hablar contigo» 65,4 → 71,15); Dorthe y Frodnar > 5 s; «¿qué es esto?» sin respuesta. El usuario: «descartarlo, muy lento».
- 14:14 el mod pasa a modo RÁPIDO (`crear_agente.py --modo rapido`: Claude Haiku 5.5, reasoning_effort none, optimize_streaming_latency 4,
  micrófono en bloques de 50 ms en vez de 250 ms). Atajos `Modo rapido (Haiku).cmd` / `Modo listo (Sonnet).cmd` en D:\EddaSkyrim.
- `E:\videos grabados\2026-12-01 14-14-49.mp4` (8:59) = modo RÁPIDO, afuera (Alvor, Dorthe, Frodnar, Embry; Faendal NUNCA contestó).
  20 turnos medidos en la onda (scratchpad ondas3/ondas4.png): 1,0 · 1,1 · 1,25 · 1,25 · 1,3 · 1,3 · 1,35 · 1,45 · 1,45 · 1,5 · 1,6 · 1,6 ·
  1,6 · 1,65 · 1,65 · 1,73 · 1,75 · 1,8 · 2,0 · 2,35 s → mediana 1,55 s (la mitad que con Sonnet en la tienda, 3,0).
- Dichos del usuario en la grabación (a Claude): decir que esta prueba usa «un modelo más rápido, menos razonador, pero muy muy rápido»;
  idea para la siguiente versión: órdenes inteligentes por voz a los seguidores («ve y golpea a ese hombre», «siéntate allá», «ataquen al
  pollo»); meter las pláticas largas y fluidas TAL CUAL. Y (chat): no hace falta tarjeta de video, todo es en la nube: si te corre Skyrim y
  tienes internet, te corre el mod; el costo es el precio de la velocidad.

## El mundo
- Herika (Nexus SSE 89931): subida 26-abr-2023, «Created by Dwemer Dynamics»; hoy dice «THIS MOD IS NO LONGER SUPPORTED. Please checkout our latest overhaul: CHIM». https://www.nexusmods.com/skyrimspecialedition/mods/89931
- CHIM (Nexus SSE 126330): subida 02-sep-2024, DwemerDynamics, v3.5.1 (16-nov-2026). https://www.nexusmods.com/skyrimspecialedition/mods/126330
- Mantella: README «Speech-to-Text → LLMs → Text-to-Speech» (Moonshine/Whisper; Piper/xVASynth/XTTS); v0.14 del 21-abr-2026; grupos, mic interruption (v0.13 P3, 8-feb-2025), «20+ actions». https://github.com/art-from-the-machine/Mantella
- SkyrimNet: v1.3.1 estable (21-nov-2026), v1.4.0-rc1 (30-nov-2026); voz por micrófono (Whisper), grupo/susurro en el chat ESCRITO; por voz en grupo NO verificado → el guion NO lo afirma. https://github.com/MinLL/SkyrimNet-GamePlugin
- NVIDIA ACE (6-ene-2025, CES): PUBG Ally «Co-Playable Character», inZOI «Smart Zoi». https://www.nvidia.com/en-us/geforce/news/nvidia-ace-autonomous-ai-companions-pubg-naraka-bladepoint/
- Ubisoft Teammates (21-nov-2025): experimento jugable con IA generativa; FPS, órdenes por voz a Jaspar, Sofia y Pablo. https://news.ubisoft.com/en-us/article/3mWlITIuWuu0MoVuR6o8ps/ubisoft-reveals-teammates-an-ai-experiment-to-change-the-game
- Todd Howard, Kinda Funny Gamescast (18-feb-2026, `sX4rKpB97L4`, 50:08-50:16): «Estamos siendo increíblemente cautelosos… No la usamos para generar nada» (habla de Bethesda en general).

## Clips candidatos
- Mantella: Art from the Machine `UtvVn1TvNnA`; EpicChadGaming `2csdvIWC3TA`. SkyrimNet: `KCzU4EeYiM8`, `g1h8jmzASrk`, `eHyDAhKyQN8`.
- Herika: Dwemer Dynamics `NNFVyeTBYAU`, `rl3YU7Q88uw`. PUBG Ally `wEKUSMqrbzQ`. inZOI `Pk9z1upOj3U`. Teammates: charla NVIDIA `y6uBzRpqT3w`. Todd: `sX4rKpB97L4` 50:08.
