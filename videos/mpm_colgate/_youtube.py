# -*- coding: utf-8 -*-
"""youtube.json de mpm_colgate. Capítulos calculados de beats.json (primer beat de cada escena), así no se desfasan."""
import json
import os
import re

AQUI = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(os.path.join(AQUI, "beats.json"), encoding="utf-8"))


def _norm(s):
    return re.sub(r"[^a-záéíóúñü0-9 ]", "", re.sub(r"\[[^\]]*\]", "", s.lower())).split()


def t_de(frase):
    """Inicio del beat donde empieza la frase (sus 4 primeras palabras)."""
    clave = " ".join(_norm(frase)[:4])
    for b in B:
        if clave in " ".join(_norm(b["texto"])):
            return b["t0"]
    raise SystemExit("capítulo sin beat: " + frase)


def mmss(t):
    t = int(t)
    return f"{t // 60}:{t % 60:02d}"


CAP = [("Aprietas el tubo", "Las rayas, el tubo al revés y 9,000 millones", "Stripes, an upside-down tube and 9 billion"),
       ("Todo empieza en Nueva York", "Nueva York, 1806: de jabonera a pasta en tubo", "New York, 1806: from soap maker to the tube"),
       ("Estación uno: los ingredientes", "Estaciones 1 a 7: agua, piedra caliza y mezcla al vacío", "Stations 1-7: water, limestone and vacuum mixing"),
       ("Pregunta rápida", "Trivia: ¿cuántos tubos se venden al año?", "Trivia: how many tubes are sold each year?"),
       ("Ahora sí: las rayas", "Cómo le meten las RAYAS", "How the STRIPES get in"),
       ("Volvamos a la línea", "Estaciones 8 a 12: el cuadrito, el llenado y el sellado", "Stations 8-12: the eye mark, filling and sealing"),
       ("Ahora, la escala", "La escala: 17,000 tubos por minuto", "The scale: 17,000 tubes a minute"),
       ("Ahora, el dinero", "El negocio: márgenes, Hill's y Crest", "The business: margins, Hill's and Crest"),
       ("Porque en México", "Colgate en México: 100 años y la planta más grande", "Colgate in Mexico: 100 years and the biggest plant"),
       ("Ahora, los mitos", "Mitos: el cuadrito, el jugo de naranja y los dentistas", "Myths: the eye mark, orange juice and dentists"),
       ("Así que la próxima vez", "La respuesta y el contador", "The answer and the counter")]
cap_es = "\n".join(f"{mmss(0 if i == 0 else t_de(f))} {es}" for i, (f, es, en) in enumerate(CAP))
cap_en = "\n".join(f"{mmss(0 if i == 0 else t_de(f))} {en}" for i, (f, es, en) in enumerate(CAP))

