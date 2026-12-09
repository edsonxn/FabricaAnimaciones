# Formas 3D del Atlas — tes_tesoros_escondidos (9-dic-2026)

(Va aquí y no en `ESTADO.md` porque el director pidió que esta sesión no toque `ESTADO.md`: que él la copie.)
Regla U19/R58: ninguna composición, tipo de capa no gramatical, estilo/entrada de letrero ni recorrido de cámara se repite.

| Toma | Ventana (s) | ★ | Capas no gramaticales | Letrero (estilo/entrada) | Cámara |
|---|---|---|---|---|---|
| at_gancho | 17,1-36,5 | «quince tesoros» → 15 X de mapa del tesoro pintadas a pincel en su sitio real (principio 1) | equis_tesoro (NUEVA), niebla_guerra_t1, peones, brillo_oculto_er1, lamina (Hoja del juramento), zarpas, luz luna | tinta/barrido (SOLSTHEIM), piedra/sube (TEMPLO DE LOS CUCHILLAS) | Skyrim entero → acerca al sur → Falkreath → baja a Cyrodiil → vuelve a la gruta → aleja |
| at_p15 | 41,0-49,6 | «cerradura de nivel adepto» → la ficha de la cerradura flota sobre la choza (2) | iconos_mapa_er1 (pinos y choza de tinta, dibujados para este video), tooltip | — | acerca → gira- → acerca → aleja |
| at_p14 | 101,6-110,6 | «dos trols» → dos medallones con su cara giran sobre el risco sin marcar (1) | faro_t8 (Torre Cuna de Piedra), circulo_tinta_er1 (el risco), ojos (icono, cara de trol) | — | acerca → inclina- → acerca → gira- → aleja |
| at_p13a | 185,1-192,7 | «lo saquean y se van» → las pisadas llegan al pecio y se vuelven (3) | icono_nevado_t5sol (Martillo del Mar), aviso_mision (placa), huellas | — | paneo → acerca → inclina- → aleja |
| at_p13b | 199,7-209,5 | «siguiendo el fondo» → el sello se enciende en el mar y su haz baja al cofre (6) | gota (mar adentro), anillos_puesto_t3 (la punta), sello (haz negativo) | — | inclina+ → acerca → aleja → acerca → aleja |
| at_p12 | 234,4-251,9 | «sin nombre y sin marcador» → sobre el islote nuevo solo cabe un «?» (2) | alfiler_t8 (Guerra de Invierno), losa-islote (un pedazo de mar sube), signo «?», luces (la orilla), ventisca (rocas de hielo) | — | paneo → acerca → gira- → aleja |
| at_p11a | 287,0-295,1 | «la Prisión abandonada» → sus barrotes salen del papel junto a la orilla (1) | jaula, pedazos_aldea_er (la choza destrozada) + ruta azul sobre el cauce dibujado del río Blanco | — | acerca → gira+ → acerca → inclina- → aleja |
| at_p11b | 308,2-314,3 | «el mapa te manda» → el pergamino del mapa IX vuela de la choza a la cascada (3) | pergamino, pozo (la cascada) | pergamino/desenrolla (HONDONADA DEL TIMÓN ROTO) | aleja+paneo → acerca → gira+ → aleja |
| at_p10 | 341,5-354,6 | «lo mejor está fuera» → el brillo de botín fuera de la puerta, ladera arriba (6) | region (la Cuenca teñida, sin subir), pendon (cara del cuervo sombrío), puerta_celda, destello_b | runa/runas (PUNTA DE LA ARPÍA) | inclina+ → acerca → gira- → acerca → inclina- → aleja |
| at_p9 | 394,4-404,6 | «un laberinto de muros de piedra» → los muros brotan en tres anillos con su hueco (1) | empalizada en piedra (3 anillos = un uso), remolino_pon_d (pasan corriendo) | mision/escribe (LABERINTIA), cinta/gira (COLEGIO DE HIBERNALIA) | acerca → inclina+ → aleja |
| at_p8 | 510,0-518,5 | «dentro no hay nada» → las vetas de oro se encienden por la mina y se apagan en «nada» (6) | vetas_oro_e1, carta_cae_f (DIARIO) | — | gira- → acerca → inclina+ → inclina- → aleja |
| at_p7 | 589,6-602,0 | «da la espalda a la entrada» → su mirada sale hacia el fondo y la entrada queda detrás (4) | medallon_er7 (retrato de Gathrik «al fondo espera»), mirada (sale del trono hacia el fondo), flecha corta de la entrada por detrás | oro/zoom (TÚMULO DE LA CUADERNA DEL HIERRO) | paneo → acerca → gira+ → inclina- → aleja |
| at_p6 | 639,5-653,3 | «tres pilares giratorios con una serpiente, una ballena y un águila» → giran y frenan en su animal (6) | pilares_t6 (NUEVA, con sus «piedras enormes» alrededor) | placa/rebote (RUINAS SIN NOMBRE) | acerca → gira- → acerca → inclina- → aleja |
| at_p5 | 732,6-746,5 | «nadie ha abierto desde los tiempos de los enanos» → la puerta del V con su candado que nunca cae (5) | losa-isla de Solstheim (maqueta en el borde, §9.5), estandarte (interior del Templo de Miraak, imagen del juego aclarada: atlas/img/templo_miraak_pendon.png), polvo por las rendijas, puerta (V, candado), nova | cartel/clavo (KAGRUMEZ) | paneo → acerca → gira- → acerca → inclina- → aleja |

