# PLAN de las tomas Atlas — tes_builds_trampa (18-dic-2026, Gavilán)

Tema: «10 BUILDS de Skyrim tan rotas que parecen TRAMPA» (Profeta; sube mar 22-dic 18:03Z). Las tomas se dirigen con
`../timeline.json` real; la toma de PRUEBA con `_timeline_estimado.py` en cuanto `guion.py` esté congelado.
Estado: FASE 1 (infraestructura + modelos + relieve real de 3 lugares). Falta guion.

## 0. Cuota (§R64) — se fija con el timeline real
- Tamriel: Atlas 20-30 % (PISO 20 %), una toma en el primer minuto (gancho ~20 s), ≥ 60 % antes del 35 %, NADA después
  del 70 %. Tomas ≤ 20 s con clip entre ellas. 3D grande ≈ 5 % (≤ 8 %).

## 1. Formas YA usadas en el canal (no se repiten, §R58/U7)
- Las de `tes_recompensas_nunca/atlas/PLAN.md` §1 y `tes_parejas_nunca/atlas/PLAN.md` §1, más las de parejas: lazo_mara,
  eco_bucle, velo_verde, goteo_monedas, cara que asoma en casas, «TU CASA/SU CASA», cama fantasma, saco que cae,
  **«objeto real VIAJA de A a B» (4 veces en parejas: vetado como ★ aquí)**.
- Cámaras de gancho usadas: diálogos (Skyrim→Soledad→Ventalia), tesoros (Skyrim entero→sur), recompensas (Riften a ras
  desde el NE), parejas (entra por el SO, contrapicado bajo el amuleto, sale a Skyrim entero).
- 3D grande usado: Riften (×2), Carrera Blanca + dragón (demo). Aquí, candidatos NUEVOS: Piedras Guardianas, Alto Hrothgar,
  Fuerte Guardia del Alba.

## 2. Material listo
- Papel `videos/_atlas_tamriel/mapas/skyrim_8k.jpg`; `coords.json` con las 13 piedras guardianas, Alto Hrothgar, Garganta
  del Mundo, Fuerte Guardia del Alba, Templo de Mara, Gruta del Hombre Hinchado (Hircine), Sepulcro del Ocaso, Arcanaeum,
  Castillo Volkihar, Ciénaga Negra, etc.
- Modelos nuevos (`sacar_modelos.py objetos`, en `_kit_atlas3d/modelos_tes/`): 13 piedras + círculo, anillo y santuario de
  Hircine, hombre lobo, escudo Rompehechizos, ballesta y ballesta enana, virote, escudo de la Guardia del Alba, muro de
  palabras + palabra FUS, espada y arco ligados, atronachs de llama y escarcha, señor vampiro.
- Relieve real (LAND del .esm) en `diorama/`: guardianas, hrothgar, dawnguard. **Ojo:** el Fuerte Guardia del Alba vive en
  `Dawnguard.esm` (el de Skyrim.esm solo trae el terreno): para la ciudad hace falta leer el DLC (`esm.py` tiene el
  mecanismo para los DLC de NV; añadir `tes_dg`).
- **Solstheim:** no está en el papel de Skyrim y UESP no tiene mapa de papel de la isla → «isla de papel» a su rumbo real
  (§9.5) o sin Atlas (la build de Solstheim probablemente cae después del 35 %).

## 3. Tomas (fase 2; tiempos ESTIMADOS hasta que llegue timeline.json; video ≈ 631 s estimado)

> **19-dic 11:56 · CERRADO.** Las 8 tomas, con ✔ del revisor aparte, están renderizadas en `render/`: gancho 21,0-44,7 · p10 59,7-87,9 · p9 113,7-136,3 · p8 173,4-202,9 · p7 232,4-253,9 · p6 292,5-314,1 · p5a 352,4-370,1 · p5b 386,6-399,0. Los tiempos reales están en `tomas/_lista.json` y las ventanas de clip en `tomas/_ventanas.json`. Tres tramos pasaron a clip real: Ahzidal (p6), Libro Negro (p9) y el fuego del dragón (p5a). Lo que sigue en esta sección es el plan original, que ya no rige.
Cuota con 631 s: 126-189 s de Atlas; todo antes de 442 s; ≥ 60 % antes de 221 s. Tomas ≤ 20 s, clip entre ellas.
| id | frases | de-a (s, est.) | ★ / forma |
|---|---|---|---|
| at_gancho | intro_2-4 | 18,6-37,8 | ★ marcador_roto (capa nueva): 10 marcadores de misión caen del 10 al 1 y fallan como bug; el 1 rojo + Anillo de Hircine sobre losa redonda. Cámara casi cenital → barrido por el Rift → a ras en la Gruta |
| at_p10 | p10_2-3 | ≈48-65 | Riften: la Ratonera bajo la rejilla; ★ contador de daño a puñetazos (+10, +18, 50, ×2 = 100) con el guantelete daédrico real |
| at_p9 | p9_2-3 | ≈90-110 | NE (Solstheim fuera del papel): libro negro real sube del mar; ★ barra de aguante verde del HUD que NO baja 30 s mientras el hacha orca gira (Limpieza) |
| at_p8 | p8_2-3 | ≈142-160 | Fuerte Amol: cubo + linterna reales, 5 magos (marcas), tomo; arco ligado |
| at_p7 | p7_2-3 | ≈192-209 | Fuerte Guardia del Alba: 6 encargos de Sorine (piezas enanas) → ballesta enana real; virote atraviesa media armadura |
| at_p6 | p6_2 | ≈242-252 | piedra ofidia real en su isla de hielo al este del Colegio; parálisis |
| at_p5 | p5_1 / p5_4 | ≈289-298 · 319-329 | Saering (NE) + dragón; piedra ritual real al este de Carrera Blanca levanta 6-7 muertos |
