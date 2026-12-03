# Cuánto le cuesta al conductor pasar un tope — investigación con fuentes

Video: `jch_topes_54` (carretera federal 54, tramo El Remolino–Juchipila–Apozol, ~50 topes).
Investigado el **3-dic-2026** (todas las fechas de consulta son ese día salvo que se diga otra cosa).

**Cómo leer este archivo**
- **[VERIFICADO]** = leí la cifra en el documento original (PDF o página del autor/editor).
- **⚠** = solo la vi en un resumen, en prensa o en una cita de otro autor; no pude abrir el original.
- **[CÁLCULO PROPIO]** = cuenta nuestra hecha con cifras de las fuentes; NO es dato de ningún estudio y en el video hay que decirlo como estimación.
- Ningún estudio encontrado midió topes en **carretera a 80 km/h**: todos son calles urbanas o tramos de prueba a 30–60 km/h. Ojo al extrapolar.

---

## 1. Combustible y emisiones por tope

### 1.1 Ahn & Rakha (Virginia Tech) — EE. UU.
- **Cifras:** sobre topes ("speed humps"), aumentos de hasta **+51 % HC, +43 % CO, +110 % NOx y +52 % CO2**; el calmado de tráfico es responsable de **+53 % de consumo de combustible**. La glorieta fue la opción menos dañina frente a topes y altos.
- **Condición:** datos GPS segundo a segundo de un auto que recorre la calle (Virginia), metidos en modelos microscópicos de consumo/emisiones (VT-Micro). Es decir, perfil de manejo real + modelo, no medición en el escape.
- **Fuente:** Ahn, K. y Rakha, H. (2008), *Energy and Environmental Effects of Traffic Calming Measures*, TRB 87th Annual Meeting. Resumen leído completo en el registro de OpenAlex (espejo del resumen de TRID): https://openalex.org/W650928229 · ficha TRID: https://trid.trb.org/view.aspx?id=847820 (TRID no abrió desde aquí).
- **Estado:** [VERIFICADO] en el resumen del autor (2008). La versión de revista — Ahn & Rakha (2009), *Transportation Research Part D* 14(6):411-424, doi 10.1016/j.trd.2009.01.007 — está tras muro de pago; dos artículos la citan con **+44 % CO** (no 43 %) y el resto igual: Kiran et al. 2020 y Shwaly et al. 2024 (ver 1.4 y 1.5). ⚠ la cifra exacta de la versión 2009 no la vi.

### 1.2 TRL Report 482 (Boulter et al., 2001) — Reino Unido, estudio oficial
- **Cifras:** con calmado de tráfico (9 esquemas, incluye topes de 75 mm planos y 80 mm redondos), el CO2 por vehículo-km subió **+20 % (gasolina sin catalizador), +26 % (gasolina con catalizador), +26 % (diésel)**; CO +34 %, +59 %, +39 %; HC ~+50 % en los tres; NOx de diésel ~+30 % y partículas de diésel +30 %. 542 pruebas en dinamómetro con 15 autos.
- **Condición:** velocidad media de autos antes del calmado 38–53 km/h, reducción de 10–19 km/h; ciclos de manejo medidos con LIDAR en calles reales y reproducidos en dinamómetro.
- **Cita corta:** "mean emissions of CO per vehicle-km increased by 34%, 59%, and 39%".
- **Fuente:** https://www.trl.co.uk/uploads/trl/documents/TRL482.pdf (Resumen ejecutivo y Tabla 11, p. 30). [VERIFICADO]
- Nota: el mismo TRL dice que los aumentos grandes de otros estudios "no son típicos" para la flota británica. El CO2 es proporcional al combustible quemado, así que +20–26 % de CO2 ≈ +20–26 % de gasolina.

### 1.3 Daham et al. (Univ. de Leeds, 2005) — medición en el escape, en la calle
- **Cifras:** comparado con la misma calle manejada suave a ~50 km/h: **CO2 +90 %, CO +117 %, NOx +195 %, HC +148 %**; combustible **0.178 kg → 0.241 kg (+35 %)** por recorrido de 2.2 km con **14 reductores**; tiempo 334 s → 354 s (+6 %).
- **Condición:** un solo auto Ford Orion 1.8 L gasolina Euro 1 (1992), cargado con equipo; se frena a ~16 km/h (10 mph) en cada reductor y se reacelera a 32–48 km/h en 2.ª; reductores cada ~140 m. Los autores dicen que representa a un conductor "brusco y con prisa".
- **Fuente:** SAE 2005-01-1620, PDF del repositorio White Rose: https://eprints.whiterose.ac.uk/2050/1/2005-01-1620SOrion_peedbump.pdf (Tabla 4). [VERIFICADO]
- **[CÁLCULO PROPIO]** 0.063 kg extra ÷ 14 reductores = **4.5 g ≈ 6 mL de gasolina por reductor** (densidad 0.745 kg/L).

