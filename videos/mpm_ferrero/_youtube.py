import json
D = {
 "titulo": "Así se FABRICA el Ferrero Rocher que regalas en NAVIDAD",
 "titulos_alternativos": [
  "Así se HACE un Ferrero Rocher, capa por capa",
  "Ferrero Rocher: la FÁBRICA que no deja entrar cámaras",
  "Por qué el Ferrero Rocher DESAPARECE en verano"
 ],
 "descripcion": (
  "Cómo se fabrica un Ferrero Rocher, estación por estación, en una planta que no deja entrar cámaras: la avellana separada por tamaño, "
  "el horno de 35 metros, la hoja de barquillo con medias esferas (está en una patente de la empresa), la crema casi sin agua, el corazón "
  "de avellana, el cierre de las dos mitades, los dos baños de chocolate, el frío, la revisión, el papel dorado y la caja. Además: por qué "
  "6 de cada 10 se venden en los últimos tres meses del año, por qué en algunos países desaparece en verano, la avellana de Turquía y la "
  "investigación del gobierno turco, el negocio de la familia Ferrero, cuánto cuesta en México y los mitos de las «7 capas» y el aceite de palma.\n\n"
  "Mira el contador de la esquina: va sumando los Rocher que puede sacar una sola planta en plena temporada mientras ves el video "
  "(24 millones al día en Alba, según The Guardian en 2015, entre los segundos del día: unos 278 por segundo).\n\n"
  "CAPÍTULOS\n0:00 Una esfera dorada y 278 por segundo\n1:07 Alba, 1946: de la pasta de avellana al Rocher\n3:02 Estaciones 1 a 6: avellana, horno, barquillo y cierre\n"
  "5:00 Trivia: ¿cuántas personas hay en la línea?\n5:20 Estaciones 7 a 12: chocolate, papel dorado y caja\n7:32 Navidad y la pausa de verano\n"
  "8:52 La avellana: Turquía y su gobierno\n10:47 El negocio de la familia Ferrero y México\n12:37 Mitos: 7 capas, palma y falsificaciones\n"
  "14:00 El mapa: dónde se hace un Rocher\n14:40 La respuesta y el contador\n\n"
  "FUENTES\n• Grupo Ferrero: informe anual y comunicados (facturación, empleados, plantas, compras en EE.UU., avellana y palma): ferrero.com\n"
  "• Patentes de la empresa: EP 1433384 y otras (Google Patents)\n• Planta de Alba: The Guardian (2015) · ZDF · Sky TG24\n"
  "• Autoridad de competencia de Turquía (Rekabet Kurumu), caso 2022-2024: rekabet.gov.tr\n• Trabajo en los huertos de avellana: OIT (ilo.org) · Business & Human Rights\n"
  "• Fortuna de Giovanni Ferrero: Fortune · Forbes\n• Ferrero en México: Expansión · La Razón · Ferrero México\n• Ingredientes: etiqueta del producto · Open Food Facts\n\n"
  "Reconstrucciones 3D y planos de la línea: dibujos didácticos hechos con las patentes y lo publicado por la empresa; no son imágenes de la planta."
 ),
 "etiquetas": ["ferrero rocher", "como se hace el ferrero rocher", "como se fabrica ferrero rocher", "fabrica de ferrero", "ferrero",
               "chocolate", "avellanas", "nutella", "navidad", "como se hacen los chocolates", "mil por minuto", "fabricas", "como se hace"],
 "promocion_pagada": False,
 "categoria": "27",
 "idioma": "es",
 "idioma_audio": "es",
 "miniatura": "salida/miniatura.jpg",
 "subtitulos": "salida/mpm_ferrero.srt",
}
D["idiomas"] = {"en": {
 "titulo": "How the Ferrero Rocher You GIFT at Christmas Is MADE",
 "descripcion": (
  "How a Ferrero Rocher is made, station by station, in a plant that doesn't let cameras in: hazelnuts sorted by size, the 35-meter "
  "oven, the wafer sheet with half-spheres (it's in one of the company's patents), the almost water-free cream, the hazelnut heart, "
  "the two halves closing, the two chocolate coatings, the cooling, the inspection, the gold foil and the box. Plus: why 6 out of 10 "
  "are sold in the last three months of the year, why in some countries it disappears in summer, Turkish hazelnuts and the Turkish "
  "government's investigation, the Ferrero family business, what it costs in Mexico, and the myths of the \"7 layers\" and palm oil.\n\n"
  "Watch the counter in the corner: it adds up the Rocher a single plant can make at peak season while you watch "
  "(24 million a day in Alba, according to The Guardian in 2015, divided by the seconds in a day: about 278 per second).\n\n"
  "CHAPTERS\n0:00 A golden sphere and 278 per second\n1:07 Alba, 1946: from hazelnut paste to Rocher\n3:02 Stations 1-6: hazelnut, oven, wafer and closing\n"
  "5:00 Trivia: how many people work on the line?\n5:20 Stations 7-12: chocolate, gold foil and box\n7:32 Christmas and the summer pause\n"
  "8:52 The hazelnut: Turkey and its government\n10:47 The Ferrero family business and Mexico\n12:37 Myths: 7 layers, palm oil and fakes\n"
  "14:00 The map: where a Rocher is made\n14:40 The answer and the counter\n\n"
  "SOURCES\n• Ferrero Group: annual report and press releases (revenue, employees, plants, US acquisitions, hazelnut and palm oil): ferrero.com\n"
  "• Company patents: EP 1433384 and others (Google Patents)\n• Alba plant: The Guardian (2015) · ZDF · Sky TG24\n"
  "• Turkish Competition Authority (Rekabet Kurumu), 2022-2024 case: rekabet.gov.tr\n• Labor in hazelnut orchards: ILO (ilo.org) · Business & Human Rights\n"
  "• Giovanni Ferrero's fortune: Fortune · Forbes\n• Ferrero in Mexico: Expansión · La Razón · Ferrero México\n• Ingredients: product label · Open Food Facts\n\n"
  "3D reconstructions and line plans: teaching drawings made from the patents and what the company has published; they are not images of the plant."
 ),
 "miniatura": "salida/miniatura_en.jpg",
}}
json.dump(D, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(D["titulo"]), "caracteres de título ·", len(D["idiomas"]["en"]["titulo"]), "EN")
