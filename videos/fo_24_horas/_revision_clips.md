# Revisión de clips — fo_24_horas (17-dic-2026, §R69 / §R71 / §R61)

Método: hoja propia con 3 cuadros por clip (12 %, 50 %, 88 %) para los 161 clips (`previews/_rev/r3_*.jpg`), luego hoja de cada clip rehecho (`previews/_rev/v2_*`, `v3a`, `v3b`, `v4`, `v5`) mirada hasta que pasara.
Herramienta: `fab.py fo_24_horas bajar <n> --rehacer` (búsquedas nuevas en `busquedas.json`; respaldo de las viejas en `busquedas.antes_rev.json`) y `bajar <n> --url … --desde S` para fijar id@segundo. Logs: `_rehacer1.log` … `_rehacer5.log`.
OJO: en un bucle `while read` de bash `fab.py` se come el stdin (pasó en `_rehacer2.log`: 007 y 008 se pisaron). Ya está corregido; para lotes usar subprocess con `stdin=DEVNULL`.

## 1. Escenas rehechas (nuevo id@seg · motivo del cambio)
| Beat | Nuevo clip | Antes / motivo |
|---|---|---|
| 005 | 9u7W1vsYPmE@76 (cueva de Zion) | mapa con flecha azul dibujada (SimplyVaulted) |
| 006 | mipTtKQNM98@210 (Fallen Rock Cave, hongos) | tarjeta «Chalk's Headdress» (Caedo); 2.º intento: menú del Pip-Boy + pantalla de carga |
| 007 | YpKneYAT_jg@300 (Zion, geckos) | canal vetado SimplyVaulted (purga) |
| 008 | ITz4Nx9nFwE@358 (Switchboard) | Switchboard con mods y tinte rosa + menú (InfiniteGamerOdyssey) |
| 010 | _4SQCwoz2F8@480 (Switchboard, Oxhorn) | era el Instituto |
| 011 | _4SQCwoz2F8@560 (Switchboard) | Nick Valentine; 2.º intento: menú de PS4 + «Please Stand By» |
| 012 | _4SQCwoz2F8@640 (Switchboard) | pantalla de «Load» |
| 019 | HCf00pIybcM@878 (Clark Field) | menús del Pip-Boy; 2.º intento: marca de agua (Pitchingace88). Bajo Atlas, sigue flojo (ver §2) |
| 021 | cskqTXYi34g@1712 (Mojave) | pantalla de carga con revistas |
| 024 | 7d8Q7m8MR_g@244 (cápsulas del Refugio 111, escena de la bomba) | caminata de preguerra genérica |
| 025 | KZD3slDJ3Us@2060 (ruinas de D.C., Enclave) | interior oscuro; 2.º: menú del Pip-Boy |
| 026 | XqVsZMnKOc4@120 (CAROL hablando) | puerta con ganzúa; 2.º: Greta en vez de Carol |
| 027 | xjeIk0i64gg@2326 (Ahzrukhal, Underworld) | menús del Pip-Boy |
| 028 | KZD3slDJ3Us@2003 (ruinas de D.C.) | era Fallout 76 (otro juego) |
| 029 | tczEeZiOdtA@1246 (Fort Bannister) | menú del Pip-Boy |
| 031 | 2cWgxiqk0g8@950 (Germantown Police HQ) | menús del Pip-Boy |
| 032 | Yo89eqPMM8w@122 (Lamplight Caverns) | pantalla de datos del Pip-Boy |
| 034 | xqXpinwI0OY@300 (Lamplight Caverns) | WEBCAM (ValuedPrism6); 2.º: Refugio 87 con mods + menú |
| 036 | tLz6YR7Ddtk@1500 (Point Lookout) | Mothership Zeta (otro DLC); 2.º: mapa del Pip-Boy |
| 037 | tLz6YR7Ddtk@3000 (Point Lookout, Desmond) | noticiero real con caras (Inside Edition); 2.º: salto en paracaídas REAL |
| 041 | PoY--XI_BYo@710 (interior FO4) | marca de agua «Jonlaw98» (ver §2: no es Diamond City) |
| 048 | EeXnZGoW9Gk@200 (Emogene Cabot) | menú del Pip-Boy; 2.º: logo LegacyHorizon |
| 050 | OFJKYS3OnGQ@150 (terminal «The Boylston Club») | zona de combate con Piper; 2.º: viaje en vertibird |
| 052 | rUTcZuKeXFQ@480 (túneles de Kiddie Kingdom) | final en negro |
| 057 | OtKbUVD_wK8@900 (búnker del Whitespring, terminal MODUS) | combate afuera con rueda de armas; 2.º: otros jugadores/taller |
| 058 | OtKbUVD_wK8@1200 (interior del búnker) | exterior, no el búnker |
| 061 | W1PGHHyDH0U@1014 (terminal MODUS en el búnker) | era un C.A.M.P. de jugador |
| 063 | xlIYzVJBs6o@60 (Whitespring por fuera) | logo «VIDEO MASH»; 2.º: lanzador de Bethesda en escritorio (ver §2) |
| 064 | 4EteD7ZQXV4@277 (Whitespring, campo de golf) | estantes genéricos |
| 065 | KYTKzfw-Q7s@305 (Nipton, Legión) | marca de agua DanQ8000 |
| 089 | -b9IkIRfzRo@260 (Daniel, Honest Hearts) | menús del Pip-Boy; 2.º: interior genérico |
| 090 | -b9IkIRfzRo@207 (Zion, tribu) | Zion Ranger Station |
| 095 | Os8Q_pq7b-8@407 (Vault-Tec University) | supervisora del Refugio 76 (otro supervisor) |
| 098 | _xMzp4cyZGQ@600 (interior de la VTU) | era Morgantown High; luego menús/crafteo |
| 100 | 8Z7Kvwjk_I8@1340 (RAUL hablando) | menú de misiones; 2.º: escena de PELÍCULA real (MagicHead0108) |
| 104 | 3HtBUOYomms@70 (Raul con traje de vaquero) | Ranger Andy; 2.º: Loyal (Nellis) |
| 105 | qyj98fRLWUU@2934 (Mojave) | WEBCAM + contador de muertes (tommunist) |
| 108 | 8Z7Kvwjk_I8@1480 (Raul hablando de Rafaela) | FO3 con mods (kylemarshiku); 2.º: película real |
| 109 | xqXpinwI0OY@468 (Lamplight Caverns, misión Vault 87) | paladín de la Hermandad, no la cueva |
| 110 | Y8YgVhjoqT8@60 (yermo junto a las cavernas) | menús de máquina expendedora; 2.º: mira telescópica en otro sitio |
| 113 | Yo89eqPMM8w@39 (Little Lamplight) | WEBCAM (ValuedPrism6) |
| 115 | -1Ho8YawgmA@43 (entrada del Refugio 87) | interior industrial cualquiera |
| 116 | JhyWJXE762o@150 (Reeb Marina, noche) | tabla de perks (Fallout Myth) / Haylen en otro sitio |
| 117 | JhyWJXE762o@400 (Reeb Marina) | fondo del mar de Far Harbor; 2.º: revista con rótulo (Delikuzz) |
| 118 | JhyWJXE762o@700 (Reeb Marina) | perro mutante en otro lugar; purga Fallout Myth |
| 119 | ewNLXCI_Y_k@200 (TERMINAL DE MALCOLM: «it's our birthday tomorrow… bury the hatchet») | estación Revere Beach; 2.º: «Thanks for watching» |
| 120 | sOYDT4bBE_U@23 (terminal de Malcolm) | laboratorio de Marowski + «18» encima (Mavros100) |
| 121 | wz8u48DtgQc@83 (Mr. Handy: «Hello Eugene! …surprise for you») | menús del Pip-Boy |
| 122 | ewNLXCI_Y_k@420 (Reeb Marina, Oxhorn) | Gibson Point; 2.º: botella de Amontillado (otro easter egg) |
| 123 | swvfG9WfV_Y@70 (Refugio 111, Pip-Boy y cápsula) | tabla de perks en español; 2.º: marca de agua «GAMING» |
| 124 | 7d8Q7m8MR_g@200 (Refugio 111: científico y moradores) | noche afuera; 2.º: menú de taller; 3.º: marca de agua TheJagger402 |
| 126 | JYW5XN5I8CA@713 (asentamiento de Sanctuary) | meme de Breaking Bad (Orange Squeasy) |
| 128 | h-_S3AgVQYY@612 (Vault-Tec HQ, FO3) | menú del Pip-Boy |
| 130 | CxUSmJInmpY@143 (Vault-Tec Regional HQ, FO4) | Bunker Hill, no Vault-Tec |
| 133 | xlIYzVJBs6o@300 (Whitespring por dentro) | «LIKE AND SUBSCRIBE» (ThatGuyNitty); 2.º: menú de vendedor; 3.º: franjas negras |
| 134 | q7HnxjrgqGY@650 (asentamiento FO4) | generadores (Fallout Myth) |
| 136 | OtKbUVD_wK8@1746 (búnker del Whitespring) | exterior con antena |
| 139 | E9bpl0NRleY@60 (Fallout 76 nevando) | pesca bajo la lluvia; 2.º: mapa/mascotas; 3.º: casa sin nieve |
| 141 | Kxl0vNu5Fe0@2601 (West Tek por dentro) | inventario |
| 142 | kL_dUv49KzQ@141 (snallygaster a lo lejos) | cabaña sin snallygaster; 2.º: combate en zona nuclear |
| 148 | E5z6fNUVo0g@400 (terminal del parque de Zion) | pantalla en negro; 2.º: tarjeta «Joshua Graham's Armor» (Caedo) |
| 151 | cxz4vutH6KM@167 (cueva de Zion con hongos) | Novac (otro lugar) |
| 152 | 55YH3RYGeRI@3000 (Zion Fishing Lodge) | menús; 2.º: mapa con flecha (SimplyVaulted) |
| 153 | E5z6fNUVo0g@1100 (terminal de Zion) | menús del Pip-Boy; 2.º: cueva a oscuras (ver §2) |
| 156 | p-ofUjqj6Yw@1000 (Zip, niña de Little Lamplight) | era Paradise Falls; 2.º: Oxhorn en FO76; 3.º: menú del Pip-Boy |
| 157 | ZF8kjp53tvY@989 (Whitespring por fuera, con robots) | combate con scorchbeast |
| 161 | ZMSCFTnQ7UU@730 (rumbo al Strip de noche) | menús + mesa de trabajo; 2.º: chat de directo (Professor Chops) |

Revisados y se quedan (con los 3 cuadros): los otros 94, incluidos 059 (Raven Rock, FO3), 060 (plataforma petrolera del Enclave, Fallout 2 = Poseidon), 068-081 (Fallout 1: Mariposa, Lost Hills, el Resplandor; gameplay puro con la interfaz del juego), 101-103 (Raul), 143-145 y 158.

## 2. Dudosos o sin el clip exacto (con qué taparlos)
- **019 Clark Field** (bajo Atlas): carretera de noche + Pip-Boy; no se ve la planta. Si se asoma en la ventana del Atlas → pegatina o foto de Clark Field.
- **028 sombra del padre en el concreto** (bajo Atlas): ruinas de D.C., pero la sombra no aparece → MG o pegatina de la «sombra nuclear» (Flow RECREACIÓN si hace falta).
- **036-037 piloto y paracaídas en Point Lookout** (bajo Atlas): clips de Point Lookout, pero no de Pilot's Landing → pegatina de la caja negra/holocinta + paracaídas en el árbol.
- **041 Fenway / Diamond City**: el clip es un interior de FO4, no se ve el estadio → poner pegatina grande de Diamond City/Fenway o rehacer con «Diamond City entrance» (nuestras búsquedas no dieron un clip limpio).
- **063 robots reprogramados**: Whitespring por fuera sin robots en cuadro → pegatina o modelo de Mister Gutsy/Handy encima.
- **089 Dead Horses** (bajo Atlas): sale Daniel (Sorrows), no los Dead Horses → pegatina de un guerrero Dead Horse si se ve.
- **098 asalto a la oficina con cerraduras de tiempo**: interior de la VTU, sin la oficina del supervisor → MG de la puerta con temporizador.
- **123 Refugio 111**: casi todo es el Pip-Boy y la cápsula; aceptable.
- **128-130 Refugios 68 y 69**: no salen en ningún juego (dato de lore); los clips son de Vault-Tec (FO3 HQ, interior de refugio, Vault-Tec Regional HQ de FO4) → tapar con MG: dos puertas de refugio con su conteo (68: 999 hombres + 1 mujer; 69: 999 mujeres + 1 hombre).
- **134 agua purificada de Diefem**: asentamiento de FO4, no se ve el purificador → pegatina del purificador de agua industrial.
- **142 snallygaster**: sale pequeño a lo lejos → pegatina o modelo del snallygaster.
- **145** (Enclave/niños): búnker del Enclave; la segunda mitad («los niños, una democracia») → pegatina de Little Lamplight.
- **153 «nieve que brillaba verde»**: terminal de Zion; en Honest Hearts no hay nieve → MG o Flow de RECREACIÓN (nieve verde a la entrada de la cueva).
- **157**: Whitespring con robots está bien; para «una Hermandad naciendo en un búnker» → pegatina de Lost Hills.
- **013**: terminal de FO4 de un video de arreglos (no es del Switchboard); sirve como «la terminal», sin texto ajeno.
- **015 / 017** (bajo Atlas): Mojave de noche, sin Black Mountain clara; prioridad baja.

## 3. Canales vetados (en `guion.py` → `yt.evitar_canales`; sus clips ya están purgados)
ValuedPrism6 (webcam) · tommunist (webcam + contador) · Video Mash (logo) · DanQ8000 (marca de agua) · Jonlaw (marca de agua) · Mavros100 («18» encima) · ThatGuyNitty («LIKE AND SUBSCRIBE») · Orange Squeasy (meme de Breaking Bad) · Inside Edition (noticiero real) · kylemarshiku (mods) · InfiniteGamerOdyssey (mods + tinte) · Caedo (tarjetas de guía) · SimplyVaulted (flechas sobre el mapa) · Delikuzz (rótulos + «Thanks for watching») · GameWalk Tutor (marca de agua) · LegacyHorizon (logo) · Pitchingace88 (marca de agua) · Professor Chops (chat de directo) · MagicHead0108 (escenas de película real) · Jeff Bowron (BowronMusic) (paracaidismo real) · Fallout Myth (tramos largos de la tabla de perks) · TheRealTDT (marca de agua).
