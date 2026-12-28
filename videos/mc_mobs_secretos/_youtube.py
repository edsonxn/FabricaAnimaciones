# -*- coding: utf-8 -*-
"""Arma youtube.json con los capítulos reales de timeline.json. python -X utf8 _youtube.py"""
import json
tl = json.load(open("timeline.json", encoding="utf-8")); T = {e["id"]: e["frases"][0]["t0"] for e in tl["escenas"]}
C = [("p13", "Phantom", "Phantom"), ("p12", "Creeper", "Creeper"), ("p11", "Strider", "Strider"), ("p10", "Zombie", "Zombi"), ("p9", "Parrot", "Loro"), ("p8", "Iron Golem", "Gólem de hierro"),
     ("p7", "Ghast", "Ghast"), ("p6", "Creaking", "Creaking"), ("p5", "Toast the rabbit", "Toast, el conejo"), ("p4", "Warden", "Warden"), ("p3", "Ravager", "Devastador"),
     ("p2", "Axolotl", "Ajolote"), ("p1", "Enderman", "Enderman")]
mm = lambda t: f"{int(t) // 60}:{int(t) % 60:02d}"
cap = lambda i: "\n".join(f"{'0:00' if k == 0 else mm(T[c[0]])} {13 - k}. {c[i]}" for k, c in enumerate(C))
EN = f"""The phantom's scream is a real baby. The creeper's explosion is made of gunshots. The zombie and the villager are the same man. These are 13 Minecraft mobs you've met a hundred times, and the disturbing secrets hiding behind them, with the original game files played side by side. And number one, the Enderman, has been doing something to your world this whole time.

CHAPTERS
{cap(1)}

SOURCES: Samuel Åberg's interview with A Sound Effect and Mojang's official video on Minecraft's sounds; Daniel Rosenfeld on the Twenty Thousand Hertz podcast and his Reddit AMA; Minecraft.net (Meet the Strider); Minecraft Live 2024 (the Creaking); Mojang's official videos on the Warden and the Caves & Cliffs mobs; the official book Minecraft Game Design (Mojang, 2019); Ryan Holtz and the original 2014 Reddit thread about Toast; Minecraft bug tracker MC-249500; Minecraft Wiki.

The ravager comparison is our own: we slowed down the original files from the game (pillager death at 70%, villager "no" at 65%) and compared them with the ravager's.

The 3D scenes were built block by block by us with the game's own models and textures. The floating city and the scenes with real people are illustrations.

Not an official Minecraft product. Not approved by or associated with Mojang or Microsoft. Minecraft is a trademark of Mojang Studios. Gameplay footage from Minecraft (Mojang Studios / Microsoft).

Which one got you? If you know a darker one, leave it in the comments.
#Minecraft #MinecraftSecrets #MinecraftMobs"""
ES = f"""El grito del phantom es un bebé de verdad. La explosión del creeper está hecha con disparos. El zombi y el aldeano son el mismo hombre. Estos son 13 mobs de Minecraft que has visto cien veces, y los secretos perturbadores que esconden, con los archivos originales del juego lado a lado. Y el número uno, el Enderman, lleva todo este tiempo haciéndole algo a tu mundo.

CAPÍTULOS
{cap(2)}

FUENTES: entrevista de Samuel Åberg en A Sound Effect y el video oficial de Mojang sobre los sonidos de Minecraft; Daniel Rosenfeld en el pódcast Twenty Thousand Hertz y en su AMA de Reddit; Minecraft.net (Meet the Strider); Minecraft Live 2024 (el Creaking); videos oficiales de Mojang sobre el Warden y los mobs de Caves & Cliffs; el libro oficial Minecraft Game Design (Mojang, 2019); Ryan Holtz y el hilo original de Reddit de 2014 sobre Toast; registro de errores de Minecraft MC-249500; Minecraft Wiki.

La comparación del devastador es nuestra: hicimos más lentos los archivos originales del juego (la muerte del saqueador al 70 %, el «no» del aldeano al 65 %) y los comparamos con los del devastador.

Las escenas 3D las armamos nosotros bloque por bloque con los modelos y texturas del juego. La ciudad flotante y las escenas con personas reales son ilustraciones.

No es un producto oficial de Minecraft. No está aprobado por Mojang ni Microsoft ni asociado con ellos. Minecraft es una marca de Mojang Studios. Imágenes de juego de Minecraft (Mojang Studios / Microsoft).

¿Cuál te pegó más? Si conoces uno más oscuro, déjalo en los comentarios.
#Minecraft #SecretosDeMinecraft #Mobs"""
json.dump({"titulo": "13 Minecraft Mobs Hiding DISTURBING Secrets", "descripcion": EN,
           "etiquetas": ["minecraft mobs", "minecraft secrets", "minecraft facts", "minecraft mob secrets", "phantom baby scream", "minecraft enderman lore", "ravager villager theory",
                         "minecraft sounds origin", "ghast cat", "toast rabbit minecraft", "minecraft warden souls", "minecraft history", "mapped in blocks"],
           "categoria": 20, "idioma": "en", "idioma_audio": "en", "miniatura": "salida/miniatura.jpg", "subtitulos": "salida/mc_mobs_secretos.srt",
           "_nota": "27-dic: 4.º video y 1.ª lista. Tarjeta + pantalla final -> Herobrine 1QC6hfh2y0s.",
           "idiomas": {"es": {"titulo": "13 MOBS de Minecraft con secretos PERTURBADORES", "descripcion": ES, "miniatura": "salida/miniatura_es.jpg"}}},
          open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(cap(1))
