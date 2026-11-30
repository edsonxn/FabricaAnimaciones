# VOD oficial final Worlds 2026 — tiempos exactos (GEN vs BLG)

Fuente: https://www.youtube.com/watch?v=fFlOTEiQ9x0 («GEN vs BLG | WORLDS 2026 | Finals», LoL Esports, 33 091 s = 9:11:31). Investigado el 30-nov-2026.
- El VOD **no tiene capítulos**. Los subtítulos automáticos por yt-dlp/timedtext dieron **HTTP 429**; la transcripción se leyó del panel «Mostrar transcripción» de YouTube (4493 segmentos, marca al segundo). La narración se cita tal cual sale en los subtítulos automáticos (por eso aparecen «Chovi/Chobi», «Genji/Geng» = Gen.G, «Ben/Bin», «Kaney/Keane» = Kiin).
- Relojes leídos en cuadros sueltos (`ffmpeg -ss`, formato 298 = 720p H.264), con el reloj del HUD arriba al centro. Cada offset se comprobó con 5 a 8 cuadros y siempre dio el mismo valor (±1 s).
- **Fórmula: segundo VOD = offset + reloj de juego (en segundos).** No hubo pausas de partida que rompieran el offset (los relojes del inicio y del final cuadran).

| Partida | Ganador | Chovy | Inicio (reloj 0:00) = offset | Nexo (VOD) | Reloj final |
|---|---|---|---|---|---|
| G1 | Gen.G | Syndra | **15825** (4:23:45) | **≈18163** (cuadro 18161 ya es cámara de jugador con el nexo explotando en recuadro) | 38:59 |
| G2 | BLG | Orianna | **19801** (5:30:01) | **≈22997** (la emisión pasa a cámara + recuadro en 22994) | 53:16 |
| G3 | BLG | Annie | **24540** (6:49:00) | **≈26799** (cuadro 26798 ya fuera del juego) | 37:39 |
| G4 | BLG | Akali | **28121** (7:48:41) | **≈30698** (30697 «Red turret destroyed», reloj 42:5x; 30699 ya es el abrazo de BLG) | 42:58 |

Cuadros de la carga del G1: en 15850 el reloj marca 00:25. La narración del arranque: 15845 «Here we go. Game one of the World Finals. Gen on the blue side. BLG on the red.»
Lados: G1 y G2 Gen.G a la izquierda del marcador (azul); G3 Gen.G a la izquierda; **G4 BLG a la izquierda (azul)** y Gen.G a la derecha (rojo).

## G1 — Gen.G gana (offset 15825)
| Momento | Segundo VOD | Reloj juego | Narración (literal, inglés) | ¿Cuadro? |
|---|---|---|---|---|
| Primera sangre (Chovy colocado) | 16372 | ~9:07 | «pops Ragnarok and he ends up going down for first blood» · 16376 «Chovy's positioning was so important here» | no |
| 1.ª pelea del Elder (Gen gana 4v4) | 17522–17615 | 28:17–29:50 | 17561 «But yet again, it's Gen G in the team fight. Elder be damned.» | sí: 17561 reloj 28:56, «GEN Kiin has slain BLG Viper» |
| **2.ª pelea del Elder (la decisiva)** | 17938–17980 | 35:13–35:55 | 17892 «10 minutes ago I said this game would come down to one decisive Elder fight.» · 17966 «Genji yet again. Slam that fight.» · 17975 «They will secure the elder and they will hold on to control of game one.» | sí: 17950 reloj 35:25; 17972 «GEN Duro has slain BLG Xun» |
| Repetición de esa pelea | 17984–18015 | — | 18011 «look at how difficult it is to get onto Ruler and Chobi» | no |
| **Pelea final en la base (Syndra E)** | 18144–18160 | 38:39–38:55 | 18153 «Scatter the weak. Scatters BLG to the four wins. Triple kill for Ruler.» · 18160 «Game one win. Gen G.» | sí: 18153 (Chovy y Knight en cámara abajo), 18159 «ACE!» |
| Nexo | ≈18163 | 38:59 | 18164 «The recipe holds strong for Gen.» | sí (18158 = 38:54) |

