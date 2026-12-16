"""Busca la ALTURA de cada ancla de marcador que se ve dentro del cuadro con las cámaras de la toma (15-dic).
Uso (en turno.py): python -X utf8 videos/fo_lugares_perturbadores/atlas/_alturas.py T9 T10 ...
Por cada marcador con ancla <70 % visible prueba alturas 0..4 en el mismo u,v y dice cuál queda en cuadro todo su tramo."""
import json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "nucleo", "atlas3d"))
import render as R  # noqa: E402
import servidor as S  # noqa: E402
from playwright.sync_api import sync_playwright

HUD = json.load(open(os.path.join(AQUI, "tomas", "_hud.json"), encoding="utf-8"))
LISTA = json.load(open(os.path.join(AQUI, "tomas", "_lista.json"), encoding="utf-8"))
HS = [round(.05 * i, 2) for i in range(0, 81)]
dentro = lambda p: p and p[2] == 1 and 80 <= p[0] <= 1840 and 140 <= p[1] <= 1000
s = S.servidor(); puerto = s.server_address[1]
with sync_playwright() as p:
    for T in sys.argv[1:]:
        g0 = LISTA[T][0]
        E = json.load(open(os.path.join(AQUI, "tomas", T + ".json"), encoding="utf-8"))
        an = json.load(open(os.path.join(AQUI, "render", T + ".anclas.json")))["anclas"]
        malos = []
        for h in HUD[T]:
            if "ancla" not in h: continue
            ks = list(range(max(0, int((h["t0"] - g0) * 30)), min(len(an) - 1, int((h["t1"] - g0) * 30)) + 1))
            if ks and sum(dentro(an[k].get(h["ancla"])) for k in ks) / len(ks) < .7:
                if h["ancla"] not in E["anclas"]:
                    print(f"{T} «{h.get('titulo')}» ancla={h['ancla']} es del kit (no de la toma): se mira a mano"); continue
                malos.append((h, ks))
        if not malos: print(T, "sin marcadores fuera"); continue
        for h, ks in malos:
            u, v, y = E["anclas"][h["ancla"]]
            for hh in HS: E["anclas"][f"{h['ancla']}@{hh}"] = [u, v, hh]
        tmp = os.path.join(AQUI, "tomas", f"_tmp_{T}.json")
        json.dump(E, open(tmp, "w", encoding="utf-8"))
        b, pg = R.abrir(p, R.url_de(tmp, puerto), E.get("ancho", 1920), E.get("alto", 1080))
        cache = {}
        for h, ks in malos:
            for k in ks[::3]:
                if k not in cache: cache[k] = pg.evaluate("t => window.soloAnclas(t)", E.get("de", 0) + k / 30)
            ks3 = ks[::3]
            score = [(sum(dentro(cache[k].get(f"{h['ancla']}@{hh}")) for k in ks3) / len(ks3), hh) for hh in HS]
            best = max(score)
            ok = [hh for sc, hh in score if sc >= best[0] - 1e-9]
            mid = cache[ks3[len(ks3) // 2]].get(f"{h['ancla']}@{ok[len(ok) // 2]}")
            print(f"{T} «{h.get('titulo')}» ancla={h['ancla']} y_actual={E['anclas'][h['ancla']][2]:.3f} → mejor {best[0]:.0%} con alturas {ok[0]}..{ok[-1]} (medio {ok[len(ok)//2]}: {mid})", flush=True)
        b.close(); os.remove(tmp)
s.shutdown()
