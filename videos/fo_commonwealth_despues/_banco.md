# Banco de clips reales: fo_commonwealth_despues (Radio Yermo)

9-dic-2026. Revisé a ojo las fuentes de `_meta.txt`, cada una en su hoja `previews/_ref_<id>.jpg` de 20 cuadros. Donde hubo duda, saqué cuadros sueltos a 640x360 con ffmpeg.
- Las copias en `_ref/<id>.mp4` (360p) sirven solo para mirar. Para el montaje, baja el tramo en 1080p (o en la altura de `_meta.txt`) con `yt-dlp --download-sections "*desde-hasta"`.
- Tiempos en segundos del video de YouTube.
- Los videos de más de 45 min se bajaron solo de 0 a 2400 s, así que todos sus tramos caen antes de 2390. Excepción: jsJ50m689lU se bajó solo hasta 1559 s.
- Formato de cada línea: `- <id> desde–hasta s · qué se ve`.
- Las hojas tienen un cuadro cada (duración ÷ 20) s. En los tramos largos, el principio y el final los vi, pero el medio puede traer un corte corto: mira el tramo antes de usarlo.
- Los tráileres oficiales cortan cada 1-2 s; mi hoja los ve a saltos, y el MOMENTO de `_fuentes.py` marca el plano comprobado.
- «HUD» = interfaz del juego en pantalla (vale; recórtala si estorba).
- «FGJ» = canal Full Game Journey. Lleva su marca «Full Game Journey» arriba a la izquierda en todo el video: recórtala.
- Los subtítulos del juego (en inglés, o en español en kCoTIKifpnw) valen.
- Todo lo marcado «FUERA» se salta: menús, Pip-Boy, pantallas de carga, rótulos del youtuber, negros y tarjetas de Prime «Season Two, Episode N».
- Solo Fallout 4 (y sus DLC) y la serie. Skyrim solo en el cierre (la promo de Crónicas de Tamriel).
- Ya usados en otros videos (no repetir): EmGMKo_2ntc 0-56 (fo_yermo_capital), etxxsCftJ1A 12-36 (fo_mojave_despues), a_BHl_W69rQ 105-120 y 200-254 (fo_yermo_capital).

## FUERA enteras
- 3nJ_RqlrAV0 · todo es el Pip-Boy (radio)
- sld0yvyigME · rótulos y texto del youtuber encima de todo
- R0KRKB3MiT4 · rótulos de año «2008/2015/2024», marca de agua «paypal» y logo
- 3W06gGNjrWQ · Whac-a-Commie con la WEBCAM de la youtuber y el chat encima
- a_BHl_W69rQ · Travis solo sale en los tramos ya usados por fo_yermo_capital
- v9Q2m4JHreM · paseo ambiental de 4K (para el cierre): la copia salió rota (sin índice moov) y no se volvió a bajar; el cierre ya tiene fuentes de sobra

## intro (Red Rocket, Boston, el paladín, el dirigible)
**i0KkETc28Vc** · Video Game Worlds · 2160p · 7148 s (bajado 0-2400) · ambiente cinematográfico SIN HUD, planos fijos de ~1-2 min con fundidos
- i0KkETc28Vc 0–120 s · colinas con niebla
- i0KkETc28Vc 250–300 s · el letrero RED ROCKET con su cohete al atardecer (290 comprobado)
- i0KkETc28Vc 305–330 s · el Red Rocket en la niebla, con un coche viejo (310 comprobado)
- i0KkETc28Vc 420 s · pueblo en ruinas · 540 calle de Boston con escombros · 660 iglesia de noche · 780 camioneta
- i0KkETc28Vc 1020 s · skyline con niebla · 1140 callejón
- i0KkETc28Vc 1250–1300 s · DIAMOND CITY desde arriba: el letrero «Public Restrooms», el cohete y «MAYOR» abajo a la derecha (1250 fundido, 1270 limpio)
- i0KkETc28Vc 1380–1500 s · ruinas con niebla · 1860 ciudad en niebla · 1980 autopista · 2100 bosque con niebla verde · 2220-2340 interiores en ruinas

**jsJ50m689lU** · Sabulanis · 1080p · 13428 s (bajado solo 0-1559) · cámara FIJA en una calle del centro de Boston, sin HUD
- jsJ50m689lU 30–60 s · la calle con escombros y letreros BBQ/RESTAURANT, luz de mañana
- jsJ50m689lU 800–830 s · la misma calle, mediodía
- jsJ50m689lU 1440–1500 s · la misma calle

**6c30ifBwC28** · GameScapes · 720p · 3603 s (bajado 0-2400) · la costa de la Commonwealth, SIN HUD, planos fijos de ~2 min
- 6c30ifBwC28 0–240 s · playa con sombrillas al amanecer
- 6c30ifBwC28 1000–1080 s · MUELLE con el skyline de Boston y el PRYDWEN en el cielo rosado (1005 comprobado)
- 6c30ifBwC28 1140–1440 s · playa con sombrilla y el skyline de Boston de día
- 6c30ifBwC28 1500–1620 s · muelle con barcos varados y el PRYDWEN al fondo (1530 comprobado)
- 6c30ifBwC28 2080–2140 s · velero hundido con el PRYDWEN en la niebla dorada (2085 y 2135 comprobados)

**etxxsCftJ1A** · Prime Video · 1080p · 153 s · serie T2E3, Maximus y Xander contra un securitrón
- FUERA 2–4 (tarjeta «Season Two, Episode Three») y 12–36 (USADO en Mojave)
- etxxsCftJ1A 42–73 s · securitrón; Maximus y Xander en servoarmadura contra él (chispas 57)
- etxxsCftJ1A 80–96 s · la pelea
- etxxsCftJ1A 100–106 s · XANDER (Kumail Nanjiani) con el casco abierto, gritando
- etxxsCftJ1A 111–134 s · golpes con el SUPERMARTILLO; dos servoarmaduras (126)
- FUERA 142+ (logo prime)

**3YiZfygJDJ0** · Grazhul · 1440p · 88 s · serie T1E1, franjas de cine
- 3YiZfygJDJ0 2–20 s · el hangar de la Hermandad con los aspirantes
- 3YiZfygJDJ0 23–33 s · EL DIRIGIBLE llega sobre la base con vertibirds alrededor (el nombre del casco NO se lee a 360p; revisar en 1440p)
- 3YiZfygJDJ0 37–64 s · los aspirantes miran; caballeros en servoarmadura salen del humo (46, 59)
- 3YiZfygJDJ0 66–78 s · un aspirante (66); la tienda con el CLÉRIGO de túnica y el escriba (70-74); el papel «TARGET» con la cara del objetivo (78)

**nsOp6dBDyow** · A Mug Of Ale Is Always… · 1600p · 242 s · serie T2E3 (resubida), la embotelladora
- nsOp6dBDyow 18 s · servoarmadura
- nsOp6dBDyow 30–54 s · niños y el taller
- nsOp6dBDyow 79 y 115 s · XANDER con el casco abierto
- nsOp6dBDyow 91–103 s · los NIÑOS NECRÓFAGOS
- nsOp6dBDyow 127–175 s · servoarmaduras entre los niños y un adulto (139 hombre canoso)
- nsOp6dBDyow 180–216 s · servoarmadura con la marca roja (180), piezas de servoarmadura vistas desde arriba (192), Maximus en su casco (204), el cuidador con los niños (216). La muerte de Xander NO sale.

**5aVOdd-Cvsw** · Culveyhouse · 1440p · 1025 s · HUD
- FUERA 20–30 (rótulo del youtuber «Locations: Red Rocket») y casi todo lo demás (cueva, Pip-Boy)
- 5aVOdd-Cvsw 170–190 s · el cohete del Red Rocket al anochecer (HUD)

## linea (Refugio 111, 2287 → 2296)
**swvfG9WfV_Y** · AFGuidesHD · 1080p · 244 s
- FUERA 30–79 (Pip-Boy)
- swvfG9WfV_Y 91–116 s · la PUERTA ENGRANAJE del Refugio 111 se abre
- swvfG9WfV_Y 128–165 s · subida por la plataforma
- swvfG9WfV_Y 213–230 s · sale a la luz: la Superviviente con el mono del refugio mira el Yermo y Sanctuary a lo lejos