### 1.4 Kiran, Molugaram y Abhinay (Osmania Univ., Hyderabad, India) — 2020
- **Cifras:** auto Maruti Swift Dzire 1.2 L: **17 km/L en tramo libre → 10.1 km/L en tramo con 1.66 topes/km = +68.3 % de consumo** ("pierde ~40 km de cada 100"). Moto 150 cc: 51 → 45.15 km/L con 1.85 topes/km = **+12.96 %**. Retraso: **13.44 s por tope tipo "hump", 17.46 s tipo "bump", 31.32 s doble bump**. También citan a Ahn & Rakha 2009 (+51 % HC, 44 % CO, 110 % NOx, 52 % CO2).
- **Condición:** tramo libre a ~60 km/h; método de tanque vacío con 1–1.2 L por prueba (3 pruebas por vehículo, cifras redondas: metodología sencilla).
- **Fuente:** *Critical Analysis of Speed Hump and Speed Bump and Geometric Design of Curved Speed Hump*, Transportation Research Procedia 48 (2020) 1211-1226, doi 10.1016/j.trpro.2020.08.144. Leí el manuscrito en https://www.wctrs-society.com/wp-content/uploads/abstracts/mumbai/WCTR2019_Mumbai_440.pdf (Tablas 1-6). [VERIFICADO] (manuscrito de conferencia; la versión publicada podría variar en detalles).
- **[CÁLCULO PROPIO]** auto: 58.8 → 99.0 mL/km = +40.2 mL/km ÷ 1.66 = **≈ 24 mL por tope**; moto: **≈ 1.4 mL por tope**.

### 1.5 Shwaly, El-Ayaat y Osman (Egipto) — 2024
- **Cifras:** con 1.33 topes/km, **+37.74 % de consumo en auto** (Nissan Qashqai 2016: 12.59 → 9.14 km/L) y **+13.73 % en moto** (Yamaha R1: 48.27 → 42.44 km/L). Retraso medido con video: **9.31 s por "hump", 16.42 s por "bump" (corto y abrupto), 29.51 s por triple bump**. Además: costo de mantenimiento del pavimento **+100 % a +264 %** en secciones con topes.
- **Condición:** caminos del campus de la Univ. de Kafr El-Sheikh, tramo libre a ~50 km/h, tráfico bajo; método de tanque vacío (6 pruebas, cantidades redondas).
- **Fuente:** *Assessing Multifaceted Effects of Speed Humps and Bumps: Travel Time, Safety, and Environmental Considerations*, Civil Engineering Journal 10(7), 2024, doi 10.28991/CEJ-2024-010-07-07. PDF: https://civilejournal.org/index.php/cej/article/download/4927/pdf (Resumen, Tablas 1-3). [VERIFICADO] (revista de acceso abierto de nivel modesto; metodología simple).
- **[CÁLCULO PROPIO]** auto: +30.0 mL/km ÷ 1.33 = **≈ 22.5 mL por tope**; moto: **≈ 2.1 mL por tope**.

### 1.6 UNAM, Centro de Ciencias de la Atmósfera (Jazcilevich et al.) — Ciudad de México
- **a) Simulación 2019:** la presencia de un tope aumentó exposición y consumo de combustible **+60 % por vehículo pesado, ~44–48 % por vehículo ligero y ~54–71 % por "passenger car"**. Es **simulación por computadora** (simulador de movilidad + dinámica de fluidos), no medición.
  Fuente: Zavala-Reyes, Jeanjean, Leigh, Hernández-Paniagua, Rosas-Pérez y Jazcilevich (2019), *Science of the Total Environment* 687, doi 10.1016/j.scitotenv.2019.05.422; resumen leído en https://www.atmosfera.unam.mx/studying-human-exposure-to-vehicular-emissions-using-computational-fluid-dynamics-and-an-urban-mobility-simulator-the-effect-of-sidewalk-residence-time-vehicular-technologies-and-a-traffic-calming-d y en Semantic Scholar. [VERIFICADO] (resumen).
  ⚠ Error de prensa: El Universal (15-abr-2024) tradujo "54–71 % per passenger car" como "camiones de pasajeros"; en el original es auto. https://www.eluniversal.com.mx/nacional/topes-aumentan-60-consumo-de-combustible-unam/
