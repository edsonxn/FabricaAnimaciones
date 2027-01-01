# -*- coding: utf-8 -*-
"""Arma youtube.json con los capítulos reales de timeline.json. python -X utf8 _youtube.py"""
import json
from idiomas_extra import idiomas as _extra
tl = json.load(open("timeline.json", encoding="utf-8")); T = {e["id"]: e["frases"][0]["t0"] for e in tl["escenas"]}
C = [("gancho", "The door most players walk over", "La puerta que casi todos pisan"), ("ciudad", "Why the streets are made of wool", "Por qué las calles son de lana"),
     ("marco", "The frame nobody could light", "El marco que nadie pudo encender"), ("puerta", "The hidden door", "La puerta escondida"),
     ("llave", "The lock that only hears you eat", "La cerradura que solo te oye comer"), ("cuarto", "What's behind it", "Lo que hay detrás"),
     ("casas", "The names of the ruins", "Los nombres de las ruinas"), ("otros", "Somebody else was here", "Alguien más estuvo aquí"),
     ("portal", "The portal turns on", "El portal se enciende"), ("nombre", "Healthy warden", "Healthy warden"),
     ("cara", "The face in your chest", "La cara en tu cofre"), ("cierre", "Try singing", "Prueba a cantar")]
mm = lambda t: f"{int(t) // 60}:{int(t) % 60:02d}"
cap = lambda i: "\n".join(f"{'0:00' if k == 0 else mm(T[c[0]])} {c[i]}" for k, c in enumerate(C))
EN = f"""There's a hidden door in Minecraft's Ancient City, and in one of every three cities it only opens if you eat something in front of it. We took the whole city apart, block by block, and found the lock, the key, the room behind it, and a name in the files that changes what the Warden might be.

CHAPTERS
{cap(1)}

SOURCES: the game's own structure files for the Ancient City (Minecraft: Java Edition), read block by block; the official release notes for Java Edition 26.4; the official novel Minecraft: The Rift; the sound files and codename of the singer in Minecraft Dungeons II; Minecraft Wiki.

WHAT WE KNOW AND WHAT WE DON'T: the door, the furnace lock, the building names and the "healthy warden" codename are in the files. That the Warden is a sick singer is our reading of those clues. Mojang has not confirmed it.

The 3D scenes were built block by block by us, with the game's own structures, models and textures.

Not an official Minecraft product. Not approved by or associated with Mojang or Microsoft. Minecraft is a trademark of Mojang Studios. Gameplay footage from Minecraft and Minecraft Dungeons II (Mojang Studios / Microsoft).

What do you think the singers were running from? Tell us in the comments.
#Minecraft #AncientCity #Warden"""
ES = f"""Hay una puerta escondida en la Ciudad Antigua de Minecraft, y en una de cada tres ciudades solo se abre si comes algo enfrente. Desarmamos la ciudad entera, bloque por bloque, y encontramos la cerradura, la llave, el cuarto que esconde y un nombre en los archivos que cambia lo que podría ser el Warden.

CAPÍTULOS
{cap(2)}

FUENTES: los archivos de estructura de la Ciudad Antigua del propio juego (Minecraft: Java Edition), leídos bloque por bloque; las notas oficiales de la versión 26.4 de Java; la novela oficial Minecraft: The Rift; los archivos de sonido y el nombre interno del singer en Minecraft Dungeons II; Minecraft Wiki.

LO QUE SABEMOS Y LO QUE NO: la puerta, la cerradura del horno, los nombres de los edificios y el nombre interno «healthy warden» están en los archivos. Que el Warden sea un singer enfermo es nuestra lectura de esas pistas. Mojang no lo ha confirmado.

Las escenas 3D las armamos nosotros bloque por bloque, con las estructuras, modelos y texturas del juego.

No es un producto oficial de Minecraft. No está aprobado por Mojang ni Microsoft ni asociado con ellos. Minecraft es una marca de Mojang Studios. Imágenes de juego de Minecraft y Minecraft Dungeons II (Mojang Studios / Microsoft).

¿De qué crees que huían los singers? Cuéntanos en los comentarios.
#Minecraft #CiudadAntigua #Warden"""
json.dump({"titulo": "What Mojang HID Under Minecraft's Ancient City", "descripcion": EN,
           "etiquetas": ["minecraft ancient city", "ancient city secret room", "ancient city hidden door", "minecraft warden", "warden origin", "healthy warden", "the sift minecraft", "minecraft singer",
                         "reinforced deepslate portal", "minecraft secrets", "minecraft lore", "minecraft theory", "mapped in blocks"],
           "categoria": 20, "idioma": "en", "idioma_audio": "en", "miniatura": "salida/miniatura.jpg", "miniaturas_ab": ["salida/miniatura.jpg", "miniatura_ing/ab_warden.jpg", "miniatura_ing/atlas_a.jpg"],
           "subtitulos": "salida/mc_ancient_city.srt",
           "_nota": "31-dic: 5.º video. Tarjeta + pantalla final -> Herobrine 1QC6hfh2y0s.",
           "idiomas": {"es": {"titulo": "Lo que Mojang ESCONDIÓ bajo la Ciudad Antigua", "descripcion": ES, "miniatura": "salida/miniatura_es.jpg"},
                       "es-US": {"titulo": "Lo que Mojang ESCONDIÓ bajo la Ciudad Antigua", "descripcion": ES, "miniatura": "salida/miniatura_es.jpg"},
                       **_extra("salida/miniatura_sintexto.jpg")}},
          open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(cap(1))