**6E2-4Dj324s** · LegendsForever Studios · 1080p · 178 s
- 6E2-4Dj324s 20–42 s · desde la cápsula: las otras cápsulas y los científicos
- FUERA 47–70 (blanco)
- 6E2-4Dj324s 80–135 s · la CÁPSULA CONGELADA (escarcha, una figura afuera)
- 6E2-4Dj324s 160–168 s · despierta

**hZURjElkmmI** · FGJ · 2160p · 1055 s · marca FGJ
- hZURjElkmmI 26 s · luna · 79–132 intro en blanco y negro
- hZURjElkmmI 185–237 s · los dos en el ESPEJO (creación de personaje)
- hZURjElkmmI 395–448 s · el representante de Vault-Tec en la puerta · FUERA 501 (SPECIAL)
- hZURjElkmmI 606 s · Codsworth en la sala antes de la guerra · 659 corriendo al refugio · 712 la plataforma con los vecinos
- hZURjElkmmI 765–870 s · el Refugio 111 por dentro · 923 la cápsula
- hZURjElkmmI 976–1028 s · la vista desde la cápsula congelada

**ZorYs799eIk** · FGJ · 2160p · 1608 s · HUD y marca
- ZorYs799eIk 40 s · cápsula · 121 se abre · 201–362 el Refugio 111 por dentro · 442 túnel · FUERA 603 (negro)
- ZorYs799eIk 764 s · la cara de la Superviviente con Sanctuary
- ZorYs799eIk 844–1005 s · CODSWORTH en Sanctuary (subtítulos)
- ZorYs799eIk 1246 s · camino con el cohete del Red Rocket al fondo · FUERA 1567 (Pip-Boy)

**T5HaWDK1Oqw** · LettucePlay · 2160p · 841 s · SIN HUD
- FUERA 21 (logo FALLOUT 4)
- T5HaWDK1Oqw 105 s · noticiero en blanco y negro · 147 foto
- T5HaWDK1Oqw 189–260 s · los dos frente al ESPEJO con la CARA POR DEFECTO (FUERA 273, menú de creación)
- T5HaWDK1Oqw 290–357 s · el espejo
- T5HaWDK1Oqw 484 y 736 s · el bebé Shaun en la cuna
- T5HaWDK1Oqw 526–694 s · el representante de Vault-Tec en la puerta
- T5HaWDK1Oqw 820 s · la calle de Sanctuary antes de la guerra

**zafUyuz6vps** · WildGamerSK · 4320p · 189 s · intro cinemática en blanco y negro, SIN HUD
- FUERA 5–14 (logos), blancos 42/80/99/118–137 y 165+ (outro del youtuber)
- zafUyuz6vps 24 s · luna · 33 soldados en la nieve (Anchorage) · 52 madre e hijo
- zafUyuz6vps 58–64 s · HONGO NUCLEAR en blanco y negro
- zafUyuz6vps 71 s · hombre con la maqueta del hongo · 90 calle · 105–112 gente corriendo frente a una fábrica
- zafUyuz6vps 145–158 s · soldados en servoarmadura por un camino

**sIKrrgp6-4E** · Prime Video · 1080p · 157 s · «Welcome back to the wasteland» (serie T1)
- FUERA 0–16, 33–38 y 80–92 (entrevistas) y 143+ (prime)
- sIKrrgp6-4E 18–22 s · título · 25–30 LUCY · 41–53 explosiones · 57–62 dos figuras en el desierto
- sIKrrgp6-4E 65–70 s · el Necrófago · 72–77 Maximus · 96–100 hombre en sala de control
- sIKrrgp6-4E 104–110 s · servoarmaduras en un pueblo · 112–116 explosión · 119–123 multitud
- sIKrrgp6-4E 127–132 s · SERVOARMADURA en el desierto con VERTIBIRDS

## c1 (Mamá Murphy)
**wH56WysPIFA** · Father · 1080p · 1254 s · las visiones de Mamá Murphy, subtítulos
- wH56WysPIFA 25–100 s · MAMÁ MURPHY en su silla en Sanctuary
- wH56WysPIFA 157 s · calle
- wH56WysPIFA 330–560 s · Mamá Murphy
- wH56WysPIFA 640–730 s · Mamá Murphy con la VISTA (luz verde)
- wH56WysPIFA 830–1000, 1020–1050 y 1150–1170 s · Mamá Murphy (596, 1097 y 1223 son otros PNJ)

**55ItsicJR2A** · HDW · 1080p · 115 s · al atardecer
- FUERA 0–10 (HUD de servoarmadura)
- 55ItsicJR2A 12–24 s · Mamá Murphy y la servoarmadura
- 55ItsicJR2A 26–100 s · Mamá Murphy de perfil, hablando (subtítulos)

**qccK-SqKKm0** · HDW · 1080p · 104 s · oscuro
- qccK-SqKKm0 3–50 s · Mamá Murphy en su silla, de noche
- qccK-SqKKm0 55–60 s · su cuerpo en la cama
- qccK-SqKKm0 65–94 s · Sturges, Marcy y Preston junto a la cama

**5m0rld_F4hU** · HDW · 1080p · 92 s · de día
- FUERA 0–12 y 88+ (HUD de servoarmadura)
- 5m0rld_F4hU 15–85 s · Mamá Murphy en su sillón verde (33–58: aviso de misión arriba a la izquierda)

**UQ_7CpUPBic** · FGJ · 2160p · 1715 s · HUD y marca · «When Freedom Calls»
- FUERA 40–45 (tabla Vault-Tec)
- UQ_7CpUPBic 125–220 s · el Museo de la Libertad por dentro
- UQ_7CpUPBic 295–480 s · PRESTON GARVEY (diálogo)
- UQ_7CpUPBic 720–820 s · tirador SAQUEADOR en Concord
- UQ_7CpUPBic 890–990 s · Concord en servoarmadura
- UQ_7CpUPBic 1065–1080 s · Preston con su mosquete en la ventana
- UQ_7CpUPBic 1150–1165 s · MAMÁ MURPHY en el museo
- UQ_7CpUPBic 1240–1590 s · de noche hacia Sanctuary · 1670 Preston

**OusfLpK_VV8 / Kzq4GfRnHDI / Hz0MM_qxltQ** · 1080p / 720p / 720p · 82 / 80 / 78 s · la cinemática final en blanco y negro (es la misma en los tres; las mismas escenas caen ±2 s)
- OusfLpK_VV8 2–26 s · la CUNA vacía (2), maquinaria del refugio (6), la calle de Sanctuary antes (10), la cocina con Codsworth en un fundido (14), el cuarto con la cuna (18-23). FUERA 27 (negro)
- OusfLpK_VV8 31–68 s · ruinas (31), soldado (35), Scollay Sq. con un hombre armado (39), asentamiento (43), casas (47-55), calle con alguien (60), camino de asentamiento (64), servoarmadura (68)
- Kzq4GfRnHDI 2–68 s · lo mismo (18 la tele; 46 la cerca rota)
- Hz0MM_qxltQ 2–66 s · lo mismo (45 negro)
- El final (el Superviviente y Albóndiga se alejan, 70–76) cae fuera de la duración − 10 en los tres: usa YjFmaYR5diE (c11).

## c2 (Sanctuary, el Refugio 111, Codsworth)
**UO8wQugFTBQ** · Contrary Warrior · 1080p · 277 s · HUD
- UO8wQugFTBQ 5–65 s · los vecinos entran al Refugio 111 antes de la guerra (rótulo VAULT 111 en 49)
- UO8wQugFTBQ 70–110 s · pasillo
- UO8wQugFTBQ 115–150 s · la SALA DE CÁPSULAS con la fila de cápsulas abiertas
- UO8wQugFTBQ 155–175 s · desde la cápsula · FUERA 183–205 (blanco) · 210–260 congelado