- **b) Prensa 2014 sobre el estudio "Estimación de las emisiones vehiculares, gasto energético y exposición a contaminantes atmosféricos asociados a reductores de velocidad en la ciudad de México":** "por cada tope un vehículo llega a consumir **hasta 10 mililitros** de gasolina" (~10 centavos de entonces); emisiones **hasta +900 %** (autobús: "hasta nueve veces más"); hasta **400 mil dólares al año** en un eje vial; CDMX con "por lo menos **30 mil topes**".
  Fuente: El Financiero / Notimex, 8-oct-2014: https://www.elfinanciero.com.mx/sociedad/topes-generan-gastos-hasta-por-400-mil-dolares-al-ano/ ⚠ cifras de declaración a prensa, resultados preliminares; la misma nota dice también "11 mil dólares al día" en el Eje 10, que no cuadra con "400 mil al año". La Jornada (9-oct-2014) dio **2 millones de pesos al año** por un solo tope (Eje 10 y Cerro del Agua) — ⚠ no abrió (403), visto solo en resumen del buscador: https://www.jornada.com.mx/2014/10/09/capital/037n2cap
- **c) Artículo científico 2015:** Jazcilevich, Mares Vázquez, López-Ramírez y Rosas-Pérez, *Economic-environmental analysis of traffic-calming devices*, Transportation Research Part D 36, doi 10.1016/j.trd.2015.02.010 — evalúa un tope en una vía secundaria de la CDMX. ⚠ No encontré resumen ni cifras accesibles (muro de pago).
- Divulgación UNAM (13-abr-2015) sin cifras, pero con la recomendación de los autores de omitir topes donde el tránsito es numeroso: http://ciencia.unam.mx/leer/447/Topes_viales_aumentan_el_gasto_de_combustible_y_danan_salud

### 1.7 Obregón-Biosca (Univ. Autónoma de Querétaro) — México, 2020
- **Cifras:** solo de velocidad: los topes redondos bajan la velocidad máxima entre dispositivos **50–75 %**, los trapezoidales (mesetas) **10–65 %**. El resumen dice que la separación entre topes sí afecta emisiones y "consumo extra de gasolina", pero **no da el número** en el resumen.
- **Fuente:** *Speed humps and speed tables: Externalities on vehicle speed, pollutant emissions and fuel consumption*, Results in Engineering 5 (2020) 100089, doi 10.1016/j.rineng.2019.100089 (acceso abierto, pero ScienceDirect bloqueó la descarga). Resumen leído vía Semantic Scholar/OpenAlex. [VERIFICADO] (resumen). ⚠ Las cifras de combustible del texto completo no las vi. Tesis relacionada: Vásquez Sánchez (2016), UAQ: https://ri-ng.uaq.mx/handle/123456789/1258

### 1.8 Ribeiro (IST, Lisboa) — medición en el escape, diésel
- **Cifras:** en **zonas de 30 km/h**, los reductores subieron combustible y CO2 **+48 %** y NOx **+92 %** en promedio (una meseta llegó a **+107 %**). **Contraejemplo honesto:** en una avenida de 50 km/h con topes y mesetas cada ~120 m, el combustible **bajó 4 %** en promedio, aunque el **NOx subió ~304 %**.
- **Condición:** un Renault Mégane diésel Euro 4 con equipo portátil (PEMS), un conductor.
- **Fuente:** resumen extendido de tesis de maestría, Instituto Superior Técnico: https://fenix.tecnico.ulisboa.pt/downloadFile/281870113702648/Extended%20Abstract_Evaluation%20of%20the%20vehicle%20dynamics,%20energy%20and%20environmental%20impacts%20of%20traffic%20calming%20measures.pdf [VERIFICADO]

