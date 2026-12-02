# _kit_atlas3d — prueba del Kit ATLAS 3D (2-dic-2026)

Prueba de 80 s del kit nuevo (réplica de «Azeroth Mapped Out»): «¿Por qué Villa del Lago vive bajo asedio?» (Crestagrana, WoW clásico). NO es para subir; es la demo del motor, que se fusiona con el kit de Crónicas de Warcraft. Doc: `docs/estilo_atlas3d.md`.

## Hecho
- **v1 (2-dic):** voz Johnny, 89 s, 6 tomas, entregada por Rayo. El usuario la revisó: interfaz poco fiel, losas sin textura, cambio de mapa brusco, Bolvar transparente, gnolls morados, cámara temblorosa.
- **v2 (2-dic):**
  - Voz «Remy Eleven» (la del canal, cuenta 3), 10 frases, `voz/frases.json` con palabras de Whisper.
  - Mosaico 8K con el mapa ORIGINAL en losas y minimapas.
  - Empalme A→B en el mismo encuadre cenital: no se nota el cambio de mapa.
  - Modelos con textura real: Solomon, Gath, gnolls Pielsombra, orcos, Morganth, Bolvar, dragoncitos, casas de Villa del Lago y Ventormenta (WMO).
  - Cámara con curva monótona, sin sacudidas, y polvo y tierra cuando sube el terreno.
  - `montaje.py` → `salida/kit_atlas3d_MASTER.mp4`.

## Animaciones nuevas (v2)
- Interfaz del juego: ventana de misión con retrato y Aceptar/Rechazar, carta + tooltip que vuela a su lugar, medallón de PNJ con placa, insignia «HOY · WOW: FOREVER», rastreador de capítulos con rayas, tarjeta de capítulo en pergamino, rótulo de zona con etiqueta roja, cartel de «SE BUSCA».
- En 3D: anillos de polvo con trozos, orcos en marcha por parejas, bandera que se levanta, dragoncito que cruza.
- Del v1 quedan las losas con contorno real, las regiones teñidas, el corte lateral, los sellos, el conector y el tablero.

## En curso
- ◐ **v4 = Crestagrana REAL en las tomas B y F** (lo pidió el usuario: «exportar el mapa completo… fusionarlo con el kit actual»).
  - Hecho:
    - `wx/mundo/crestagrana.glb`: las 12 casillas, 132 MB, armadas con `nucleo/atlas3d/mundo_glb.py`.
    - La capa `mundo` de `atlas.js` lleva `marco` = WorldMapArea, así que el mundo cae EXACTO sobre el mapa de papel.
    - La toma B empieza en el papel, que se desvanece mientras crece el mundo real. Solomon queda frente al ayuntamiento real, los orcos bajan seguidos desde arriba, Gath está frente al portón real del fuerte y los gnolls en los claros junto a la Torre de Ilgalar.
    - La toma F usa el mismo mundo de noche.
    - `tomas.py` tiene `MUNDO = True`; con False vuelve el papel.
  - Falta: renderizar B y F, `montaje.py`, mandarlo por Rayo y hacer el commit (solo el código, nunca `wx/`).
- v3 entregada por Rayo (casas aplanadas, Petravista arriba del cerro, orcos de frente) y commit hecho.

## Siguiente
- Esperar la opinión del usuario.
- Propuesta: Onyxia como el dragón negro grande (Lady Prestor ↔ la negación de Bolvar).
- Los ojos de los humanos HD salen blancos: hay que buscar la textura de ojos en wow.export.
- SFX reales del juego (wow.export, pestaña de audio).

## Sesiones
- 2-dic: análisis de referencias, motor, prueba v1.
- 2-dic (tarde): v2 con todo lo que pidió. Para retomar: «continúa el video _kit_atlas3d».