**T02sKA7_ikA** · All The Ambience · 1080p · 7200 s (bajado 0-2400) · SIN HUD, planos fijos
- T02sKA7_ikA 0–700 s · SANCTUARY de día (casas, árbol seco, Concord al fondo)
- T02sKA7_ikA 720–1140 s · el puente de Sanctuary de día
- T02sKA7_ikA 1140–1400 s · el puente al atardecer rosa
- T02sKA7_ikA 1440–2160 s · una casa de Sanctuary de noche, con luz
- T02sKA7_ikA 2200–2390 s · fogata de noche

**c9JP01UIP0M** · Jason's Video Games Source · 1080p · 338 s · subtítulos
- c9JP01UIP0M 0–50 s · el Superviviente (mono 111) por Sanctuary
- c9JP01UIP0M 55–328 s · CODSWORTH y el Superviviente hablando

**9SaQyzZcn5A** · FluffyNinjaLlama · 1080p · 309 s
- 9SaQyzZcn5A 5–12 s · CODSWORTH se acerca flotando por Sanctuary
- 9SaQyzZcn5A 20–299 s · Codsworth y la Superviviente (subtítulos)

**yqEhvtY7aZw** · CLIMATE CHANGE MASS EX… · 800p · 162 s · serie T1E6 (resubida)
- yqEhvtY7aZw 0–40 s · fiesta de noche junto a la alberca
- yqEhvtY7aZw 10–22, 43–48 y 90–122 s · MATT BERRY como Bartholomew Codsworth (saco amarillo)
- yqEhvtY7aZw 58–80 y 124–128 s · Cooper Howard de negro
- FUERA 148+ (el Necrófago con escopeta, otro tema)

## c3 (Diamond City)
**Xyjj-isGjIc** · FGJ · 2160p · 939 s · HUD y marca · «Jewel of the Commonwealth»
- Xyjj-isGjIc 0–310 s · de noche y combates · FUERA 350 (Pip-Boy)
- Xyjj-isGjIc 395–400 s · el intercomunicador del portón
- Xyjj-isGjIc 440–540 s · Piper en el portón
- Xyjj-isGjIc 630–640 s · McDONOUGH por el portón
- Xyjj-isGjIc 725–735 s · entrada a DIAMOND CITY (rótulo de lugar del juego)
- Xyjj-isGjIc 770–780 s · el mercado · 820–920 PNJ con pañuelo

**bkmmkBxkU7A** · Zephyr · 1080p · 283 s
- bkmmkBxkU7A 0–40 s · llegada por las calles
- bkmmkBxkU7A 45–80 s · Piper en el portón verde · 88–95 el portón se abre · 105 guardia
- bkmmkBxkU7A 130–225 s · McDONOUGH con Piper (su cara en 160–165 y 218–224)
- bkmmkBxkU7A 245–273 s · Piper y un Mr. Handy

**DthCBNHDAxs** · comfy savage · 1440p · 3844 s (bajado 0-2400) · cámara FIJA, SIN HUD
- DthCBNHDAxs 0–1650 s · el MERCADO de Diamond City de día (puesto de fideos con sombrillas rojas, la torre)
- DthCBNHDAxs 1700–2390 s · el mismo, con niebla y lluvia