### 1.9 Otros
- Indonesia (Radjawane et al., *Engineering and Applied Science Research* 53(4), 2026): estimación con modelo, no medición; velocidad al pasar el tope ~5.5–6 km/h (reducción 81–83 %); emisiones de motos **+83.12 %** con tope. https://ph01.tci-thaijo.org/index.php/easr/article/download/266694/176324 [VERIFICADO]
- **Irán y Brasil: no se encontró** estudio con cifras de combustible por tope (Brasil: un estudio ESALQ/USP de simulación sin cifra accesible).
- **CO2 por litro (para convertir):** la EPA usa **8,887 g de CO2 por galón** de gasolina = **≈ 2.35 kg de CO2 por litro**. https://www.epa.gov/greenvehicles/greenhouse-gas-emissions-typical-passenger-vehicle (actualizada 3-jun-2026) [VERIFICADO]

---

## 2. Tiempo perdido por tope

| Fuente | Segundos por tope | Condición | Estado |
|---|---|---|---|
| Shwaly et al. 2024 (Egipto) | **9.31 s** "hump"; **16.42 s** "bump" corto; 29.51 s triple | tráfico libre en caminos de campus universitario, medido con video (≥ 50 vehículos) | [VERIFICADO] (Tabla 1) |
| Kiran et al. 2020 (India) | **13.44 s** "hump"; **17.46 s** "bump"; 31.32 s doble | placas, 3 días | [VERIFICADO] (Tabla 1) |
| Bunte 2000 (tesis Univ. de Texas) | **10 s** por tope | vehículos de emergencia | ⚠ solo citado por Kiran 2020 y Shwaly 2024 |
| Bomberos de Portland 1995 (Coleman 1997) | **1.0–9.4 s** tope redondo; 0.0–9.2 s plano | 6 tipos de camión de bomberos, 36 choferes, 40–64 km/h deseados | ⚠ citado en TRL 482, p. 36: https://www.trl.co.uk/uploads/trl/documents/TRL482.pdf |
| TRL 482 (prueba con camión de bomberos) | 0.39 s tope plano; 0.21 s cojín; ~1.25–1.40 s por dispositivo con otro método | prueba no de emergencia | [VERIFICADO] |

- Un tope mexicano típico (corto y alto) se parece más al "bump" de estos estudios (16–17 s) que al "hump" largo (9–13 s). ⚠ interpretación nuestra.
- **Camiones de carga: no se encontró** ningún estudio con segundos por tope para tractocamión o camión de carga.
- El Reglamento de Tránsito en Carreteras y Puentes de Jurisdicción Federal (art. 14) pide cruzar un tope a **máximo 5 km/h** y solo permite topes en carreteras urbanas o tramos próximos a asentamientos humanos: https://dof.gob.mx/nota_detalle_popup.php?codigo=5278684 [VERIFICADO] (el detalle legal está en `leyes.md`).

---

## 3. Desgaste: frenos, llantas, suspensión, rótulas, alineación

**Resumen honesto:** no encontré ningún estudio serio que ponga **pesos o dólares de desgaste por cada tope**. Lo más serio que hay **contradice parcialmente** la idea de "cada tope te rompe el carro" cuando el tope está bien hecho y se pasa despacio; el daño real aparece con topes fuera de norma o pasados rápido.

### 3.1 TRL Report 614 (Kennedy et al., 2004) — Reino Unido, prueba física
- 5 vehículos (sedán, taxi de Londres, ambulancia, autobús, minibús) pasados **cientos de veces** (p. ej. 600 pasadas el taxi, 981 la ambulancia) por topes de 75 mm a 16–64 km/h.
- **Resultados:** inspección visual **sin daño** en ningún vehículo; la **convergencia (toe) de las llantas cambió** y quedó **fuera de tolerancia del fabricante** en taxi, ambulancia y minibús a velocidades altas (dentro de tolerancia si no pasaban de 40 km/h minibús/ambulancia y 24 km/h el taxi); 4 de 5 sin cambio en amortiguación; las fuerzas fueron comparables a pasar un bache o subir una banqueta. Desgaste de llanta acelerado es "posible" si la convergencia sale de tolerancia.
- **Recomendación del propio TRL:** los topes deben construirse "estrictamente a especificación" porque pequeñas desviaciones empeoran el efecto.
- Fuente: https://trl.co.uk/uploads/trl/documents/TRL614(1).pdf (Resumen ejecutivo, pp. 1-3) [VERIFICADO] (el certificado del sitio está vencido; se descargó igual).

### 3.2 Encuesta comercial (no estudio)
- Confused.com, 2,000 personas, Reino Unido: **22 %** dijo que un tope le dañó el auto; reparación promedio **£141**; 48 % llantas, 33 % suspensión. Autoexpress, 20-sep-2018: https://www.autoexpress.co.uk/car-news/104709/a-fifth-of-drivers-say-speed-bumps-have-damaged-their-cars ⚠ autodeclarado, no medido.

