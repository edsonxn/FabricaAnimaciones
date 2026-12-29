# -*- coding: utf-8 -*-
"""Baja de Fandom (API) lo crudo para láminas (fotos/_crudo) y referencias de escenario (_ref). Fuentes en _ref/_fuentes.txt. Nada de «ERN …» (Nightreign es otro juego)."""
import io, json, os, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(A, "fotos", "_crudo"); F = os.path.join(A, "_ref"); os.makedirs(C, exist_ok=True); os.makedirs(F, exist_ok=True)
S = {"fia_pagina": "Fia.png", "fia_busto": "ER NPC Closeup Fia.png", "fia_mesa": "ER NPC Fia (Roundtable Hold) (1.1).png", "fia_cara": "ER Character Face Fia, Deathbed Companion.png", "fia_re": "ER RE Fia.png",
     "d_cara": "ER Character Face D, Hunter of the Dead.png", "d2_cara": "ER Character Face D, Beholder of Death.png", "twinned": "Twinned.png", "armadura_d": "ER Icon Armor Twinned Armor.png", "casco_d": "ER Icon Armor Twinned Helm.png",
     "rogier_pagina": "Rogier.png", "rogier_coop": "ER Co-operator Sorcerer Rogier.png", "rogier_velo": "ER NPC Rogier (Stormveil) (9.16).png", "rogier_cara": "ER Character Face Sorcerer Rogier.png", "rogier_busto": "ER NPC Closeup Rogier.png",
     "rogier_plaga": "Death blight Rogier.png", "campeon1": "ER Fias Champ 1.png", "campeon2": "ER Fias Champ 2.png", "campeon3": "ER Fias Champ 3.png", "campeones": "ER Fias Champs cropped.png", "campeon_rogier": "ER Fias Rogier.png", "campeon_lionel": "ER Fias Lionel.png",
     "godwyn_cuerpo": "Elden ring godwyn.png", "godwyn_asesinato": "Godwyn's assassination.jpg", "godwyn_ojo": "GodwynEye.jpg",
     "fortissax": "ER Lichdragon Fortissax.png", "fortissax2": "ER Lichdragon Fortissax 2.png", "fort_r0": "ER Render Lichdragon Fortissax.png", "fort_r1": "ER Render Lichdragon Fortissax01.png", "fort_r3": "ER Render Lichdragon Fortissax03.png", "fort_r4": "ER Render Lichdragon Fortissax04.png",
     "daga": "ER Icon Key Item Weathered Dagger.png", "marca": "ER Icon Key Item Cursemark of Death.png", "runa_reparadora": "ER Icon Key Item Mending Rune of the Death-Prince.png", "bendicion_i": "ER Custom Icon Baldachin's Blessing.png",
     "mesa_render": "ER Render Table of Lost Grace.png", "mesa_render1": "ER Render Table of Lost Grace01.png", "estatua_doncella": "ER Statue Burned Maiden Roundtable Hold (1.1).png", "devin": "ER NPC Devin (Siofra Aqueduct) (1.1).png",
     "d_pie": "ER NPC Darian (9.16).png", "d_busto": "ER NPC Closeup Darian.png", "d_juego": "Eldenringdariannpc.jpg", "d_muerte": "Eldenringddeath.jpg", "devin_juego": "Eldenringdevinnpc.jpg", "d_arte": "ER Concept Art D.jpg",
     "fia_arte": "ER Concept Art Fia.jpg", "fia_arte1": "ER Concept Art Fia1.jpg", "fia_muerte": "Eldenringfiadeath.jpg", "fia_juego": "Eldenringfianpc.jpg", "fia_juego2": "Eldenringfianpc2.jpg",
     "godwyn_principe": "Eldenringgodywynprince.jpg", "godwyn_arte": "ER Concept Art Godwyn.jpg", "ranni_torre": "Eldenringrannibodytower.jpg", "ranni_npc": "ER NPC Ranni (1.1).png", "ranni_arte2": "ER Concept Art Ranni2.jpg"}
G = {"mr_salon": "ER Roundtable Hold Hall.png", "mr_mesa": "Roundtable Hold Table of Lost Grace - MENU Load 00009.png", "mr_carga": "ER loading screen roundtable hold.png", "mr_cuartos": "ER Roundtable Hold Living Quarters.png", "mr_balcon": "ER Roundtable Hold Balcony.png",
     "mr_norte": "ER Roundtable Hold Northern Wing.png", "mr_este": "ER Roundtable Hold Eastern Wing.png", "mr_comedor": "ER Roundtable Hold Dining Room.png", "mr_dedos": "ER Roundtable Hold Two Fingers.png", "mr_estudio": "ER Roundtable Hold Gideon's Study.png",
     "ra_lugar": "ER Deeproot Depths.png", "ra_gracia": "ER Site of Grace Deeproot Depths.png", "ra_trono": "ER Site of Grace Prince of Death's Throne.png", "ra_trono_arte": "ER Concept Art Prince of Death's Throne.png", "ra_mausoleo": "ER Wandering Mausoleum Deeproot Depths.jpeg",
     "ra_mapa": "Map Deeproot Depths - MENU Knowledge 00278.png", "ra_region": "ER Region Map Deeproot Depths.png", "rios_mapa": "ER Great Underground Rivers Map w Lands Between.jpg", "siofra_acueducto": "ER Siofra Aqueduct.png",
     "torre_grande": "Divine Tower of Liurnia.png", "torre_pan": "ER Panorama Divine Tower of Liurnia.png", "torre_gracia": "ER Site of Grace Divine Tower of Liurnia.png", "torre_puente": "Liurnia Tower Bridge.png", "torre_arte7": "ER Concept Art Divine Tower07.png"}
op = urllib.request.build_opener(); op.addheaders = [("User-Agent", "Mozilla/5.0")]
T = list(S.values()) + list(G.values()); U = {}
for i in range(0, len(T), 40):
    d = json.load(op.open("https://eldenring.fandom.com/api.php?" + urllib.parse.urlencode(dict(action="query", titles="|".join("File:" + x for x in T[i:i + 40]), prop="imageinfo", iiprop="url|size", format="json")), timeout=40))
    U.update({p["title"][5:]: p["imageinfo"][0] for p in d["query"]["pages"].values() if "imageinfo" in p})
def baja(x):
    k, n, d = x; r = os.path.join(d, k + ".png")
    if n not in U: return k + " FALTA"
    if not os.path.exists(r): Image.open(io.BytesIO(op.open(U[n]["url"], timeout=90).read())).save(r)
    return f"{k}\t{U[n]['width']}x{U[n]['height']}\tFandom File:{n}"
with ThreadPoolExecutor(6) as ex: R = list(ex.map(baja, [(k, n, C) for k, n in S.items()] + [(k, n, F) for k, n in G.items()]))
open(os.path.join(F, "_fuentes.txt"), "w", encoding="utf-8").write("\n".join(R)); print("\n".join(R))
