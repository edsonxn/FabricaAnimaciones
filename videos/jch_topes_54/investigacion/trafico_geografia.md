# Carretera federal 54 (MEX-054) · tramo El Remolino – Juchipila – Apozol: tráfico y geografía

Fecha de consulta de todas las fuentes: **3-dic-2026**.
Leyenda: ✅ = verificado en la fuente original (documento oficial abierto y leído) · ⚠ = no verificado en la fuente original (solo resumen de buscador, fuente no oficial o cálculo/estimación nuestra). No se inventó ninguna cifra; los cálculos propios van marcados como tales.

---

## 1. TDPA (SICT, «Datos Viales») en las estaciones cercanas

### Fuente
- Índice oficial de ediciones (2004-2026): https://micrs.sct.gob.mx/index.php/infraestructura/direccion-general-de-servicios-tecnicos/datos-viales ✅
  (el viejo `sct.gob.mx/carreteras/.../datos-viales/` hoy redirige a gob.mx/sict y ya no sirve).
- **Edición más reciente: Datos Viales 2026 (datos del año 2025)**, PDF de Zacatecas:
  https://micrs.sct.gob.mx/images/DireccionesGrales/DGST/Datos_Viales_2026/32%20DV2026_Zacatecas.pdf ✅
  - Tabla de la carretera en la pág. 11 del PDF (folio impreso 1299). Encabezado: «12 CARR: Guadalajara - Zacatecas · CLAVE: 00150 · RUTA: MEX-054 · AÑO: 2025».
  - Introducción (definiciones): https://micrs.sct.gob.mx/images/DireccionesGrales/DGST/Datos_Viales_2026/00%20DV2026_Introduccion.pdf ✅ — dice que el TDPA es «el tránsito diario promedio anual 2025 registrado en el punto generador»; firmada «Ciudad de México, 2025».
- Ediciones anteriores usadas para la serie (mismo formato, misma página 11):
  - DV2025 (datos 2024): https://micrs.sct.gob.mx/images/DireccionesGrales/DGST/Datos_Viales_2025/32_DV2025_Zacatecas.pdf ✅
  - DV2024 (datos 2023): https://micrs.sct.gob.mx/images/DireccionesGrales/DGST/Datos_Viales_2024/32_ZAC_DV2024.pdf ✅
  - DV2023 (datos 2022): https://micrs.sct.gob.mx/images/DireccionesGrales/DGST/Datos_Viales_2023/32_ZAC_DV2023.pdf ✅
- Cómo se leyó: las tablas vienen giradas 90° y `pdftotext` desalinea los nombres de las cifras. Cada fila se reconstruyó por la posición de cada palabra en la página y se comprobó con sus coordenadas GPS y con un recorte de la imagen de la tabla (fila «Apozol» y «T. Izq. Moyahua» leídas a ojo en DV2026). ✅

### Cómo se leen las columnas (definiciones oficiales de la introducción) ✅
- **Km**: kilómetro del punto generador. La carretera se cadena **desde Guadalajara (km 0) hacia Zacatecas**. El límite Jalisco/Zacatecas está en el km 76.49.
- **TE (tipo de estación)**: 1 = el aforo se hizo **antes** del punto generador (en el sentido en que crece el km, o sea del lado de Guadalajara); 2 = en el punto; 3 = después.
- **SC**: 0 = ambos sentidos; 1 = sentido en que crece el km; 2 = sentido en que decrece.
- Clasificación en % del TDPA: M motos, A automóviles, B autobuses, C2/C3 camiones unitarios de 2 y 3 ejes, T3S2/T3S3/T3S2R4 tractocamiones, Otros. Al final vienen los totales A (= motos + autos), B y C (todos los camiones de carga).
- K' (factor de hora de proyecto) y D (factor direccional).

### No hay estación llamada «Juchipila»
En la MEX-054 la SICT no tiene punto de aforo con el nombre de Juchipila ni de El Remolino. Las tres estaciones que rodean el tramo son: ✅