**TGMBT7dh6Bw** · FluffyNinjaLlama · 1080p · 726 s · HUD
- TGMBT7dh6Bw 15–20 s · el letrero MAYOR
- TGMBT7dh6Bw 50–130 s · diálogos
- TGMBT7dh6Bw 230–660 s · en la OFICINA DEL ALCALDE; McDonough apunta con su pistola en 305–312 y 450–458
- FUERA 670–675 («IN SHEEP'S CLOTHING» completada)

**QpWOe_fNnlc** · akhet83 · 720p · 133 s · HUD; DUDOSA: un recuadro pixelado a la izquierda (recortar)
- QpWOe_fNnlc 0–25 s · llegada
- QpWOe_fNnlc 30–123 s · McDONOUGH da su discurso en el escenario del estadio (subtítulos)

**WDy3knNTYjo** · Ferzen · 1080p · 265 s · HUD · Diamond City tras el final
- WDy3knNTYjo 7, 60, 126 y 205 s · guardias · 73 mercado · 231 vista con servoarmadura · 245 guardia y servoarmadura de la Hermandad. Banderas de facción: no se ven claras.

**JAXY6WIKuCY** · CholoPontolo · 1080p · 77 s · HUD y subtítulos
- JAXY6WIKuCY 2–67 s · TRAVIS MILES, el locutor de Radio Diamond City (chamarra roja con la «P»), sentado nervioso frente a su consola de radio verde, hablando
- JAXY6WIKuCY 71–75 s · la cabina vacía (después del tope)

**ToBMw15323w** · Voice Acting in Games · 1080p · 7730 s (bajado 0-2400) · plano FIJO («todas las frases»), sin HUD
- ToBMw15323w 60–2390 s · la CARA de Travis Miles de frente, junto a su consola de radio, sin moverse (sirve de fondo detrás de una tarjeta)

## c4 (Goodneighbor, Hancock, Thaddeus)
**eCAkad6I17c** · Relaxing Stormwalker · 2160p · 11026 s (bajado 0-2400) · GOODNEIGHBOR de noche con lluvia, SIN HUD, cámara lenta
- eCAkad6I17c 60–420 s · calles con neones
- eCAkad6I17c 540 s · «Daisy's Discounts»
- eCAkad6I17c 885–930 s · el balcón y el letrero del «THIRD RAIL», con una figura arriba (885–930 comprobados)
- eCAkad6I17c 1020 s · «Scollay Sq.» · 1500 un vagabundo junto a un barril · 1740 «Hotel Rexford» · 2340 un portal

**tWJsEQZiiuc** · FluffyNinjaLlama · 1080p · 379 s · subtítulos
- tWJsEQZiiuc 5–50 s · la entrada a GOODNEIGHBOR (Finn)
- tWJsEQZiiuc 60–90 s · HANCOCK de cerca (tricornio, cara de necrófago)
- tWJsEQZiiuc 100–110 s · la calle de Goodneighbor
- tWJsEQZiiuc 118–145, 175–225 y 290–335 s · Hancock (en la penumbra en 290–335) · 235 puerta
- FUERA 365+ (Pip-Boy)

**QjcNhl-CnHw** · FluffyNinjaLlama · 1080p · 256 s
- QjcNhl-CnHw 0–10 s · Hancock sentado en la sala del Old State House
- QjcNhl-CnHw 15–50, 65–170 y 180–246 s · HANCOCK de cerca junto a la ventana, hablando de su hermano (oscuro, subtítulos)
- QjcNhl-CnHw 55–60 y 170–175 s · el Superviviente

**LN6iOBxx8o8** · Metal Man · 720p · 181 s · HUD
- LN6iOBxx8o8 0–25 s · la oficina del alcalde
- LN6iOBxx8o8 38–100 s · McDONOUGH, desenmascarado, encañona a Geneva (el jugador con traje antirradiación en 30, 68 y 122)
- LN6iOBxx8o8 140 s · Hancock y el menú de diálogo · FUERA 145–150

**YwlJIeAwovY** · Prime Video · 1080p · 201 s · serie T1, marca prime pequeña
- YwlJIeAwovY 0–10 s · THADDEUS
- YwlJIeAwovY 30–80 s · el charlatán (sombrero)
- YwlJIeAwovY 88–118 s · el frasco del «ELIXIR»
- YwlJIeAwovY 120–128 s · el charlatán medio necrófago
- YwlJIeAwovY 130–180 s · Thaddeus (145 pierna ensangrentada) · FUERA 184+

**6ahtwwObguA** · CIA · 1080p · 200 s · serie T1 (resubida), taller oscuro
- 6ahtwwObguA 40–70 s · THADDEUS
- 6ahtwwObguA 55–125 s · el Necrófago (sombrero)
- 6ahtwwObguA 85 y 175–190 s · Maximus · 160–168 la servoarmadura «07»

**XWcW3S72sSA** · Huell Babineaux · 1080p · 144 s · serie T2E3 (resubida), la embotelladora
- XWcW3S72sSA 0–8 s · THADDEUS bebe · 20–35 niños · 50–65 Thaddeus sonríe · 68 niña
- XWcW3S72sSA 76–100 s · los niños necrófagos y Thaddeus · 100–115 Thaddeus entre las máquinas amarillas
- XWcW3S72sSA 118–134 s · los niños

## c5 (Nick Valentine y DiMA)
**z1eYyM5-PZw** · FGJ · 2160p · 1203 s · HUD y marca · «Getting a Clue»
- FUERA 25–35 (Pip-Boy)
- z1eYyM5-PZw 205–520 s · NICK en su escritorio de la AGENCIA DE DETECTIVES (el perro en 211)
- z1eYyM5-PZw 555–573 s · Nick camina de noche por Diamond City y pasa junto al letrero de neón «DETECTIVE» de su agencia (567–572 comprobado)
- z1eYyM5-PZw 574–1000 s · Diamond City de noche · 1110–1115 Nick en sombra

**LLDya3PwguA** · FGJ · 2160p · 1676 s · HUD y marca · «Unlikely Valentine»
- LLDya3PwguA 0–1000 s · el Refugio 114 y combates
- LLDya3PwguA 1040–1055 s · NICK VALENTINE en la luz roja (subtítulos)
- LLDya3PwguA 1630–1640 s · Nick afuera, de día

**94O3FhAdANQ** · Alex KGB · 1080p · 1259 s · casi sin HUD
- 94O3FhAdANQ 0–860 s · el Refugio 114 con rifle · FUERA 470 y 976 (Pip-Boy)
- 94O3FhAdANQ 905–920 s · NICK en la luz roja
- 94O3FhAdANQ 1035–1045 s · Skinny Malone · 1160–1230 de noche

**xB2R6uDmytg** · FluffyNinjaLlama · 1080p · 326 s · Far Harbor, subtítulos
- xB2R6uDmytg 0–30 s · la sala de ACADIA
- xB2R6uDmytg 35–50 s · DiMA
- xB2R6uDmytg 55–80 s · NICK
- xB2R6uDmytg 100–175 s · DiMA de cerca · 185 Superviviente · 215–225 Nick · 230–240 DiMA
- xB2R6uDmytg 250–316 s · Nick junto a una ventana con nieve

**4_vsaqaChJw** · FluffyNinjaLlama · 1080p · 226 s
- 4_vsaqaChJw 5–216 s · planos abiertos y oscuros de la sala de Acadia con Nick y DiMA

## c6 (el Mar Resplandeciente, Virgil, el laboratorio FEV)
**b745uMjSw88** · Father · 1080p · 219 s · HUD de servoarmadura y un contador arriba a la izquierda
- FUERA 0–10 (Pip-Boy)
- b745uMjSw88 14–185 s · en servoarmadura por la niebla amarilla del MAR RESPLANDECIENTE (60: rótulo del juego «CRATER OF ATOM»)
- FUERA 190–195 (negro) · 200–207 entrada de la cueva · FUERA 210+ (Pip-Boy)

**olXY9ILcmLo** · FGJ · 2160p · 1132 s · HUD y marca · «The Glowing Sea»
- olXY9ILcmLo 80–90 s · el MAR RESPLANDECIENTE amarillo
- olXY9ILcmLo 140–430 s · diálogos en una choza
- olXY9ILcmLo 475–545 s · caminando por el Mar Resplandeciente
- FUERA 590–600 (negro)
- olXY9ILcmLo 645–1050 s · VIRGIL (supermutante) en su cueva, subtítulos
- FUERA 1100+ (misión completada)

**YVSGv6IfPmg** · Gamer Roost · 2160p · 796 s · HUD
- YVSGv6IfPmg 15–100 s · el borde del Mar Resplandeciente con traje antirradiación
- YVSGv6IfPmg 135–180 s · un ciervo y algo que ataca · 215–225 paisaje
- FUERA 290–700 (Pip-Boy, oscuro) y 730+ (tabla Vault-Tec)

**pUuCAg7tPI0** · Culveyhouse · 2160p · 860 s · HUD
- FUERA 15–30 (rótulo del youtuber «Episode 90 The F.E.V. Lab!») y 145–240 (terminal)
- pUuCAg7tPI0 60–70 s · científica del Instituto
- pUuCAg7tPI0 95–112 s · una sala blanca del INSTITUTO con consolas
- pUuCAg7tPI0 275–625 s · pasillos blancos y la sección de BioCiencia del Instituto (plantas)
- pUuCAg7tPI0 660–800 s · el LABORATORIO FEV, viejo y oxidado
- FUERA 830+ (negro)

**7d8Q7m8MR_g** · Solid Stealth · 1440p · 320 s · SIN HUD, colores saturados
- 7d8Q7m8MR_g 5–12 s · Sanctuary antes de la guerra · 20–60 la gente corre · 72 soldado · 88 vertibird
- 7d8Q7m8MR_g 100–110 s · la plataforma del refugio
- 7d8Q7m8MR_g 114–126 s · la BOMBA: el destello y la onda vistos desde la plataforma
- FUERA 130–140 (negro)
- 7d8Q7m8MR_g 150–235 s · el Refugio 111 por dentro · 248 cápsula · 290–310 desde la cápsula

## c7 (Far Harbor)
**B0wSCFBJcSs** · Bethesda Softworks · 1080p · 79 s · tráiler oficial de Far Harbor
- FUERA 0–3 (ESRB) y 9–11 (logo)
- B0wSCFBJcSs 4–8 s · el muelle de FAR HARBOR en la niebla
- B0wSCFBJcSs 12–24 s · un cartel en la niebla, el pueblo, el bosque con niebla
- FUERA 26 (negro)
- B0wSCFBJcSs 28–35 s · de noche; el viejo Longfellow con escopeta
- B0wSCFBJcSs 36–50 s · niebla verde (36-43), los Hijos del Átomo (44-46), servoarmadura en la niebla (48-50)
- B0wSCFBJcSs 52–62 s · árboles de la isla, habitantes, una criatura
- FUERA 64–66 (negro) · 68–70 DiMA y 72–75 título (después de duración − 10)

**qF93O3H_cXU** · Baziklet · 2160p · 2366 s
- qF93O3H_cXU 40–300 s · DiMA de cerca SIN HUD (subtítulos)
- qF93O3H_cXU 400–540 s · diálogos con HUD · 760–780 synth · 1000–1010 servoarmadura · 1120–1130 DiMA
- qF93O3H_cXU 1240–2070 s · niebla y combates con HUD · 2180–2310 servoarmadura dorada

**us8Kx7ED_WE** · Father · 1080p · 140 s
- us8Kx7ED_WE 0–12 s · la casa de Avery
- us8Kx7ED_WE 15–35, 40–60 y 90–130 s · la CAPITANA AVERY (canosa, chaleco) junto a la lámpara
- us8Kx7ED_WE 38 y 85–88 s · Allen Lee (el jugador, tricornio)

**bfSvn3rODMM** · Father · 1080p · 202 s · luz verde
- bfSvn3rODMM 5–80 s · el laboratorio secreto de DiMA (35 synth; 45–66 un synth con sombrero)
- FUERA 86 (negro)
- bfSvn3rODMM 95–190 s · los QUIRÓFANOS VERDES donde cambiaron a Avery

**8H8mz8okaj8** · Father · 1080p · 309 s · luz verde
- 8H8mz8okaj8 5–299 s · DiMA hablando con el Superviviente (tricornio); DiMA en 8, 39–131 y 178–271

**6PylLZkwf6w** · RPG Rat · 1440p · 3830 s (bajado 0-2400) · HUD bajo
- 6PylLZkwf6w 60 s · Far Harbor de día · 180 escalones
- 6PylLZkwf6w 300–540 s · DiMA
- 6PylLZkwf6w 660–780 s · un hombre en el Nucleus · 900 Kasumi · 1140–1380 diálogos
- FUERA 1020 y 2220 (terminal) y 1500–1740 (inventario)

## c8 (Nuka-World)
**DIneiOpuS2M** · Bethesda Softworks · 1080p · 103 s · tráiler oficial de Nuka-World
- FUERA 0–4 (negro)
- DIneiOpuS2M 6–12 s · pantalla de una atracción con la mascota de Nuka-Cola
- DIneiOpuS2M 12–20 s · el parque NUKA-WORLD y un robot de Nuka-Cola
- DIneiOpuS2M 22–25 s · un incursor bebiendo · 27–30 cueva
- DIneiOpuS2M 31–35 s · el boliche «Nuka Rollers» (juego de feria) · 36–40 el letrero «Nuka-Galaxy»
- DIneiOpuS2M 42–46 s · la mascota botella · 47–51 incursora · 52–56 la torre de la Zona Galáctica
- DIneiOpuS2M 57–61 s · Dry Rock Gulch (el oeste) · 62–66 incursores · 67–76 combate
- DIneiOpuS2M 77–81 s · los alienígenas · 83–87 montaña rusa · 88–92 la PUERTA de Nuka-World
- FUERA 93+ («Book your Wasteland Vacation» y fallout4.com)

**6HwF3H2x6WM** · GameScapes · 720p · 3600 s (bajado 0-2400) · ambiente de Nuka-World, SIN HUD, planos fijos de ~2 min
- 6HwF3H2x6WM 60–180 s · la PUERTA de Nuka-World
- 6HwF3H2x6WM 300 s · el letrero «Nuka-Town USA»
- 6HwF3H2x6WM 420–540 s · el cohete-botella de Nuka-Cola estrellado
- 6HwF3H2x6WM 660 s · Kiddie Kingdom con la noria · 780–900 ruinas del castillo
- 6HwF3H2x6WM 1000–1040 s · el castillo de KIDDIE KINGDOM
- 6HwF3H2x6WM 1140 s · puesto de Nuka-Cola de noche
- 6HwF3H2x6WM 1260–1380 s · la entrada de Safari Adventure
- 6HwF3H2x6WM 1500–1740 s · la noria al atardecer · 1860–1980 la estatua de oso · 2100 diner del trébol · 2220–2340 montaña rusa

**Y43q_OVHZlk** · Father · 1080p · 623 s · SIN HUD
- Y43q_OVHZlk 15–110 s · la jaula y la puerta
- Y43q_OVHZlk 170–600 s · PORTER GAGE (cresta, parche, armadura) en el Fizztop Grille con vista al parque
- Y43q_OVHZlk 140, 234 y 607 s · el Superviviente (tricornio)

**S8T0Qd7LnEA** · FGJ · 2160p · 1219 s · HUD y marca
- S8T0Qd7LnEA 30 s · Nuka-Town · 91 el Fizztop
- S8T0Qd7LnEA 150–275 s · GAGE de cerca
- S8T0Qd7LnEA 395–520 s · incursor con casco (Discípulos)
- S8T0Qd7LnEA 640–765 s · MAGS BLACK (rubia), jefa de los Operadores
- S8T0Qd7LnEA 820–950 s · MASON y la Manada
- S8T0Qd7LnEA 1125–1190 s · Gage · FUERA 1067 (negro)

**vDclL_cKdxQ** · Father · 1080p · 483 s
- vDclL_cKdxQ 10–15 s · sala con cortinas
- vDclL_cKdxQ 30–430 s · la CABEZA de John-Caleb Bradberton en su frasco con la máquina; Sierra Petrovita (35, 130, 370); el Superviviente (105; 250 con la bandera)
- vDclL_cKdxQ 445 s · escalera · FUERA 471 (nota)

**2NHXwkNDGiQ** · FGJ · 2160p · 661 s · HUD y marca
- 2NHXwkNDGiQ 15–55 s · Sanctuary con servoarmadura · FUERA 83 (Pip-Boy)
- 2NHXwkNDGiQ 116–215 s · de noche (182: rótulo del juego «NUKA-WORLD TRANSIT CENTER»)
- 2NHXwkNDGiQ 345–415 s · Harvey herido, sentado
- 2NHXwkNDGiQ 510–615 s · el tren, a oscuras · FUERA 479 y 644

**DDkw92U280Y** · Father · 1080p · 1040 s · HUD bajo
- DDkw92U280Y 25–30, 180–185, 335–345 y 750–1014 s · un vendedor (sombrero) frente al letrero «MARKET»
- DDkw92U280Y 440 s · el Fizztop · 598 incursor con cresta · FUERA 286 (mensaje) y 650 (VATS)

## c9 (los Minutemen y El Castillo)
**G6ep0u7r7LE** · Jokermeister · 1080p · 107 s · SIN HUD
- G6ep0u7r7LE 0–20 s · un Minuteman de pie en EL CASTILLO · FUERA 29 (Pip-Boy)
- G6ep0u7r7LE 35–47 s · la bengala de humo
- G6ep0u7r7LE 50–97 s · la ARTILLERÍA del Castillo dispara, con la bandera de los Minutemen y Boston al fondo (72 el disparo; 78–97 explosiones a lo lejos)

**LyNmNgYwyb4** · FGJ · 2160p · 783 s · HUD y marca, de noche
- LyNmNgYwyb4 20–60 s · EL CASTILLO de noche · 98 Preston
- LyNmNgYwyb4 137–760 s · combate con la reina mirelurk y sus crías en el Castillo (oscuro) · FUERA 333, 489 (VATS) y 646 (menú)

**DeOHq6ZxsWE** · FGJ · 2160p · 518 s · HUD y marca · «The First Step»
- DeOHq6ZxsWE 35–70 s · un hombre de traje en un búnker · FUERA 91 (negro)
- DeOHq6ZxsWE 110–375 s · tiroteo en un pueblo de ladrillo con incursores
- DeOHq6ZxsWE 400 s · un hombre de cerca · FUERA 427 (negro)
- DeOHq6ZxsWE 450–503 s · PRESTON con los colonos de Tenpines · FUERA 505 (misión)

**zfmybM8QO60** · Jason's Video Games Source · 1080p · 118 s · HUD
- FUERA 0–35 (menú de taller)
- zfmybM8QO60 38–95 s · PRESTON con su mosquete láser junto al transmisor de RADIO LIBERTAD, de noche (oscuro)
- FUERA 97 y 115 (rótulos de misión)

**lwaIDnE4K38** · Gamer's Little Playground · 1080p · 921 s · HUD de servoarmadura · el final de los Minutemen
- lwaIDnE4K38 0–30 y 150–260 s · el cuarto de PADRE en el Instituto · 60–75 PADRE en la cama, de cerca
- lwaIDnE4K38 110–120 s · servoarmadura
- lwaIDnE4K38 285–310 s · el REACTOR del Instituto brillando
- lwaIDnE4K38 340–350 s · ascensor · 390 synths · 430–440 cielo · 480–490 destello blanco
- lwaIDnE4K38 520–560 s · la cinemática final en blanco y negro · FUERA 570–580 (negro)
- lwaIDnE4K38 615–630 s · PRESTON de cerca
- lwaIDnE4K38 660–675 s · servoarmadura en el Castillo · 705–725 colonos y un niño en el Castillo
- lwaIDnE4K38 750–770 s · servoarmadura al atardecer · 800–810 casco · FUERA 850 (terminal) y 890+ («Click here to watch»)

**6f20UQXyML0** · MagitekPilot VODs · 720p · 1989 s · HUD · «Old Guns» (floja)
- 6f20UQXyML0 50 s · Ronnie Shaw a oscuras · 150–250 el Castillo de noche · 547–646 Nick
- 6f20UQXyML0 1243–1343 s · combate · 1641–1740 Ronnie Shaw en la armería
- FUERA 945, 1044, 1144, 1442, 1541 y 1939

## c10 (el Ferrocarril)
**mxzGXMD6n9w** · Jason's Video Games Source · 1080p · 74 s
- mxzGXMD6n9w 2–17 s · el jardín interior del INSTITUTO
- mxzGXMD6n9w 24–28 s · Z1-14 (synth de negro)
- mxzGXMD6n9w 31–64 s · LIAM BINET (Patriot), de espaldas en el jardín

**pHUGyLOut0g** · FGJ · 2160p · 998 s · HUD y marca · «Road to Freedom»
- pHUGyLOut0g 75 s · el jugador · 125–225 calles de Boston · FUERA 274 y 673 (Pip-Boy)
- pHUGyLOut0g 324–524 s · el Sendero de la Libertad (combate) · FUERA 574 (negro) · 623 túnel
- pHUGyLOut0g 720–775 s · el MEDALLÓN «Freedom Trail» en el muro (la puerta escondida del Ferrocarril)
- pHUGyLOut0g 823–873 s · el jugador con casco
- pHUGyLOut0g 920–975 s · DESDEMONA (pelirroja), líder del Ferrocarril

**0MSlOl8mwD0** · FGJ · 2160p · 1855 s · HUD y marca · «Tradecraft» (floja)
- 0MSlOl8mwD0 46 s · hombre en camiseta · 139 el jugador
- 0MSlOl8mwD0 222–236 s · DEACON (sombrero, lentes, gabardina verde) en la niebla (222–246 comprobado; 238 es el jugador)
- 0MSlOl8mwD0 1809 s · agentes del Ferrocarril

**6a9DKTkl2ig** · SEMPITERNAL XIX · 1080p · 1409 s · HUD de servoarmadura + un LOGO triangular arriba a la derecha (recortar) · «The Nuclear Option», final del Ferrocarril
- 6a9DKTkl2ig 35 s · el Instituto · 106 científico · 176 Desdemona · 247–317 combate a oscuras
- FUERA 458–528 (mira de francotirador) y 810 (terminal)
- 6a9DKTkl2ig 599–669 s · Padre en la cama · 740 servoarmadura · 880 ascensor · 951 synth · 1021 Desdemona
- 6a9DKTkl2ig 1092 s · Tinker Tom
- 6a9DKTkl2ig 1108–1150 s · Desdemona al atardecer (1110), el destello del INSTITUTO ESTALLANDO visto desde el vertibird (1120–1130; arriba a la izq. «Classical Radio signal lost»), la columna de humo (1140) · FUERA 1155 (negro)
- 6a9DKTkl2ig 1162–1233 s · la cinemática final en blanco y negro (1162 silueta del Superviviente con la explosión)
- 6a9DKTkl2ig 1303 s · Desdemona · 1360–1395 el cuartel del Ferrocarril al atardecer

**KiV0S-eHV_Y** · Twothless · 720p · 513 s · HUD · «Rockets' Red Glare»
- KiV0S-eHV_Y 13–64 s · dentro del PRYDWEN (soldado de la Hermandad, pasillos)
- KiV0S-eHV_Y 90–330 s · combates dentro
- KiV0S-eHV_Y 346–372 s · vertibirds y láseres · 398–423 el vertibird volando
- KiV0S-eHV_Y 425–465 s · el PRYDWEN EXPLOTA en llamas sobre el aeropuerto, visto desde el vertibird (430, 440, 449 y 458 comprobados; 449 subtítulo de Tinker Tom)
- KiV0S-eHV_Y 475–500 s · soldado de la Hermandad

**05u9wLG2biU** · Jason's Video Games Source · 1080p · 383 s · HUD
- FUERA 10 (Pip-Boy) y 163–201 (objeto, menú)
- 05u9wLG2biU 29–125 s · dentro del PRYDWEN (soldado, pasarelas, hangar; 48 un tripulante calvo)
- 05u9wLG2biU 144 s · Deacon de rojo
- 05u9wLG2biU 220–278 s · de noche: láseres y explosiones contra el Prydwen (HUD de servoarmadura)
- 05u9wLG2biU 297 s · rótulo «Nordhagen Beach»
- 05u9wLG2biU 316–335 s · el PRYDWEN ARDIENDO en el cielo de noche
- 05u9wLG2biU 354–373 s · Deacon a oscuras

**4qo-hPgq7xQ** · Mercenary Mulluns · 720p · 95 s · HUD · «Blind Betrayal»
- 4qo-hPgq7xQ 2–12 s · llegando al búnker
- 4qo-hPgq7xQ 17–36 s · el ELDER MAXSON (abrigo de piel) frente al búnker · FUERA 40 (Pip-Boy)
- 4qo-hPgq7xQ 45–83 s · Maxson (45); MAXSON MUERE (50–70, con sangre; 74 rótulo «Blind Betrayal»)

## c11 (el Superviviente y Shaun)
**YjFmaYR5diE** · Turtleshellsman · 720p · 95 s · la cinemática final en blanco y negro
- YjFmaYR5diE 2 s · blanco
- YjFmaYR5diE 5–14 s · la SILUETA del Superviviente con el TRAJE DEL REFUGIO frente a la explosión
- YjFmaYR5diE 17–35 s · Sanctuary antes; la casa (26 la cocina con Codsworth; 31–35 la CUNA de Shaun)
- FUERA 40 (negro)
- YjFmaYR5diE 45–78 s · ruinas · 78 servoarmadura
- YjFmaYR5diE 82–85 s · el Superviviente con traje del refugio y Albóndiga se alejan (sigue hasta 88; el tope es 85)

**SO0lKGhklBE** · Illumi Nati · 720p · 52 s · HUD bajo
- FUERA 1–4 (Pip-Boy)
- SO0lKGhklBE 7–42 s · SHAUN SYNTH (niño, traje blanco del Instituto) en el laboratorio, con un científico (9–14)

**9Slv_fLThE8** · KeKDee · 1080p · 120 s · HUD bajo
- 9Slv_fLThE8 3–39 s · SHAUN (camisa a rayas) en el PRYDWEN con el jugador («Quantum», traje de vuelo de cuero); 15 subtítulo «Is it true? Did you really blow up the Institute?» (comprobado)
- FUERA 45–51 y 99 (Pip-Boy, menú)
- 9Slv_fLThE8 57–98 s · Shaun de pie
- 9Slv_fLThE8 105–110 s · Shaun; 111–117 camina por las pasarelas y la escotilla redonda del Prydwen (el tope es 110)

**9TyTf-6NkUo** · Rhino · 720p · 145 s
- FUERA 4 (Pip-Boy), 18–33 (pantalla de objeto) y 90–141 (Pip-Boy)
- 9TyTf-6NkUo 11 s · casa · 40 páramo
- 9TyTf-6NkUo 47–83 s · SHAUN (camisa a rayas) afuera, junto a un Minuteman (62, gorra)

**eb3SKlKZ58Y** · Voice Acting in Games · 1080p · 851 s · plano FIJO («todas las frases»)
- eb3SKlKZ58Y 20–830 s · la CARA de Shaun synth de cerca, con el traje del Instituto, sin moverse

**kCoTIKifpnw** · Gustavo Mckinley · 720p · 99 s · juego en español, subtítulos en español
- kCoTIKifpnw 2–42 s · el Superviviente con el TRAJE DEL REFUGIO y Shaun (camisa a rayas) en la niebla (17: el Superviviente y Codsworth)
- FUERA 47–52 (Pip-Boy)
- kCoTIKifpnw 57–89 s · el Superviviente con traje del refugio junto a una mesa de trabajo

**ochMuiYY1uY** · Nak Games TV · 720p · 198 s
- FUERA 0–8 (logo «SHARE factory»)
- ochMuiYY1uY 15–114 s · PADRE en su cama, con el jugador en servoarmadura (subtítulos)
- ochMuiYY1uY 124–183 s · la cinemática final en blanco y negro · 193 blanco

## c12 (el Instituto y la utilería de la serie)
**wxKlqhMe74I** · FluffyNinjaLlama · 1080p · 99 s · HUD
- wxKlqhMe74I 2–22 s · LIBERTY PRIME HACKEADO, de cerca (subtítulos «Liberty Prime»)
- wxKlqhMe74I 27 s · Prime · 32–37 el destello del teletransporte
- wxKlqhMe74I 42–52 s · el PRYDWEN EXPLOTA sobre el aeropuerto, visto desde la orilla
- wxKlqhMe74I 57–67 s · lo mismo, con rótulos de misión arriba a la izquierda
- wxKlqhMe74I 72–89 s · asentamiento y diálogos

**dvBvgzMNBbE** · bach ovun · 720p · 707 s · HUD · final de los Minutemen
- dvBvgzMNBbE 18 s · ascensor · 53 «Mass Fusion Executive Suite»
- dvBvgzMNBbE 70–82 s · el DETONADOR rojo con Boston abajo (75, 82 comprobados)
- dvBvgzMNBbE 85–92 s · el INSTITUTO ESTALLA: el hongo (88 comprobado)
- dvBvgzMNBbE 93–110 s · PRESTON mira el hongo desde la azotea (95 comprobado)
- dvBvgzMNBbE 124–159 s · la cinemática final en blanco y negro · 194 servoarmadura
- dvBvgzMNBbE 230–300 s · Preston y los Minutemen en la azotea · 336 Boston desde arriba
- dvBvgzMNBbE 371–407 y 619–654 s · blanco y negro · FUERA 442 (negro) y 583 (blanco) · 477–513 y 689 Preston

**KCPVj1NXTWU** · Apocalypto · 1080p · 37 s · serie T1, franjas de cine, sin marca
- KCPVj1NXTWU 1–3 s · LUCY · 5–6 el AULA del refugio · 8 Lucy
- KCPVj1NXTWU 10–14 s · Lucy DESPLIEGA LA BANDERA de la República de Nueva California
- KCPVj1NXTWU 16–27 s · Lucy de cerca y la bandera (29–36 ventana y aula: después del tope)

**2m2-Kb-lAGA** · Dummies · 800p · 72 s · serie T1
- 2m2-Kb-lAGA 2 s · la maqueta de Shady Sands · 5–16 Lucy y el aula
- 2m2-Kb-lAGA 20–38 s · el PIZARRÓN con la línea del tiempo de la RNC
- 2m2-Kb-lAGA 41–48 s · Lucy y el aula · 52 la bandera · 55–62 Lucy

**TkpH7SKu1jg** · Prime Video · 1080p · 191 s · serie T2, marca prime abajo a la izquierda
- TkpH7SKu1jg 5 s · la oficina de la bóveda de Vault-Tec en Las Vegas
- TkpH7SKu1jg 14–24 s · LUCY y HANK · 33 la sala
- TkpH7SKu1jg 43–53 s · los yermeros amarrados a sillas
- TkpH7SKu1jg 60–65 s · HANK en la CONSOLA del BOTÓN ROJO
- TkpH7SKu1jg 72–167 s · las sillas de lavado de cerebro y la pelea · 177 Lucy · FUERA 185+

**2nQ8GO8V8bc** · Prime Video · 1080p · 153 s · serie T2E8
- FUERA 0–6 (tarjeta «Season Two, Episode Eight»)
- 2nQ8GO8V8bc 9–13 s · ciudad en el desierto
- 2nQ8GO8V8bc 17–118 s · Lucy (vestido amarillo) y un hombre en un piso alto con la pantalla «SIGNAL LOST»
- 2nQ8GO8V8bc 124–128 s · el Necrófago con sombrero · 132–136 el desierto · FUERA 140+

**cXeXwNYU5ec** · RajmanGaming HD · 1080p · 110 s · HUD; DUDOSA: marca «RajmanGamingHD» abajo a la izquierda (recortar)
- cXeXwNYU5ec 3–52 s · un refugio con Albóndiga · FUERA 58 (tarjeta del arma)
- cXeXwNYU5ec 62–100 s · el CRIOLATOR disparando hielo en las calles de Boston

**nI_sPsUI28E** · VrejGaming · 1080p · 787 s · HUD · Liberty Prime
- nI_sPsUI28E 20 s · consola
- nI_sPsUI28E 98, 295 y 374 s · LIBERTY PRIME caminando por Boston
- nI_sPsUI28E 400–460 s · explosión de una bomba (405) y Liberty Prime caminando entre las casas (420, 440, 455 comprobados; el lanzamiento de la bomba no se ve claro)
- nI_sPsUI28E 492–571 s · Prime caminando · 610 láser · 649 servoarmadura · 728 Prime con láseres
- FUERA 689 (Pip-Boy) y 767 (rótulo)

**MgSbUWUtNNo** · Snoopy plays PS4 · 720p · 160 s · DUDOSA: HUD MORADO
- FUERA 0–5 (rótulo «Sn99py plays») y 156+ («Like Comment Subscribe»)
- MgSbUWUtNNo 12–148 s · Liberty Prime contra la Hermandad en el puente al atardecer · 116–140 explosiones

## c13 (la Hermandad de la Commonwealth)
**Cnwa2PWdsEQ** · Amazon Prime Video UK · 1080p · 242 s · serie T1, franjas de cine
- Cnwa2PWdsEQ 6–54 s · los ESCUDEROS de la Hermandad en el hangar de la base
- Cnwa2PWdsEQ 66 s · la base desde el aire
- Cnwa2PWdsEQ 72–90 s · los escuderos salen corriendo a ver ATERRIZAR EL DIRIGIBLE con vertibirds (76, 80 y 84 comprobados; el nombre no se lee a 360p)
- Cnwa2PWdsEQ 91–115 s · Maximus y los escuderos miran arriba · 127 un caballero
- Cnwa2PWdsEQ 139–175 s · entrenamiento en el desierto · 187–199 hangar de servoarmaduras · 211 Maximus niño · FUERA 222+

**Plgr4QxiIGY** · Huell Babineaux · 1080p · 84 s · serie T2E2, franjas, sin marca
- Plgr4QxiIGY 2–23 s · pelea en el hangar (Maximus en el suelo)
- Plgr4QxiIGY 6–44 s · el VERTIBIRD DE XANDER aterriza en el hangar · 36 los mayores miran
- Plgr4QxiIGY 46–58 s · XANDER HARKNESS baja (chamarra de borrego)
- Plgr4QxiIGY 61–65 s · los mayores · 68–74 los escuderos formados (76–83 Xander y Maximus de cerca: después del tope)

**L6CMYxmp2Cc** · Athan «Wired» Hilaki · 1080p · 100 s · serie T2, franjas
- L6CMYxmp2Cc 2 y 12 s · XANDER con la servoarmadura abierta · 7 un hombre de gorra
- L6CMYxmp2Cc 17 y 32 s · Maximus en su casco · 22–27 la gente de la EMBOTELLADORA · 37 Xander
- L6CMYxmp2Cc 42–62 s · servoarmaduras (52 disparo) · 57 piezas de robot
- L6CMYxmp2Cc 67–90 s · el cuidador (camisa roja) y los niños necrófagos · 77 Xander

**eX7_Gfj95YU** · Amazon Prime Video UK · 1080p · 190 s · serie T2, franjas
- eX7_Gfj95YU 5 s · Maximus en el casco · 14–43 la embotelladora
- eX7_Gfj95YU 52–71 s · los NIÑOS NECRÓFAGOS
- eX7_Gfj95YU 81–90 s · servoarmaduras · 100–109 el cuidador · 119 Xander en servoarmadura
- eX7_Gfj95YU 128–157 s · servoarmaduras y un disparo · 166 el cuidador · FUERA 172+

**Nj7ivPkCthA** · A Mug Of Ale Is Always… · 1600p · 290 s · serie T2 (resubida), franjas · «los mayores llegan y hablan de la guerra civil»
- Nj7ivPkCthA 7–36 s · escuderos y soldados de la Hermandad en los barracones
- Nj7ivPkCthA 45–56 s · torre de vigía, y EL DIRIGIBLE con un vertibird en el cielo (51 comprobado)
- Nj7ivPkCthA 60–90 s · los escuderos miran
- Nj7ivPkCthA 94–220 s · el CONSEJO DE MAYORES a la mesa, bajo el estandarte de la Hermandad (100 comprobado), con servoarmaduras detrás (138); un mayor canoso de cicatriz y bufanda (200)
- Nj7ivPkCthA 222–232 s · el HANGAR con la enorme bandera de la Hermandad, servoarmaduras formadas y la tropa (225 comprobado)
- Nj7ivPkCthA 235–280 s · una mayor (239), el piloto calvo (254), mayores a la mesa (268), un soldado (283: después del tope)

**6VxH6gK0udY** · Huell Babineaux · 1080p · 253 s · serie T2E4, franjas
- 6VxH6gK0udY 6–19 s · servoarmadura en un comedor
- 6VxH6gK0udY 32–57 s · una MAYOR de la Hermandad (abrigo de piel)
- 6VxH6gK0udY 82–133 s · la mayor y otro mayor conversan · 145 el comedor · 171 servoarmadura con el estandarte de la Hermandad
- 6VxH6gK0udY 183–221 s · una joven
- 6VxH6gK0udY 232–243 s · el desierto con VERTIBIRDS y una explosión: la guerra civil

**mWk7AnyR41E** · Papa_Kez · 720p · 88 s · HUD mínimo
- mWk7AnyR41E 2 s · Nick en luz verde · FUERA 11–15 (terminal)
- mWk7AnyR41E 22–78 s · el PRYDWEN LLEGA de día con vertibirds y cielo rosado (72–78 Nick en primer plano)

**6bXDohPOnUI** · Kleowyn · 720p · 80 s · HUD mínimo
- FUERA 2–6 (terminal)
- 6bXDohPOnUI 14–42 y 54–70 s · el PRYDWEN llega DE NOCHE con reflectores (44–52: rótulo «Reveille» arriba a la izquierda)

**EmGMKo_2ntc** · FluffyNinjaLlama · 1080p · 219 s
- EmGMKo_2ntc 5–50 s · el Prydwen llega al anochecer (USADO 0–56 en fo_yermo_capital: NO usar)
- EmGMKo_2ntc 60–203 s · los compañeros comentan, oscuro y con rótulos (Piper 60/170, Nick 71–82, MacCready 104, Codsworth 126/159, Cait 137–148, Strong 181, Preston 192)

**MK8zgi9UiH0** · SilentGamer · 720p · 201 s
- MK8zgi9UiH0 5 s · la cubierta del Prydwen
- MK8zgi9UiH0 15–186 s · el ELDER MAXSON (barba, abrigo de piel) da su discurso en el puente del Prydwen (126 Piper y Maxson; 176 Piper y Nick) · FUERA 196 (rótulos)

**lDl3wE9ktUc** · Chuel · 720p · 143 s · HUD de servoarmadura
- lDl3wE9ktUc 4–32 s · vertibird junto al Prydwen · 39–75 láseres · 82 vertibird · 89–97 rótulos de misión
- lDl3wE9ktUc 102–133 s · el PRYDWEN SE ESTRELLA en llamas

**S8m8_oxOOKQ** · ziebras · 720p · 452 s · HUD de servoarmadura
- S8m8_oxOOKQ 5–15 s · el Prydwen estalla de noche · FUERA 34 (rótulo «Nuclear Family») y 56 (negro)
- S8m8_oxOOKQ 75–150 s · los RESTOS DEL PRYDWEN ardiendo en el aeropuerto
- S8m8_oxOOKQ 169–330 s · dentro de los restos (oscuro; 282 luz amarilla)
- S8m8_oxOOKQ 345–440 s · los restos en llamas

**ZUfCCyfggxI** · Duck360Gaming · 1080p · 1859 s · HUD de servoarmadura · final de la Hermandad
- ZUfCCyfggxI 46 s · una soldado de la Hermandad
- ZUfCCyfggxI 139 s · LIBERTY PRIME en su andamio del aeropuerto
- ZUfCCyfggxI 232–883 s · Liberty Prime camina de noche · 976 láser
- ZUfCCyfggxI 1069 s · el Instituto · 1162 PADRE en la cama · FUERA 1255 (terminal) · 1348 el reactor · 1441 synth · 1534 detonador · 1627 blanco y negro
- ZUfCCyfggxI 1720 s · el ELDER MAXSON con un paladín · 1813 el capitán de lanceros

## mundo (la serie relanza el juego)
**dRpy9SYCxuk** · PlayStation · 2160p · 141 s · tráiler de la Edición Aniversario
- FUERA 0–6 (Bethesda, ESRB), 23–28 (tarjeta de premios) y 135+ (portada)
- dRpy9SYCxuk 9–14 s · el Superviviente sale del refugio · 16–20 logo
- dRpy9SYCxuk 30–34 s · autopista
- dRpy9SYCxuk 37–42 s · el PRYDWEN y el Superviviente con traje del refugio mirándolo
- dRpy9SYCxuk 44–62 s · se mete en la servoarmadura (44–48), combate (51–55), el letrero «WELCOME» (58–62)
- FUERA 65–70 (negro)
- dRpy9SYCxuk 72–131 s · perro, servoarmadura, sanguinario (86–90), incursor (93–97), sala Vault-Tec con el logo (100–104), billar, robots, destello de bomba (121–125), Albóndiga (128–131)

**ivStn8l6_9w** · Bethesda Softworks UK · 1080p · 172 s · tráiler de lanzamiento PEGI (corta cada 1-2 s)
- FUERA 0–5 (negro) y 157+ (logo, fecha)
- ivStn8l6_9w 11–15 s · Nora y la cuna de Shaun antes de la guerra
- ivStn8l6_9w 20–49 s · la puerta del refugio con luz (22), ruinas (30), pueblo en llamas (39), apuntando (47)
- ivStn8l6_9w 54 s · el PRYDWEN desde abajo al atardecer (comprobado) · 56 servoarmadura en un taller (comprobado)
- ivStn8l6_9w 63–67 s · servoarmadura · 72 calles · 74 DIAMOND CITY de noche (comprobado)
- ivStn8l6_9w 82–153 s · Diamond City, el Mar Resplandeciente (108), disparos, una pelirroja (125), un synth (142), servoarmadura y Albóndiga (151)

**i8qRasXF2pY** · Amazon Prime Video UK · 1080p · 153 s · tráiler oficial de la serie T1, franjas
- i8qRasXF2pY 4 s · el pasillo del refugio · 11–19 LUCY sale del refugio · 27–34 el desierto
- i8qRasXF2pY 40–45 s · tarjeta «and the acclaimed video game creator TODD HOWARD»
- i8qRasXF2pY 50 s · criatura · FUERA 55–60 (tarjeta)
- i8qRasXF2pY 63–68 s · el DIRIGIBLE y vertibirds sobre la base
- i8qRasXF2pY 73 s · servoarmadura · 80 morador · 88 el Necrófago · 96 puerta · 103 el supervisor · 111 Maximus · 119 boca de criatura
- i8qRasXF2pY 126–136 s · Los Ángeles antes, y la BOMBA estalla (134)
- i8qRasXF2pY 140–143 s · el logo «Fallout» (sigue hasta 145; 147–152 «New series 12 April», después del tope)

**4XVSp81uDJc** · VarietyBananza · 1080p · 32 s · serie T2E1; DUDOSA: parece grabado de una pantalla
- 4XVSp81uDJc 0–15 s · Cooper Howard en su convertible azul con el perro, en la calle de antes de la guerra
- 4XVSp81uDJc 16–22 s · el camión de VAULT-TEC; un hombre de sombrero (21–22) que mira a cámara: el cameo de TODD HOWARD según el título (23–27 se va con su maleta, después del tope)

## cierre (Prydwen, Skyrim)
**7C-lKLzL2hE** · Groove's Games · 720p · 312 s · DUDOSA: el jugador VUELA junto al Prydwen con una trampa/mod
- FUERA 5–10 (rótulo «Flying with the Prydwen»), 101 (logo del canal) y 39–210 (el personaje volando)
- 7C-lKLzL2hE 20–30 s · vertibird
- 7C-lKLzL2hE 226–300 s · SOLO EL PRYDWEN, desde abajo y de lado, con vertibirds y Boston al fondo (usable)
- 7C-lKLzL2hE 304 s · la cubierta

**aBL0ann5c0w** · Twothless · 720p · 2588 s · SKYRIM con HUD
- aBL0ann5c0w 65–1360 s · combates · 453 fuego de dragón · 970 dragón en vuelo · 1488 dragón en el cielo
- aBL0ann5c0w 1866–1881 s · ALDUIN sobrevuela entre picos con niebla (subtítulos «Alduin:…»; 1866 aviso «Defeat Alduin»)
- aBL0ann5c0w 2135 s · la CABEZA de Alduin
- aBL0ann5c0w 2380–2400 s · Alduin en el cielo de Sovngarde
- FUERA 2523 (inventario)