## Animaciones nuevas (R48) que suma el Atlas
- **equis_tesoro** (`nucleo/atlas3d/atlas.js`): la X roja de los mapas del tesoro de Skyrim, dos trazos de pincel con filo y charco de tinta; `foco` (una crece y late) y `apaga` (las demás se van). Sirve para cualquier lista de lugares.
- **pilares_t6** (`nucleo/atlas3d/atlas.js`): pilares de piedra hexagonales con un animal tallado a cincel (serpiente, ballena, águila, dibujados en canvas) que brotan del papel, giran y frenan uno a uno de frente con un brillo en el relieve; `piedras` = bloques de roca tosca alrededor. Sirve para cualquier puzle de pilares de las ruinas nórdicas.
- **pinos y choza de tinta** (`atlas/img/pino*.png`, `choza.png`): íconos dibujados con el trazo sepia del papel para lo que el mapa no marca (Guarda Pineda).

## Notas de datos
- Pueblos anclados al ícono DIBUJADO del papel (Falkreath, Helgen, Cauce Boscoso), no a la coordenada calculada.
- La Gruta del Hombre Hinchado cae, por cálculo, encima de la frontera dibujada; en el juego es de Falkreath → se pinta 1 % al sur.
- Solstheim (tesoros V y III) no sale en el papel de Skyrim: en el gancho va como flecha del barco desde Ventalia + letrero «+2»; en at_p5, isla de papel (losa con contorno de isla) en la esquina noreste del Mar de los Fantasmas, a su rumbo real desde Ventalia.
- Comarcas: Hibernalia/Marca Oriental y Haafingar/Marca de Hjaal venían fundidas en `comarcas.json`; partidas el 9-dic por la frontera dibujada (rev/comarcas_partidas.jpg). Hibernalia se alarga 2 % al norte para que la ciudad caiga dentro.
- Ajustados al ícono/comarca dibujada (el cálculo de UESP los deja en la raya o en el mar): Punta de la Arpía, Mina de la Posibilidad Fugaz, Túmulo de la Cuaderna del Hierro, Riften y Puente del Dragón (rev/bordes_4.jpg, rev/g_riften.jpg).
- Caras: Gathrik, el cuervo sombrío y el trol van recortados a la cara (atlas/img/*_cara.png, gathrik_izq/der.png).