| Estación (LUGAR, texto exacto) | Km | TE | SC | Dónde queda en realidad | Coordenadas del aforador |
|---|---|---|---|---|---|
| **T. Izq. Moyahua** | 106.43 | 1 | 0 | Antes del entronque a Moyahua, del lado de Guadalajara (≈ 13 km en línea recta al sur de El Remolino ⚠ cálculo nuestro) | 21.251194, -103.161737 |
| **Apozol** | 129.28 | 1 | 0 | **Antes de Apozol, o sea ENTRE Juchipila y Apozol**: 4.9 km en línea recta del centro de Juchipila y 2.5 km del de Apozol (⚠ cálculo nuestro con coordenadas INEGI) | 21.448575, -103.093483 |
| **Jalpa** | 159.39 | 1 | 0 | Antes de Jalpa (tramo Apozol–Jalpa) | 21.617393, -103.003633 |

La estación «Apozol» km 129.28 es **la que mide el tramo Juchipila → Apozol**. Entre Moyahua y esa estación (por donde pasan El Remolino y Juchipila) no hay ningún otro aforo.

### TDPA 2025 (Datos Viales 2026, la más reciente) ✅

| Estación | TDPA 2025 | Motos % | Autos % | **Autobuses %** | C2 | C3 | T3S2 | T3S3 | T3S2R4 | Otros | **Camiones de carga (C) %** | K' | D |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T. Izq. Moyahua (km 106.43) | **2,190** | 3.5 | 76.4 | **3.3** | 8.7 | 2.6 | 2.7 | 2.2 | 0.6 | 0.0 | **16.8** | 0.074 | 0.648 |
| **Apozol (km 129.28)** | **4,251** | 3.6 | 77.8 | **2.1** | 8.4 | 1.8 | 3.6 | 1.7 | 0.9 | 0.1 | **16.5** | 0.092 | 0.625 |
| Jalpa (km 159.39) | **5,735** | 2.1 | 81.7 | **2.5** | 7.3 | 1.8 | 1.9 | 0.9 | 1.5 | 0.3 | **13.7** | 0.094 | 0.623 |

Totales de la tabla: Moyahua A 79.9 / B 3.3 / C 16.8 · Apozol A 81.4 / B 2.1 / C 16.5 · Jalpa A 83.8 / B 2.5 / C 13.7.

**Lo mismo en vehículos por día** (⚠ cálculo nuestro = TDPA × %, redondeado; la SICT solo publica los %):
- Apozol (Juchipila→Apozol), 4,251/día: ≈ 701 camiones de carga + ≈ 89 autobuses = **≈ 790 vehículos pesados al día (18.6 %)**; de ellos ≈ 268 tractocamiones articulados (T3S2 + T3S3 + T3S2R4 + otros = 6.3 %); ≈ 153 motos.
- Moyahua, 2,190/día: ≈ 368 camiones + ≈ 72 autobuses (≈ 440 pesados, 20.1 %).
- Jalpa, 5,735/día: ≈ 786 camiones + ≈ 143 autobuses (≈ 929 pesados, 16.2 %).

### Serie 2022-2025 (para ver la tendencia) ✅

| Estación | 2022 (DV2023) | 2023 (DV2024) | 2024 (DV2025) | 2025 (DV2026) |
|---|---|---|---|---|
| T. Izq. Moyahua km 106.43 | 2,332 | 2,348 | 2,382 | 2,190 |
| **Apozol km 129.28** | 4,292 | **4,718** | 4,354 | 4,251 |
| Jalpa km 159.39 | 4,989 | 5,069 | 5,944 | 5,735 |

