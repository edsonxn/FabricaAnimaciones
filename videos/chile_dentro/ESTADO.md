# ¿Qué pasa DENTRO de ti si comes el chile MÁS picante? — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: kuriox · PRUEBA de 30 s del estilo nuevo (no se sube; si gusta = gancho del largo)
- estilo: acuarela pintada a mano por código (la del cachalote) + vara de calidad §R75 → docs/estilo_acuarela_pincel.md · docs/estilo_kuriox_caricatura.md · ejemplo: videos/chicle_dentro/ (largo horizontal)
- etapa: PRUEBA lista (salida/chile_dentro_PRUEBA_30s.mp4, mandada por Rayo 14-dic 08:42) · espera su visto bueno
- siguiente: render en la fila (video --procs 4 + mux) → salida/chile_dentro_PRUEBA_30s.mp4 → Rayo

## Sesiones
- alias: «la prueba del chile», «la prueba de Kuriox», «chile_dentro»
- pedido (14-dic): «hacer el estilo del video del cachalote… prueba de 30 segundos con un tema que funcione para el canal; producirlo, mandarlo por Rayo y meterlo al carrusel».
- tema elegido con datos: métricas 90 d (14-dic) → «¿qué pasa DENTRO de tu cuerpo si…?» en acuarela retiene 42,5 % (chicle) vs 14 % del kit plano (útiles).
- voz: Marto (ojGau167OE7nUATM1xDa), la del canal desde el 8-dic.

## Hecho
- guion de 4 frases (gancho) · voz ElevenLabs 26 s (90 créditos; «Kuri» rechazado 1 vez → ALIAS_QA) · tiempo 28,64 s
- `piezas_chile.py`: mano nueva (2 rondas en `previews/prueba_mano.jpg`), brazo IK, Pepper X, jalapeño, llamas en capas, cocina
- plano_a (cocina → mordida → Scoville → reacción → horno) y plano_b (congelado → termómetro 37 °C → ¡ENGAÑO! → lengua → Kuri se mete); 2-3 rondas de hoja cada uno
- tiras de movimiento: `previews/movimiento_mordida.jpg`, `movimiento_salto.jpg` (§R75)
- SFX 100 % sintetizados (49 eventos) · música de la biblioteca `chicle_dentro__lyria_tramo3` · mezcla −14,6 LUFS, voz +10,7 dB

## Falta
- [x] render + mux + Rayo · [ ] su visto bueno (si gusta: guion del largo con esto de gancho)