### 3.3 Pavimento
- Shwaly et al. 2024: costo de mantenimiento del pavimento **+100 % a +264 %** en secciones con topes (por el deterioro del índice PCI). Es costo de la carretera, no del conductor. [VERIFICADO] (ver 1.5)

### 3.4 México
- **Profeco, IMT, IMCO, CONDUSEF, AMIS: no se encontró** cifra de desgaste por topes ni costo anual de los topes por conductor o nacional. Profeco solo tiene notas generales de llantas/amortiguadores sin cifras ligadas a topes. El IMCO 2026 calcula el costo de la congestión (203,300 millones de pesos/año en 44 ciudades), que **no** es de topes: https://imco.org.mx/costo-del-trafico-2026/ ⚠ (visto en resumen).
- Lo único mexicano con dinero es lo de UNAM 2014 (sección 1.6 b), de prensa y preliminar.
- "30 mil topes en México, 2,316 fuera de norma" (ADN40, 15-mar-2023) ⚠ **sin fuente identificada**; no usar. https://www.adn40.mx/ciudad/topes-cdmx-esta-es-la-multa-poner-uno-calles-la-capital

---

## 4. Daños y accidentes por topes mal hechos o sin pintar (México)

- **Cifras nacionales: no se encontraron.** INEGI e IMT no clasifican los choques por "tope" en lo publicado que encontré. Contexto: INEGI contó **95,937 accidentes de motocicleta en zonas urbanas en 2025 (+11.4 %)**, sin desglose por topes (Forbes México): https://forbes.com.mx/accidentes-de-motocicleta-en-mexico-aumentan-11-4-y-superan-los-95-mil-casos-en-2025/ ⚠ (resumen del buscador).
- **Casos documentados en prensa:**
  1. **San Juan de Aragón, Gustavo A. Madero (CDMX):** motociclista de ~20 años murió hacia la medianoche en Av. 510; según el reporte preliminar pasó "un tope que no tenía pintura ni señalamientos", salió proyectado y chocó con un vehículo. Telediario, **7-may-2026**: https://www.telediario.mx/comunidad/san-juan-de-aragon-gam-motociclista-muere-tras-pasar-tope-sin-pintar [VERIFICADO en la nota]
  2. **Av. Bonampak, Cancún:** tope (paso peatonal elevado) instalado en junio sin señalización visible; un motociclista murió el **29-jun-2025** al derrapar por no verlo; luego decenas de autos rebotaron; el municipio puso señales, vibradores y "fantasmas" después. Ruptura360, 26-jul-2025: https://ruptura360.mx/el-estado/tope-de-la-av-bonampak-accidente-vial/ [VERIFICADO en la nota]
  3. **San Juan de Ocotán, Zapopan (Jalisco):** motociclista de 55–60 años perdió el control tras "brincar un tope" en Av. Ramón Corona. Milenio, 15-abr-2024: https://amp.milenio.com/policia/zapopan-motociclista-muere-accidente-san-juan-ocotan [VERIFICADO en la nota]
- **Zacatecas / carretera 54:** no se encontró ningún caso de accidente por tope en Juchipila, Apozol, Jalpa ni el tramo.

---

## 5. Precio de la gasolina Magna (regular)

- **Promedio nacional: 23.69 pesos por litro al 27-nov-2026** (diésel 26.97), informado por el titular de Profeco, Iván Escalante Ruiz, en la mañanera; nota de Crónica del 30-nov-2026: https://www.cronica.com.mx/nacional/2026/11/30/canasta-basica-registra-reduccion-de-61-en-dos-anos-profeco/ — mismo valor al 13-nov-2026: https://www.cronica.com.mx/nacional/2026/11/16/gasolina-regular-se-vende-en-2369-pesos-por-litro-diesel-alcanza-los-2697-pesos-profeco/ ⚠ (prensa citando a Profeco; no encontré el comunicado en gob.mx).
- **Comprobación con datos oficiales de estaciones** (publicación abierta de precios de la CRE/CNE, descargada el **3-dic-2026 ~08:25**): promedio simple de **12,769 estaciones = 23.69 $/L** (mediana 23.99), igual que el dato de Profeco. Archivos: https://publicacionexterna.azurewebsites.net/publicaciones/prices y …/places [VERIFICADO; el promedio es cálculo propio con los datos oficiales]
- **Estaciones del tramo (mismo archivo, 3-dic-2026), Magna:**
  - Juchipila (2 estaciones): **23.96** y **24.00**; al sur de Juchipila, hacia El Remolino: **24.00**
  - Apozol: **24.00**
  - Moyahua: 24.00 · Jalpa (4): 23.50, 23.96, 23.99, 23.99
  - (Ubicación por coordenadas comparadas con OpenStreetMap; ⚠ el municipio exacto de cada estación es aproximado.)