## G2 — BLG gana (offset 19801)
| Momento | Segundo VOD | Reloj juego | Narración | ¿Cuadro? |
|---|---|---|---|---|
| Primer kill de Chovy (Orianna) | 20115 | ~5:14 | «it blasts him right back into Chovy's waiting arms. And Genji's mid laner gets their first kill of the game.» | no |
| Chovy muere en la pelea del Elder | 22642 | ~47:21 | «Viper with a massive snipe. Mega inferno bomb kills Chovi.» | no |
| **Robo del Elder de Canyon** | **22683–22686** | **48:02–48:05** | 22683 «take this elder, take this silence, take this game, but Canyon steals the objective.» · 22696 «Canyon with his dying breath feast the elder dragon» | sí: 22683 reloj 48:02; 22686 «Blue team has slain the Elder Dragon!»; 22688 «BLG Viper has slain GEN Canyon» |
| Repetición del robo | 22768–22800 | — | 22784 «He secures the Elder with that dying breath» | no |
| **Pelea final / caída de la base** | 22963–22997 | 52:42–53:16 | 22971 «Pressure onto the nexus turrets. Ruler loses half.» · 22980 «Gen's defense finally seems to be broken» · 22996 «This is what Peak League of Legends looks like.» | sí: 22989 «BLG Bin has slain GEN Chovy!» (53:08); 22991 reloj 53:10; 22999 «BLG VICTORY! 1-1» |

## G3 — BLG gana 8-20 (offset 24540)
| Momento | Segundo VOD | Reloj juego | Narración | ¿Cuadro? |
|---|---|---|---|---|
| Duelo Chovy (Annie) vs Knight (Viktor) | 24803–24810 | ~4:23 | «Back in mid, Chovi versus Knight, mostly even» · «But now Knight catching him there in the gravity field.» | no |
| Chovy mata con Tibbers | 25765 | ~20:25 | «the Tibers is already summoned up and Chovi will use his namesake Chovi belt to guarantee that kill» | no |
| **Jugada de Knight: barrida de BLG** | 26036–26056 | 24:56–25:16 | 26036 «Knight taking the kill on that one.» · 26043 «And it's a massive wipe in for BLG.» | sí: 26043 «BLG Knight has slain GEN Canyon!» |
| **Jugada de Knight: flash sobre el muro en el dragón** | 26360–26401 | 30:20–31:01 | 26360 «Knight with the flash over the wall.» · 26376 «it's Drake plus four for BLG» · 26401 (repetición) «Look at this flank from Mid.» | sí: 26360/26365 (reloj 30:20; cámaras de Chovy y Knight abajo) |
| Última pelea: Knight remata | 26744–26767 | 36:44–37:07 | 26761 «the death ray takes him out. Knight grabs the kill there. It's three for nothing.» | sí: 26763 (reloj 37:03) |
| Nexo | ≈26799 | 37:39 | 26791 «And BLG are going to match point.» | sí (26790 = 37:30) |

## G4 — BLG gana (offset 28121)
**OJO — el dato «Gen.G iba +6,5 mil y BLG remonta» NO cuadra con el VOD.** Marcador leído cada 2 min (cuadros): Gen.G solo va arriba al principio y su máximo es **+1,4 k a los 13:00** (VOD 28901); desde ~17 min BLG va siempre arriba: +2,4 k (22:00), **+5,8 k (28:00), +7,3 k (30:00), +6,8 k (32:00), +6,4 k (36:19), +6,6 k (38:00)**, +7,8 k (42:39). La ventaja de ~6,5 k fue **de BLG**, no de Gen.G. Tampoco hay remontada de +6,5 k en G2 (BLG arriba todo el juego, máx. +5,0 k a 33:00) ni en G3 (Gen.G máx. +1,3 k a 22:00). La única ventaja grande de Gen.G en la serie es en el G1 (+11,2 k a 38:35, +14,0 k a 38:54), que ganó.

