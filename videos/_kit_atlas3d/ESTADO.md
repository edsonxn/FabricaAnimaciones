# _kit_atlas3d — prueba del Kit ATLAS 3D (2-dic-2026)

Prueba de 89 s del kit nuevo (réplica de «Azeroth Mapped Out»): «¿Por qué Villa del Lago vive bajo asedio?» (Crestagrana, WoW clásico). NO es para subir; es la demo del motor. Doc: `docs/estilo_atlas3d.md`.

## Hecho
- Voz Johnny (cuenta 3), 10 frases, `voz/frases.json` con palabras de Whisper.
- 6 tomas 3D (`tomas.py` → `render/*.mp4` + anclas) y retratos (orco, gnoll, dragoncito).
- `montaje.py`: capa 2D anclada + OST Redridge/Estepas + SFX → `salida/kit_atlas3d_MASTER.mp4`.
- Entregado por Rayo para revisión.

## Animaciones nuevas
Losas con contorno real, regiones teñidas sobre el relieve, banderas que ondean, modelos del juego (caminan, vuelan, fantasma), corte lateral con luz morada, rastreador/diálogo/tooltip del juego, sellos, conector esquemático, tablero de cartas.

## Siguiente
- Esperar la opinión del usuario y rediseñar con estilo propio.
- SFX reales del juego (wow.export, pestaña de audio).
- Árboles menos rojos.

## Sesiones
- 2-dic: análisis de referencias, motor, prueba completa. Para retomar: «continúa el video _kit_atlas3d».