- **Promedio estatal de Zacatecas a fines de noviembre de 2026: no se encontró.** Lo último publicado que vi es de julio de 2026 (~23.9 $/L, TV Azteca) ⚠.
- Contexto: sigue vigente la estrategia voluntaria para mantener la regular por debajo de 24 $/L (renovada por seis meses en agosto de 2026, según IDC Online: https://idconline.mx/finanzas/2026/08/24/gobierno-y-gasolineros-acuerdan-mantener-precios-de-combustibles-por-seis-meses ⚠).

---

## 6. Cuentas para el tramo — [CÁLCULO PROPIO], decirlo como estimación

Supuestos: ~50 topes (conteo del proyecto, no verificado aquí); Magna 24.00 $/L (precio en Juchipila/Apozol el 3-dic-2026).

- **Longitud:** El Remolino → Juchipila → Apozol ≈ **13.3 km por carretera** (ruta OSRM sobre OpenStreetMap entre los centros de los poblados) ⇒ **≈ 3.8 topes por km**, más del doble que los tramos estudiados (1.33–1.85/km). ⚠ distancia aproximada.
- **Gasolina por viaje (solo ida, auto):**
  - con 6 mL/tope (Daham, medido en el escape): 0.30 L ≈ **7 pesos**
  - con 10 mL/tope ("hasta 10 mL", UNAM 2014): 0.50 L ≈ **12 pesos**
  - con 22.5–24 mL/tope (Egipto/India, tanque vacío): 1.1–1.2 L ≈ **27–29 pesos**
  - Rango defendible: **0.3 a 1.2 litros = 7 a 29 pesos por pasada** de los 50 topes. Ida y vuelta, el doble.
  - CO2 de esa gasolina extra: 0.3–1.2 L × 2.35 kg/L ≈ **0.7 a 2.8 kg de CO2 por pasada**.
- **Comprobación física (orden de magnitud):** frenar de 60–80 km/h a 10 km/h y volver a acelerar un auto de ~1,350 kg exige 0.18–0.33 MJ de energía cinética; con ~25 % de eficiencia del motor y 32 MJ/L de gasolina, y descontando lo que se gastaría yendo parejo, salen **≈ 15–30 mL extra por tope**. Coincide con el rango de los estudios. Para un camión cargado de 15 t sería del orden de **0.1 L de diésel por tope** (muy incierto; no hay estudio).
- **Tiempo por viaje (auto):** 50 × 9.31–17.46 s = **7.8 a 14.6 minutos** perdidos solo en topes. Con física sencilla (frenado 2 m/s², aceleración 1.5 m/s², cruce a 10 km/h) sale **≈ 10–13 s por tope** para un auto a 60–80 km/h y **≈ 20–25 s** para un camión pesado (aceleración ~0.4 m/s²). El camión: **no hay estudio**, es solo nuestra física.

---

## 7. Advertencias para el guion

1. **No decir "900 % más contaminación"** como dato firme: es una declaración de 2014 a prensa, sin método publicado accesible.
2. **El combustible no siempre sube:** en Lisboa, en una avenida de 50 km/h, bajó 4 % (sí se disparó el NOx). El argumento fuerte es **topes muy seguidos con frenón y arrancón**, que es justo el caso del tramo (~3.8/km).
3. **El desgaste mecánico no está cuantificado** por ninguna fuente seria; el TRL encontró que un tope **bien hecho** y pasado despacio casi no daña. Lo honesto es "topes fuera de norma y sin pintar = riesgo de daño y de accidente" (casos de la sección 4) y "la alineación/convergencia se mueve" (TRL 614).
4. Las cifras de India y Egipto vienen de pruebas de tanque vacío sencillas; las de TRL y Daham son las más rigurosas. Si solo cabe un número: **"cada tope ≈ 6 a 24 mL de gasolina"** y **"≈ 9 a 17 segundos"**.