| Momento | Segundo VOD | Reloj juego | Narración | ¿Cuadro? |
|---|---|---|---|---|
| Primera sangre (Ruler) | 28284 | ~2:43 | «The first blood from Ruler on the Zia in the bottom lane.» | no |
| Máxima ventaja de Gen.G (+1,4 k) | 28901 | 13:00 | — | sí |
| **Pelea del Barón que voltea la partida** (5-5 → BLG) | 29695–29727 | 26:14–26:46 | 29711 «He's gone down takes the kill. BLG take the fight. Three to one.» · 29727 «Nothing stood in BLG's way and they will secure the Baron match point at the world finals.» | sí: 29700 (26:19); 29711 «GEN Chovy has slain BLG Xun!» |
| Gen.G responde (repetición «Mastercard») | 30529–30560 | (repetición) | 30529 «Gen fighting till their last breath. They're the last hope of the LCK» · 30546 «Chovi and Canyon turn their attention on Knight» | sí: 30546 es repetición, no en vivo |
| Asedio final | 30657–30697 | 42:16–42:56 | 30663 «It is 5 v3.» · 30685 «BLG are onto the nexus turret.» | sí: 30680 (42:39), 30697 |
| **Nexo final + campeones** | ≈30698 | 42:58 | 30693 «It's been five dark years, but the light of victory shines once more on the LPL.» · 30701 «King Slayers, God Slayers, world champions. BLG bow to no one.» · 30744 «BLG persevere and they will be your 2026 World Champions.» | sí: 30699–30716 abrazo de BLG en el escenario |

## Ceremonia, trofeo, MVP
| Momento | Segundo VOD | Narración | ¿Cuadro? |
|---|---|---|---|
| Abrazo BLG en sus sillas | 30699–30716 | — | sí |
| **Gen.G se levanta y da la mano (Chovy de ESPALDAS, se lee «CHOVY» en la chamarra)** | 30725–30733 | — | sí: 30730 |
| BLG camina al trofeo | 30750 | — | sí |
| Tocan la copa | 30757–30765 | — | sí |
| **Levantan la Copa del Invocador (fuegos)** | 30780–30840 | 30794 «Knight will lift his first world championship trophy.» | sí: 30780 (chispas), 30810 y 30840 (copa en alto) |
| Entrevista a Knight en el escenario | 31148–31200 | 31155 «finally be able to lift this trophy and to bring the Summoner's Cup back to the LPL?» | no |
| **Knight MVP de la final** | 31958–31998 | 31958 «It is time to honor your oppo finals most valuable player.» · 31978 «MVP is Knight» | sí: 31975 (BLG en el escenario con la copa, sello «OPPO MVP»), 31985 (BLG riendo) |
| Levantan la copa otra vez (con staff) | 32047–32184 | 32122 «beat Joby, who a lot of people are looking at as the best player in the world wins the finals MVP» · 32149 «Knight triumphing over Trophy» (= Chovy) | sí: 32150 |

## Chovy en cámara
- **No encontré un primer plano de la cara de Chovy tras perder** (revisé 30697–30760 y los finales de G2 y G3: la emisión enseña a BLG y al público). Lo único: 30730, Gen.G de espaldas dándose la mano con BLG, «CHOVY» legible.
- Su cara sí sale en la **cámara de jugador del HUD** (recuadro abajo a la izquierda, rótulo «CHOVY») durante peleas: 18153 (G1, pelea final, junto a Knight), 26360–26365 (G3, pelea del dragón, junto a Knight), y a lo largo de las partidas.

## Archivos de trabajo
Cuadros y montajes en el scratchpad de la sesión (`vod_final/cuadros/`, `g1clk.jpg`, `g2clk.jpg`, `g3clk.jpg`, `g4clk.jpg`, `g4oro.jpg`, `post1-4.jpg`). Script: `scratchpad/scripts/cuadros.py`.