Clasificación de la estación Apozol en años anteriores ✅:
- 2024: M 2.6 · A 79.7 · B 1.8 · C2 7.8 · C3 2.1 · T3S2 3.9 · T3S3 1.4 · T3S2R4 0.6 · Otros 0.1 → C 15.9 % (K' 0.105, D 0.524).
- 2023: M 2.6 · A 79.1 · B 1.7 · C2 7.7 · C3 2.4 · T3S2 3.8 · T3S3 1.3 · T3S2R4 1.1 · Otros 0.3 → C 16.6 %.
- 2022: M 2.8 · A 78.6 · B 1.5 · C2 8.1 · C3 2.6 · T3S2 3.7 · T3S3 1.4 · T3S2R4 1.1 · Otros 0.2 → C 17.1 %.
- Moyahua 2024: B 3.7 / C 17.1 %; Jalpa 2024: B 2.8 / C 13.7 %.

Observaciones (⚠ lectura nuestra, no la dice la SICT):
- El tránsito casi se duplica entre Moyahua (2,190) y el tramo Juchipila–Apozol (4,251): buena parte de lo que pasa por Juchipila es tránsito de la propia zona (Moyahua–Juchipila–Apozol–Jalpa), no de paso Guadalajara–Zacatecas.
- La estación Apozol bajó 2023 → 2025 (4,718 → 4,251, −9.9 %); Moyahua bajó 8 % de 2024 a 2025.
- En Moyahua y Jalpa los % de clasificación de 2022 y 2023 son idénticos: la SICT parece reutilizar la misma muestra semanal; no tomar esos % como medición nueva de cada año.
- Coordenadas de los aforadores casi iguales en las 4 ediciones (mismo sitio).

### Dato de contexto: el libramiento que SÍ existe en la 54 (Tabasco, Zac.) ✅
Datos Viales 2026, «17 CARR: Libramiento de Tabasco · RUTA: MEX-054 · AÑO: 2025» (pág. 12 del mismo PDF): va de «T. C. Guadalajara - Zacatecas Sur» (km 185.00) a «T. C. Guadalajara - Zacatecas Norte» (km 190.10); estación km 190.10, TE 1, SC 0, **TDPA 3,751**, B 1.8 %, **C 20.3 %**, coordenadas 21.878514, -102.911086. En la carretera principal, a la altura de Tabasco (km 189.40), la SICT registra 3,293 (TE 1) y 4,076 (TE 3).

---

## 2. El Remolino: dónde está, coordenadas y población (INEGI)

Fuente: servicio oficial del **Catálogo Único de Claves Geoestadísticas de INEGI** (marca la fuente: «INEGI. Censo de Población y Vivienda, 2020») ✅
- El Remolino: https://gaia.inegi.org.mx/wscatgeo/v2/localidades/320230041
- Localidades de Juchipila: https://gaia.inegi.org.mx/wscatgeo/v2/localidades/32023
- Municipio de Juchipila: https://gaia.inegi.org.mx/wscatgeo/v2/mgem/32023
- Apozol (cabecera): https://gaia.inegi.org.mx/wscatgeo/v2/localidades/320010001 · municipio: https://gaia.inegi.org.mx/wscatgeo/v2/mgem/32001

| Lugar | Clave INEGI | Municipio | Ámbito | Latitud | Longitud | Altitud | Población 2020 | Viviendas habitadas |
|---|---|---|---|---|---|---|---|---|
| **El Remolino** | 320230041 | **Juchipila** | Rural | **21.3641631** | **-103.1252947** | 1,211 m | **761** | 255 |
| Juchipila (cabecera) | 320230001 | Juchipila | Urbano | 21.4115039 | -103.1192433 | 1,241 m | **5,836** | 1,899 |
| Apozol (cabecera) | 320010001 | Apozol | Urbano | 21.4708769 | -103.0911900 | 1,269 m | **2,608** | 760 |
| Municipio de Juchipila | 32023 | — | — | — | — | — | **12,251** | 3,890 |
| Municipio de Apozol | 32001 | — | — | — | — | — | **6,260** | 1,812 |

- **El Remolino sí pertenece al municipio de Juchipila** y queda **al SUR de la cabecera**, en el lado de Moyahua/Guadalajara de la 54 (≈ 5.3 km en línea recta; ⚠ cálculo nuestro con las coordenadas INEGI). ✅ (ubicación) / ⚠ (distancia calculada)
- Ojo: varias páginas no oficiales se contradicen (una dice que está 5.2 km al norte de Juchipila; Wikipedia en inglés da 2,198 m de altitud). Las coordenadas y altitud de INEGI (sur, 1,211 m) mandan. ⚠ (las páginas no oficiales solo se vieron en el buscador: citypopulation.de, pueblosamerica.com, Wikipedia «El Remolino»)
- Otros datos de El Remolino vistos solo en el buscador (⚠): población 844 en 2010 y 865 en 2000 (citypopulation.de); ahí está la Universidad Politécnica del Sur de Zacatecas y la Feria Nacional de El Remolino (Santa Cruz).
- Mencionado en la orden: el Censo 2020 de INEGI da para el municipio de Juchipila 12,251 habitantes ✅ (mismo número en Wikipedia).

---

## 3. Distancias El Remolino → Juchipila → Apozol

| Tramo | En línea recta (⚠ cálculo nuestro, coordenadas INEGI) | Por carretera (⚠ ruteo OSRM sobre OpenStreetMap, no oficial) |
|---|---|---|
| El Remolino → Juchipila (plaza) | 5.3 km | **5.6 km** (5,562 m) |
| Juchipila (plaza) → Apozol (centro) | 7.2 km | **8.2 km** (8,230 m) |
| **El Remolino → Apozol** | 12.4 km | **13.8 km** (13,792 m); desde el entronque de El Remolino con la 54: 13.6 km |

- Consulta de ruteo: `https://router.project-osrm.org/route/v1/driving/-103.1252947,21.3641631;-103.1192433,21.4115039;-103.0911900,21.4708769` (3-dic-2026). ⚠
- Según OpenStreetMap la 54 **atraviesa el pueblo de Juchipila** como calle urbana (tramos nombrados «Calle Antonio Rosales», «Calle Amado Nervo», «Avenida Guadalajara», todos con ref. MEX 54) y también entra a Apozol como «Calle Carretera Guadalajara-Saltillo». Entre Juchipila y Apozol un tramo se llama «Calle Carretera Juchipila-Tabasco». ⚠ (OSM)
- Kilometraje oficial SICT conocido: entronque a Moyahua km 106.43 → Apozol km 129.28 = **22.85 km** ✅ (Datos Viales). Juchipila y El Remolino no tienen km publicado en Datos Viales.
- ⚠ Estimación nuestra (mezcla SICT + OSM, ±1 km): Juchipila ≈ km 121 y el entronque de El Remolino ≈ km 115-116 de la 54. No usar en pantalla como dato oficial.
- Referencia vieja vista solo en buscador (⚠): una tesis UNAM ubica un punto «en el km 96 del tramo Guadalajara–Juchipila de la carretera federal libre No. 54, unos 8 km antes de Moyahua» (drones.unam.mx/file-download/download/public/167).

---

## 4. ¿Libramiento de la 54 en Juchipila o Apozol?

**No se encontró ninguno, ni existente ni proyectado.**
- Datos Viales 2026 (índice de carreteras de Zacatecas) solo trae estos libramientos: de Guadalupe–Zacatecas, de Río Grande, de Sombrerete, **de Tabasco (MEX-054)**, de Fresnillo (cuota), de Víctor Rosales (cuota) y el Noreste de Zacatecas (estatal de cuota). **Ninguno en Juchipila, Apozol, Jalpa ni Moyahua.** ✅ (es la red aforada por la SICT; un libramiento proyectado no aparecería ahí)
- Obras del gobierno de Zacatecas en este tramo (rehabilitación, sin libramiento):
  - 8-jun-2024: el gobernador David Monreal entregó el tramo rehabilitado Apozol–Jalpa–Juchipila–Moyahua, 89 km de reencarpetado; no menciona libramiento, topes ni aforos. https://pulsodelsur.com/2024/06/09/gobernador-david-monreal-entrega-tramo-rehabilitado-de-la-carretera-moyahua-jalpa/ ✅
  - 5-nov-2024 (boletín estatal, Huanusco): 44.4 km rehabilitados de la Zacatecas–Guadalajara en Jalpa, Juchipila, Tabasco, Huanusco, Apozol y Moyahua (≈ 22 millones de pesos; primera etapa 95.1 km y más de 155 millones), incluye «señalamiento y dispositivos de seguridad»; sin libramiento ni topes. https://www.zacatecas.gob.mx/avanza-rehabilitacion-de-la-carretera-zacatecas-guadalajara-gobernador-david-monreal-supervisa-44-4-km-intervenidos/ ✅
  - 7-dic-2024 (boletín estatal): carreteras de Moyahua, Juchipila, Apozol y Jalpa reconstruidas con 5-7 cm de carpeta; sin libramiento. https://www.zacatecas.gob.mx/hemos-reconstruido-carreteras-de-los-canones-de-tlaltenango-y-juchipila-para-el-bienestar-social-gobernador-david-monreal/ ✅
  - No se halló ningún proyecto SICT 2025-2026 de modernización ni libramiento en este corredor (búsquedas en SICT, gobierno de Zacatecas, Congreso de Zacatecas y prensa). ⚠ (ausencia de resultados ≠ prueba de que no exista; conviene preguntar a la SICT Centro Zacatecas o al ayuntamiento)
- Ruido a no confundir (⚠): anuncios de terrenos en Contitlán mencionan una «Libramiento Tabasco – Juchipila»; parece nombre popular de la propia carretera, no un libramiento de Juchipila (OSM llama al tramo «Calle Carretera Juchipila-Tabasco»). Visto solo en el buscador (lamudi.com.mx).

---

## 5. Noticias 2024-2026: topes, quejas, accidentes, polémica

**Sobre topes en Juchipila, Apozol o la 54 en Zacatecas: no se encontró ninguna nota publicada.** ⚠ Búsquedas hechas (3-dic-2026): «topes Juchipila carretera 54», «Juchipila topes quejas carretera Guadalajara Zacatecas», «Apozol topes carretera reductores», «carretera federal 54 Zacatecas topes 2025/2026», «Moyahua Juchipila topes SICT retiro», «Juchipila ayuntamiento topes reductores 2024», «"El Remolino" Juchipila tope/crucero», «Villanueva Tabasco topes carretera 54», «vía corta Zacatecas-Guadalajara topes». También se revisó el vigía de Noticias de Juchipila (`E:\PaginaFace\paginas\noticias_jch\vigia\vistos.json`): «topes» solo sale en notas ajenas (topes de gastos de campaña, canasta básica). Lo más probable es que el tema viva en Facebook/grupos locales, que el buscador no indexa.

Lo relacionado que sí apareció:

| Fecha | Qué | Fuente | Estado |
|---|---|---|---|
| 5-ene-2025 | «La muerte lenta de la vía corta Zacatecas-Guadalajara»: llanteros, transportistas y comerciantes de Villanueva, Tabasco, Jalpa, Apozol, Juchipila y Moyahua dicen que el aforo bajó mucho; culpan a la inseguridad (asaltos) y al deterioro del tramo Villanueva–Tabasco–Jalpa; no habla de topes ni libramientos. Cita a la SICT: más de 14 mil vehículos/día en la 45D Cuauhtémoc–Osiris. | https://pulsodelsur.com/2025/01/05/la-muerte-lenta-de-la-via-corta-zacatecas-guadalajara-inseguridad-y-abandono-la-condenan-al-olvido/ | ✅ (la cifra de la 45D es la que el artículo atribuye a la SICT; no la cotejamos ⚠) |
| 1-dic-2026 | Aseguran explosivos a lo largo de ~100 m en la 54, tramo Villanueva–Tabasco (posible emboscada a policías); no dice si cerraron la vía. **Noticia de 2 días.** | https://jlmnoticias.com/2026/12/01/aseguran-explosivos-en-zacatecas/ | ✅ |
| 27-ago-2026 | Cierre de la carretera 54 por hallazgo de explosivos en Tabasco. | https://www.adn40.mx/seguridad/2026-08-27/sigue-cerrada-la-carretera-federal-54-en-zacatecas-esto-se-sabe-tras-hallazgo-de-explosivos-en-tabasco/ | ⚠ solo buscador |
| sin fecha clara | Operativo por artefactos explosivos en Villanueva cierra la 54; afectó el tramo Moyahua–Juchipila–Jalpa–Apozol–Huanusco–Tabasco. | https://www.unotv.com/estados/zacatecas/localizan-artefactos-explosivos-y-cierran-carretera-zacatecas-jalisco/ | ⚠ solo buscador |
| 22-feb-2026 | Tras la muerte de «El Mencho», los cañones de Juchipila y Tlaltenango fueron la zona de Zacatecas más afectada por bloqueos; tres camiones de carga quemados cerca de Moyahua. | https://www.jornada.com.mx/noticia/2026/02/22/estados/jalisco-enfrentamientos-y-bloqueos-en-caminos-tras-operativo-en-tapalpa | ⚠ solo buscador (403) |
| 16-feb-2026 | Taxistas bloquean la 54 en varios puntos cerca de Tabasco por un compañero detenido. | https://lasillarota.com/estados/2026/2/16/carretera-federal-54-en-zacatecas-taxistas-realizaron-bloqueo-por-companero-detenido-497139.html | ⚠ solo buscador |
| ? | «Demandan puente nuevo habitantes de Juchipila» (El Sol de Zacatecas). | https://oem.com.mx/elsoldezacatecas/local/demandan-puente-nuevo-habitantes-de-juchipila-17121380 | ⚠ 403, fecha y contenido sin confirmar |
| — | Accidentes con nombre de Juchipila, Apozol o El Remolino 2024-2026: **ninguno encontrado** en prensa indexada. | — | ⚠ |

Caso parecido para comparar (otro estado): **Los Chorros, carretera 57, km 225 (Coahuila)**: pusieron topes en octubre de 2024, provocaron filas de tráileres de 5 a 20 km y los retiraron unos 4 días después (martes 8-oct-2024); el ex representante de la SICT en Coahuila dijo que estaban fuera de norma y del reglamento. https://vanguardia.com.mx/coahuila/saltillo/tras-criticas-y-alertas-por-riesgos-retiran-topes-en-los-chorros-HC13559196 ✅. Otra nota de Vanguardia dice que la SICT los cambió por «rayas logarítmicas realzadas» (https://vanguardia.com.mx/coahuila/cambian-topes-en-los-chorros-por-rayas-logaritmicas-realzadas-para-reducir-accidentes-EB13565203) ⚠ solo buscador.

---

## Resumen para el guion
- Tramo Juchipila → Apozol (estación SICT «Apozol», km 129.28, MEX-054): **4,251 vehículos al día en 2025**; 16.5 % camiones de carga y 2.1 % autobuses (≈ 790 pesados/día, cálculo nuestro). Máximo de la serie: 4,718 en 2023.
- Al sur (Moyahua, km 106.43): 2,190/día, 16.8 % camiones, 3.3 % autobuses. Al norte (Jalpa, km 159.39): 5,735/día.
- El Remolino (Juchipila): 761 hab., 21.3641631 / -103.1252947, al sur de la cabecera. Juchipila municipio 12,251; cabecera 5,836. Apozol municipio 6,260; cabecera 2,608.
- El Remolino → Juchipila ≈ 5.6 km; Juchipila → Apozol ≈ 8.2 km por carretera (OSM ⚠).
- Sin libramiento en Juchipila ni Apozol; el único de la 54 en Zacatecas está en Tabasco (3,751/día, 20.3 % camiones).
- Ninguna nota publicada sobre los topes: el tema es nuevo en prensa (o solo vive en Facebook).
