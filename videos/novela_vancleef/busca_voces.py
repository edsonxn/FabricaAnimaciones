"""Busca voces públicas de ElevenLabs para el reparto (no gasta créditos)."""
import sys; sys.path.insert(0, "C:/FabricaAnimaciones/nucleo")
import tts_eleven as T, requests, json
from concurrent.futures import ThreadPoolExecutor
G = dict(h_vieja="gender=male&age=old", h_media="gender=male&age=middle_aged", h_joven="gender=male&age=young", m_joven="gender=female&age=young", m_media="gender=female&age=middle_aged", nina="gender=female&search=ni%C3%B1a", nina2="search=child", duende="search=goblin", duende2="search=duende", ogro="gender=male&search=grave%20profunda")
U = ("characters_animation", "conversational", "narrative_story")
def pide(a):
    g, q, u = a
    r = requests.get(f"{T.URL}/shared-voices?page_size=40&language=es&{q}" + (f"&use_cases={u}" if u else "") + "&sort=trending", headers={"xi-api-key": T.cuentas()[2][1]}, timeout=30)
    return g, r.status_code, r.json().get("voices", []) if r.status_code == 200 else []
P = [(g, q, u) for g, q in G.items() for u in (U if "search" not in q else (None,))]; R = {}
with ThreadPoolExecutor(8) as ex:
    for g, c, vs in ex.map(pide, P):
        if c != 200: print("fallo", g, c)
        for v in vs: R.setdefault(g, {})[v["voice_id"]] = v
json.dump({g: list(v.values()) for g, v in R.items()}, open("voces_publicas.json", "w", encoding="utf-8"), ensure_ascii=False)
for g, v in R.items():
    print("==", g, len(v))
    for a in sorted(v.values(), key=lambda a: -a.get("cloned_by_count", 0))[:16]:
        print(a["voice_id"], a["name"][:34], "|", a.get("accent"), "|", a.get("descriptive"), "|", (a.get("description") or "")[:85].replace("\n", " "))