D = {
 "titulo": "Así se FABRICA Colgate: 9,000 millones de tubos al año",
 "titulos_alternativos": [
  "Cómo le meten las RAYAS a la pasta Colgate",
  "La pasta Colgate se llena AL REVÉS: así se fabrica",
  "El cuadrito del tubo NO significa lo que te contaron",
 ],
 "descripcion": (
  "Cómo se fabrica la pasta Colgate, estación por estación: los ingredientes (el número uno es agua y el dos, piedra caliza molida), "
  "el pesado, la base que no deja que se seque, el espesante que hace grumos, el flúor y la sacarina, el abrasivo, la mezcla al VACÍO "
  "(para sacarle las burbujas), el tubo de plástico y aluminio, el cuadrito de color que lee un sensor, el llenado por la parte de abajo "
  "con los tubos de cabeza, el sellado con el código del lote y la caja. Además: cómo le meten las rayas (las patentes de 1955 y 1990 y "
  "por qué hoy no se revuelven), la escala de la marca, el negocio de Colgate-Palmolive (y su segunda división: comida para mascotas), "
  "sus 100 años en México y la planta de Guanajuato, y los mitos: el cuadrito de colores, el jugo de naranja, los dentistas y el Gardol.\n\n"
  "Mira el contador de la esquina: va sumando los tubos que fabrica la marca mientras ves el video "
  "(unos 9,000 millones al año según la empresa, entre los segundos del año: unos 285 por segundo).\n\n"
  "CAPÍTULOS\n" + cap_es + "\n\n"
  "FUENTES\n• Colgate-Palmolive: informe anual 2025 (ventas, márgenes, divisiones), historia y comunicados: colgatepalmolive.com · investor.colgatepalmolive.com\n"
  "• Colgate: «¿Cómo se hacen las rayas?», «¿Qué significa el cuadrito del tubo?», ingredientes y jugo de naranja: colgate.com\n"
  "• Patentes de las rayas: US 2,789,731 (1955-1957) y US 4,969,767 (1990) (Google Patents)\n"
  "• Planta de Morristown, Tennessee: Departamento de Desarrollo Económico de Tennessee (tn.gov)\n"
  "• Proceso: Silverson · Norden · IWK · Coesia (fabricantes de mezcladoras y llenadoras)\n"
  "• Ranking de marcas: Kantar Brand Footprint 2018 y 2025 (worldpanelbynumerator.com)\n"
  "• Colgate en México: Expansión · Mexico News Daily · Mexico Business News · COFEPRIS (alerta de agosto de 2025) · gub.uy\n"
  "• Anuncio de «8 de cada 10 dentistas»: Advertising Standards Authority (Reino Unido, 2007)\n"
  "• Tubos en la Segunda Guerra Mundial: National Park Service (nps.gov)\n\n"
  "Reconstrucciones 3D y planos de la línea: dibujos didácticos hechos con las patentes y lo publicado por la empresa; no son imágenes "
  "de una planta de Colgate. Los clips de máquinas de otras marcas llevan su placa en pantalla."
 ),
 "etiquetas": ["colgate", "como se hace la pasta de dientes", "como se fabrica la pasta colgate", "fabrica de colgate",
               "pasta de dientes", "rayas de la pasta de dientes", "cuadrito del tubo de pasta", "colgate palmolive",
               "como se hace", "mil por minuto", "fabricas", "colgate mexico", "pasta dental"],
 "promocion_pagada": False,
 "categoria": "27",
 "idioma": "es",
 "idioma_audio": "es",
 "miniatura": "salida/miniatura.jpg",
 "subtitulos": "salida/mpm_colgate.srt",
}
D["idiomas"] = {"en": {
 "titulo": "How Colgate Is MADE: 9 Billion Tubes a Year",
 "descripcion": (
  "How Colgate toothpaste is made, station by station: the ingredients (number one is water and number two is ground limestone), the "
  "weighing, the base that keeps it from drying out, the thickener that clumps, fluoride and saccharin, the abrasive, VACUUM mixing (to "
  "get rid of the bubbles), the plastic-and-aluminum tube, the colored eye mark a sensor reads, filling from the bottom with the tubes "
  "upside down, the seal with the batch code, and the box. Plus: how the stripes get in (the 1955 and 1990 patents and why they don't mix "
  "today), the brand's scale, the Colgate-Palmolive business (and its second division: pet food), its 100 years in Mexico and the "
  "Guanajuato plant, and the myths: the eye mark colors, orange juice, the dentists and Gardol.\n\n"
  "Watch the counter in the corner: it adds up the tubes the brand makes while you watch "
  "(about 9 billion a year according to the company, divided by the seconds in a year: about 285 per second).\n\n"
  "CHAPTERS\n" + cap_en + "\n\n"
  "SOURCES\n• Colgate-Palmolive: 2025 annual report (sales, margins, divisions), history and press releases: colgatepalmolive.com\n"
  "• Colgate: how the stripes are made, what the eye mark means, ingredients and orange juice: colgate.com\n"
  "• Stripe patents: US 2,789,731 (1955-1957) and US 4,969,767 (1990) (Google Patents)\n"
  "• Morristown, Tennessee plant: Tennessee Department of Economic and Community Development (tn.gov)\n"
  "• Process: Silverson · Norden · IWK · Coesia (mixer and filler makers)\n"
  "• Brand ranking: Kantar Brand Footprint 2018 and 2025\n"
  "• Colgate in Mexico: Expansión · Mexico News Daily · Mexico Business News · COFEPRIS (August 2025 alert)\n"
  "• \"8 out of 10 dentists\" ad: UK Advertising Standards Authority (2007)\n"
  "• WWII tube trade-in: National Park Service (nps.gov)\n\n"
  "3D reconstructions and line plans: teaching drawings made from the patents and what the company has published; they are not images "
  "of a Colgate plant. Clips of other brands' machines are labeled on screen."
 ),
 "miniatura": "salida/miniatura_en.jpg",
}}
json.dump(D, open(os.path.join(AQUI, "youtube.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(D["titulo"]), "caracteres de título ·", len(D["idiomas"]["en"]["titulo"]), "EN")
print(cap_es)
