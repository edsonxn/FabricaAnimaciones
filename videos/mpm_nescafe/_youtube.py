# -*- coding: utf-8 -*-
import json
T = "Así se FABRICA el Nescafé y el PLEITO con Chiapas"
D = """Cómo se fabrica de verdad un frasco de Nescafé, estación por estación: la cereza de robusta del Soconusco, el grano verde, el tostado en tambores que giran, la molienda, las columnas de extracción con agua caliente y presión, el evaporador, la torre de secado (o la congelación a decenas de grados bajo cero para el liofilizado) y el envasado. Y la noticia: cientos de cafeticultores de Chiapas marcharon en Tapachula contra el precio que dicen recibir por su robusta, mientras en redes circulaba un comunicado FALSO sobre un supuesto acuerdo de Nestlé con Honduras que la propia empresa desmintió.

Al final, la cuenta con el grano real: cuántos kilos de café verde lleva un kilo de soluble, cuánto vale ese grano en la bolsa de Londres y cuánto cuesta el frasco en el súper. Sin villanos ni héroes: con números.

Mira el contador de la esquina: va sumando las tazas de Nescafé que se toman en el mundo mientras ves el video (según Nestlé, más de 5,500 por segundo).

CAPÍTULOS
0:00 El comunicado falso y el pleito
0:57 La marcha en Tapachula y los 43 pesos
2:30 El comunicado de Honduras: falso
3:32 Café de sobra: así nació el Nescafé
4:30 Las 8 estaciones de la fábrica
7:07 Trivia: ¿quién produce más robusta?
7:25 Las plantas de Veracruz y Toluca
8:00 El negocio: la cuenta con el grano real
10:10 El mapa: dónde se hace el Nescafé de México
10:52 La respuesta y el contador

FUENTES
• Protesta y precios que denuncian los productores: El Sol del Soconusco, Cuarto Poder, Crónica, Milenio, Pie de Página / Carta de México, El Financiero (23-29 nov 2026)
• Desmentido sobre Honduras: Nestlé México en sus redes oficiales (29-nov-2026) · Sinaloa Hoy
• Postura de Nestlé y programa Nescafé Plan: nestle.com.mx · nescafe.com
• Planta de Santa Rita, Veracruz (2022) y planta de Toluca: Nestlé México · Expansión · El Financiero
• Proceso del café soluble y conversión verde → soluble: Organización Internacional del Café (ico.org) · Cenicafé · Universidad Veracruzana
• Precio del robusta en Londres (ICE, 27-nov-2026): Investing.com · dólar a 19.67 pesos ese día
• Precio del frasco en el súper: walmart.com.mx (30-nov-2026)
• Mapas: Natural Earth; ubicaciones: OpenStreetMap · Fotos: Wikimedia Commons (licencias en cada pegatina)

Las cifras de los productores son lo que ellos dicen recibir; Nestlé no ha dado una cifra pública por kilo. Cada clip de fábrica lleva su origen; los de otras plantas de soluble son EQUIPO DE REFERENCIA, no de la planta mexicana.

IMÁGENES DE
CNBC · Free Documentary (planta de otra marca, como referencia) · Momento Corporativo · Copal Handling Systems · RTV Noticias · NESCAFÉ · Mediaverse para Nestlé México · tvurbana · Ranchos de Hoy TV · AhoraMx · El Economista · MILENIO · La Red Cinco Radio · History Latinoamérica · Koondux Fotografía · DW Español · Hapag-Lloyd · BlackHeartData. Cada clip lleva su placa de origen.

Suscríbete a Mil por Minuto: aquí desarmamos, pieza por pieza, cómo se fabrican las marcas que compras todos los días. ¿Qué marca sigue? Déjala en los comentarios.

#nescafe #nestle #cafe"""
E = ["nescafe", "como se hace el nescafe", "como se fabrica el cafe soluble", "cafe soluble", "nestle", "nestle chiapas",
     "cafeticultores chiapas", "tapachula cafe", "cafe robusta", "nestle honduras falso", "precio del cafe", "mil por minuto"]
json.dump(dict(titulo=T, titulos_alternativos=["Nestlé y el café de Chiapas: así se FABRICA el Nescafé",
                                               "Lo que NO te dicen del Nescafé y el café de Chiapas",
                                               "Así se HACE el Nescafé y quién gana con cada frasco"],
               descripcion=D, etiquetas=E, promocion_pagada=False, categoria="27", idioma="es", idioma_audio="es",
               miniatura="salida/miniatura.jpg", subtitulos="salida/mpm_nescafe.srt"),
          open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(T), len(D))
