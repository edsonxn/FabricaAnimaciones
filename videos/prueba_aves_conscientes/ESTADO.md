# prueba_aves_conscientes — EXPERIMENTO sin canal (30-nov-2026)

Tema: «¿Cómo sería el mundo para un animal que cobrara conciencia?» — serie por animales, empieza con aves que viven junto a humanos
(paloma, cuervo, zanate/gorrión, golondrina/colibrí). Si le gusta → canal nuevo.

## Decisiones
- Guion (lo eligió Claude): monólogo interior de una PALOMA consciente, 1.ª persona, humor seco; cada bloque = un sentido o
  costumbre que nosotros no tenemos; tramo de cuervos «etnógrafos» (máscaras de la U. de Washington). ~7-9 min.
- Estilo visual: el usuario elige entre 5 MUESTRAS (10-15 s c/u), mandadas por Rayo.

## Muestras visuales
1. `m1_ojos_paloma` — POV sensorial: cabeceo hold-and-thrust, panorámica ~340° con punto ciego, conmutador UV.
2. `m2_camara_trampa` — cámara trampa IR (ráfagas de 3, fecha/hora, grano) + fichas de campo del cuervo.
3. `m3_partitura` — espectrograma real (zanates vs. tráfico) animado por código.
4. `m4_basura` — stop-motion de un pájaro hecho de basura urbana (variantes de Flow a 6-8 fps).
5. `m5_vitral` — vitral emplomado con luz que pasa, polvo y brillo por pieza.

## En curso
◐ RONDA 2 (30-nov tarde): el usuario RECHAZÓ las 5 muestras de fotos/Flow animadas («ninguno me atrapó») y pidió
  ANIMACIÓN HECHA POR CÓDIGO, dinámica y entretenida (sin reciclar el papel3d del dengue). Investigación (subagente):
  lo que atrapa = personaje que ACTÚA (cabeceo real de paloma hold-and-thrust, resortes, squash&stretch, pausa cómica,
  cámara a altura de banqueta, cortes a reacción), no el filtro. Plan: motor three.js propio en codigo/ (paloma
  procedural con rig) + estilos distintos: A toon+contorno · B tinta cómic · C pixel art · D arcilla SDF (raymarching)
  · E pintura (Kuwahara) — cada una con escena, cámara y gag propios. Render: codigo/render.py (contrato render3d).
- ✔ A «La concha» (caricatura 3D toon + contorno, 16,7 s, muda con SFX + marimba): codigo/a_toon.js + paloma.js
  (rig propio) · render `python codigo/render.py a_toon` (16-54 s) · mezcla `python mezcla_a.py` · SFX en sfx/
  (sfx_a.py: 13 de ElevenLabs cuenta 3 — cuenta 1 sin créditos, cuenta 2 con pago pendiente) → enviada por Rayo 14:06.
- ✔ B «El coleccionista» (tinta de cómic a 15 cps, 13,6 s): codigo/b_cuervo.js + codigo/tinta.js (Sobel prof.+normales,
  negro sólido con líneas interiores en papel, tramado por luz, líneas que hierven) · sfx_b.py · mezcla_b.py →
  salida/muestras_codigo_rayo/B_comic_tinta_el_coleccionista.mp4 — mandada por Rayo 14:24. Lecciones: aleteo a 15 cps
  con frecuencia 15/4 o 15/2 (si no, se congela); máscara de ruido en el tramado = confeti feo; cuervo oscuro = negro
  sólido + líneas interiores claras; nunca cabeza negra contra fondo negro (tinaco).
- ✔ C «Nivel 1-1: el mercado» (pixel art de plataformas, 15 s): codigo/c_zanate.js + codigo/pixel.js (render 320×180,
  paleta fija de 24 colores + Bayer 4×4, contorno 1 px por profundidad, HUD con fuente 5×7 propia) · sonido_c.py
  (efectos y cumbia chiptune SINTETIZADOS por código) + sfx_c.py (canto real del zanate, ElevenLabs cta 3) · mezcla_c.py
  → salida/muestras_codigo_rayo/C_pixel_art_nivel_1-1_zanate.mp4 — mandada por Rayo. Lecciones: CanvasTexture con
  flipY → muestrear (p+0.5)/res sin invertir; sombras solo en el piso (en fachadas confunden); cámara no sube hasta
  que se vio el golpe.
- ✔ D «La parvada» (óleo en movimiento, 13,8 s): codigo/d_parvada.js + codigo/pintura.js — 150 palomas con boids
  (separación/alineación/cohesión + corriente alrededor del kiosco, instanciadas), la blanca toma el lugar de una real
  y luego se sale; pintura = Kuwahara 8 sectores (base) + PINCELADAS instanciadas en 3 capas (Hertzmann/Meier: color de
  la base, orientadas al contorno, cerdas, re-sembradas cada 3 dibujos = «hervor» de Loving Vincent) + empaste y lienzo
  · mezcla_d.py (todo reutilizado, 0 créditos) → salida/muestras_codigo_rayo/D_oleo_la_parvada.mp4. Lecciones: el
  Kuwahara SOLO parece 3D suavizado y el ruido previo hace vetas de madera → lo que hace «óleo» son trazos visibles;
  el héroe en una parvada debe seguir a un ave real (el centroide cae en el hueco del arco); teleobjetivo lejos para
  que la parvada que aterriza no tape al héroe; árboles fuera del eje de cámara (TH_C ± π/9).
- Ronda 1 (rechazada, queda de referencia): salida/muestras_aves_rayo/ (5 mp4 + 0_comparativa.jpg), Rayo 30-nov 12:59.
- Fuentes Flow: proyecto «nov 30 - 12:00» (flow.google.com/project/12220cb2-…); 0 puntos (Nano Banana 2.1 x2).
- Lecciones: render por numpy a 1080p → precalcular todo lo estático (UV, máscaras); m1 bajó de 17 min a 3,5 min.
  En el navegador integrado las URL firmadas se capturan con un gancho XHR (window.__urls) en vez de leer cada batchexecute.
  La pose «alas abiertas» falló 2 veces en Flow con ingrediente; las de mirar/picotear salieron consistentes.

## Sesiones
- 30-nov: propuestas (5 conceptos) → el usuario pidió 5 muestras visuales por Rayo.
- 30-nov tarde: ronda 2 por código: A toon, B tinta, C pixel art, D óleo → las 4 por Rayo; espera que elija. «continúa el video prueba_aves_conscientes»
