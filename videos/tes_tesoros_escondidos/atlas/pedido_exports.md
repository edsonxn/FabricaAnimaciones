# Pedido de exports — tes_tesoros_escondidos (9-dic-2026)

`nucleo/atlas3d/pedido_exports.py` solo conoce zonas de WoW (wow.export + biblioteca.py). Skyrim NO tiene exportador
en la Fábrica (estilo_atlas3d §10): no hay mundo real ni modelos GLB del juego → **pedido vacío, nada que exportar**.

Lo que se usa en su lugar (§10.1, igual que `_atlas_tamriel`):
- Papel: `videos/_atlas_tamriel/mapas/skyrim_8k.jpg` (UESP SR-map-Skyrim ×4, letras originales intactas).
- Losas de comarca: contornos de las fronteras rojas del propio mapa (`atlas/comarcas.py` → `comarcas.json`).
- Puntos: coordenadas UESP (`atlas/coords.py` → `coords.json`, ajuste afín sobre los 9 escudos de capital).
- Figuras/objetos: pegatinas 2D con CARA de `videos/tes_tesoros_escondidos/pegatinas/` (medallones, tarjetas).
- Solstheim no sale en el papel de Skyrim: p5 usa su propio mapa (UESP) o «isla de papel» (§9.5).
