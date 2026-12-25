# -*- coding: utf-8 -*-
"""Pies y manos del Ajolote (25-dic) sobre las tomas del ermitaño, sin tocar sus archivos.
python cuerpo_aj.py modulos            hace capas_*_cu.js: copia de cada capas_*.js vigente con los enganches a nucleo/atlas3d/cuerpo.js
python cuerpo_aj.py toma <escena>…     toma_aj/m_<escena>.json = toma3/ con aplica(); con --antes, toma_aj/n_<escena>.json = toma3/ tal cual
aplica(d, n) → lo que llama el ermitaño después de armar la toma (una sola vez)."""
import json, os, re, sys
V = os.path.dirname(os.path.abspath(__file__)); URL = "/videos/novela_ermitano/"
VIGENTES = "ermitano ermitano_b asienta_a asienta_b asienta_c asienta_d".split()
def cambia(s, viejo, nuevo):
    assert s.count(viejo) == 1, (s.count(viejo), viejo[:90]); return s.replace(viejo, nuevo)
def engancha(s):
    s = cambia(s, "export function registrar(api) {", "import { creaCuerpo } from '/nucleo/atlas3d/cuerpo.js';\nexport function registrar(api) {\n  const CU = creaCuerpo(api);")
    s = cambia(s, "const mixer = new THREE.AnimationMixer(obj), accion =", "const mixer = new THREE.AnimationMixer(obj), parte = api.E.piernas ? CU.parteCuerpo(obj, mixer) : null, accion =")
    s = cambia(s, "const a = mixer.clipAction(cl.clone()); a.play();", "const a = parte ? parte(cl) : mixer.clipAction(cl.clone()); a.play?.();")
    s = cambia(s, "      for (const [q, k] of ps.ant ?", "      const PT = []; for (const [q, k] of ps.ant ?")
    s = cambia(s, "    actualizables.push(yo.posa = t => {", "    let medido = !api.E.midePies; let nat = !parte; actualizables.push(yo.posa = t => { if (!nat) { nat = true; CU.naturales({ T, accs, mixer, raiz, hueso, Y, id: c.id }); } if (!medido) { medido = true; CU.patina({ posa: yo.posa, pies: [hueso.FootL, hueso.FootR], raiz, Y, tramos: T.map(x => x.s), id: c.id }); }")
    # manos: el objeto con `agarra` vive suelto en la escena y lo lleva el puño
    s = cambia(s, "    const cosas = [], entre = [], cosasLuz = [];", "    const raiz = new THREE.Group(); const MN = (c.lleva || []).some(q => q.agarra || (api.E.manos && q.entre)) ? CU.creaManos({ hueso, clip: anim(c.punos ? await carga(c.punos) : g, 'HandsClosed'), raiz, Y, scene }) : null; const cosas = [], entre = [], cosasLuz = [];")
    s = cambia(s, "    const raiz = new THREE.Group(); raiz.add(obj);", "    raiz.add(obj);")
    s = cambia(s, "cosas.push({ g: g2, h, plomo", "if (q.agarra) { MN.toma(g2, q); continue; } cosas.push({ g: g2, h, plomo")
    s = cambia(s, "const limpios = [...new Set([cab,", "const limpios = [...new Set([...(MN?.huesos || []), cab,")
    s = cambia(s, "raiz.visible = vis;", "raiz.visible = vis; MN?.vis(vis, t);")
    s = cambia(s, "      for (const q of cosasLuz) { const k =", "      MN?.aplica(t, alcanza);\n      for (const q of cosasLuz) { const k =")
    s = cambia(s, "(q.ancho + .07) * Y, k); e.normalize();", "MN && api.E.manos ? (() => { const s = [MN.lado.L, MN.lado.R]; for (const z of s) MN.cierraMano(z, .62 * k, .8 * k); return e.length() + (q.ancho - .05) * Y - MN.pinza(s[0]).distanceTo(MN.pinza(s[1])); })() : (q.ancho + .07) * Y, k); e.normalize();")
    s = cambia(s, "for (const q of entre) if (q.m.visible) { const l = q.i.getWorldPosition(V3()), r = q.d.getWorldPosition(V3()),", "for (const q of entre) if (q.m.visible) { const pz = MN && api.E.manos, l = pz ? MN.pinza(MN.lado.L) : q.i.getWorldPosition(V3()), r = pz ? MN.pinza(MN.lado.R) : q.d.getWorldPosition(V3()),")
    s = cambia(s, "z1.addScaledVector(x1, -z1.dot(x1)).normalize(); const y1 =", "z1.addScaledVector(x1, -z1.dot(x1)).normalize(); if (pz) { o.add(MN.recuesta(MN.lado.L, l0, z1, w * .05).sub(l0)); MN.recuesta(MN.lado.R, r, z1, w * .05); } const y1 =")
    s = cambia(s, "x1 = r.clone().sub(l), w = q.ancho ?", "l0 = l.clone(), x1 = r.clone().sub(l), w = q.ancho ?")
    s = cambia(s, "contra = foco(), avisado = new Set();", "contra = foco(), avisado = new Set(); if (api.E.mate) contra.decay = 1e-4;")
    s = cambia(s, "q.g.getWorldPosition(q.s.position); q.s.position.y -= .27 * Y;", "if (q.q.agarra) q.lz.getWorldPosition(q.s.position); else { q.g.getWorldPosition(q.s.position); q.s.position.y -= .27 * Y; }")
    s = cambia(s, "(q.s.zancada || 2.35)", "CU.pisa(q)")
    i = s.index("const PT = []"); j = s.index("q.and.d; } }", i) + len("q.and.d; } }")
    return s[:j - 2] + " PT.push([q, k, w]); }\n      if (parte) CU.pesaPiernas(accs, PT, wA, t);" + s[j:]
def modulos():
    for m in VIGENTES:
        s = engancha(open(f"{V}/capas_{m}.js", encoding="utf8").read()); open(f"{V}/capas_{m}_cu.js", "w", encoding="utf8", newline="\n").write("// GENERADO por cuerpo_aj.py desde capas_%s.js: no editar a mano\n" % m + s)
def kit():
    """nucleo/atlas3d/capas_novela2.js: los actores de la novela (la variante más completa) con pies, manos y contraluz solo para personajes"""
    s = engancha(open(f"{V}/capas_asienta_d.js", encoding="utf8").read()); s = cambia(s, "k.far = D + 16 * Y;", "k.far = D + (c.sombraContraLejos ?? 16) * Y;"); s = s[s.index("import") if s.startswith("//") is False else 0:]
    open(f"{V}/../../nucleo/atlas3d/capas_novela2.js", "w", encoding="utf8", newline="\n").write("// ACTORES DE NOVELA 2 [Ajolote 25-dic-2026; docs/atlas3d_capas.md §15.3]. Generado por videos/novela_ermitano/cuerpo_aj.py kit desde capas_asienta_d.js.\n// Opt-in por toma: E.piernas (camina hablando), E.manos + lleva[].agarra (agarre real), E.mate + materiales_novela.js como último módulo y capa.\n" + s)
ARM = URL + "wx_local/item/objectcomponents/weapon/"; PALA = ARM + "pala_2m.glb"; CUCHILLO = ARM + "cuchillo_desollar.glb"
# agarres del kit: dónde se toma cada objeto y cómo va en el puño
A_FAROL = dict(modo="cuelga", punto=[0, .02, 0], eje=[0, 1, 0], cara=[1, 0, 0]); A_ESPADA = dict(modo="puno", punto=[0, 0, 0], eje=[1, 0, 0], cara=[0, -1, 0]); A_CUCHILLO = dict(modo="puno", punto=[-.09, -.005, 0], eje=[-1, 0, 0], cara=[0, -1, 0])
A_COSTILLA = dict(modo="puno", mano="L", punto=[-.2, .03, .03], eje=[-1, 0, 0], cara=[0, 1, 0]); A_HOJA = dict(modo="pinza"); A_BOLSA = dict(modo="cuelga", punto=[0, -.005, 0], eje=[0, 1, 0], cara=[1, 0, 0])
A_PALA = dict(modo="apoya", punto=[-.42, .015, -.005], eje=[-1, 0, 0], cara=[0, 1, 0], en=[.34, 1.26, .36], inclina=[7, 5]); A_PALA_LLEVA = dict(modo="puno", punto=[.0, .015, -.005], eje=[-1, 0, 0], cara=[0, 1, 0])
def aplica(d, n):
    """Pies que andan mientras se habla, objetos en el puño y las orejas del paladín. Se llama al final, una sola vez."""
    d["modulos"] = [re.sub(r"capas_(%s)\.js$" % "|".join(VIGENTES), r"capas_\1_cu.js", m) for m in d["modulos"]]; d["piernas"] = d["manos"] = True
    assert any(m.endswith("_cu.js") for m in d["modulos"]) and not (r := [m for m in d["modulos"] if re.search(r"/capas_(ermitano|asienta|novela)[^/]*(?<!_cu)\.js$", m)]), f"{n}: módulo de actores sin pies ni manos: {d['modulos']}"      # el 25-dic puesto y tumba salieron sin nada de esto por una variante que no estaba en VIGENTES
    for c in d["capas"]:
        if c["tipo"] != "actor": continue
        if c["gltf"].endswith("erm_paladin.glb"): c["gltf"] = c["gltf"].replace("erm_paladin.glb", "erm_paladin_aj.glb"); c["punos"] = URL + "wx_local/npc_ok/erm_bram.glb"; c["oculta"] = "|".join(filter(None, [c.get("oculta"), "Main-hand"]))      # la derecha es para el oficio: el mazo la ocupaba
        L = []
        for q in c.get("lleva") or []:
            g = q.get("gltf", ""); mano = "L" if q.get("hueso") == "HandL" else "R"
            if q.get("entre"): L.append(q); continue
            if g.endswith("shovel.glb"):
                q = dict(gltf=PALA, esc=.95, **{k: q[k] for k in ("de", "a") if k in q})
                if n == "tumba": p = next(x["de"] for x in c["tramos"] if "camina" not in x) + .3; L += [dict(q, agarra=A_PALA_LLEVA, a=p), dict(q, agarra=A_PALA, de=p)]      # la carga mientras camina; al pararse la apoya
                else: L.append(dict(q, agarra=A_PALA | (dict(en=[.1, 1.2, .5]) if n == "alcaldia4" else {})))      # junto al escritorio la pala va al costado, no a través de la mesa
                continue
            a = A_HOJA if "papel" in q else A_FAROL if "lantern" in g else A_ESPADA if "sword" in g else A_COSTILLA if g.endswith("_p_costilla.glb") else A_BOLSA if g.endswith("/bolsa.glb") else None
            if a: q = {k: v for k, v in q.items() if k not in ("pos", "rot", "plomo")}; q["agarra"] = {"mano": mano, **a}
            L.append(q)
        if n == "cementerio" and c["id"] == "nela": L += [dict(gltf=CUCHILLO, esc=.5, agarra=A_CUCHILLO, de=x, a=y) for x, y in [(z["de"], ([w["de"] for w in c["tramos"][i + 1:]] + [1e9])[0]) for i, z in enumerate(c["tramos"]) if z.get("reposo") == "SkinningLoop"]]      # el cuchillo sale cuando destaza, se muevan como se muevan los tiempos
        if L: c["lleva"] = L
    d["capas"] = json.loads(json.dumps(d["capas"]).replace("weapon/sword_1h_long_a_01.glb", "weapon/sword_1h_long_a_01_tx.glb"))      # la espada venía sin su textura (solo el reflejo): salía negra, en la mano y en el suelo
    fuera = any(c["tipo"].startswith("suelo") for c in d["capas"])
    return mate(d, contra=1.7 if fuera else 1.0, **({"noche": round(CIELO / d["luz"], 2)} if CIELO and fuera and d.get("luz", 1) < .6 else {}))      # adentro el filo azul va parejo: a 1.7 pintaba de azul la cuchilla y las nucas
CIELO = 1.5      # ÚNICO valor de la luz de noche: lo que recibe el suelo de los exteriores oscuros (luz < .6). Más = más claro; 0 = apagada, como antes
MATE = "/nucleo/atlas3d/materiales_novela.js"
def mate(d, **k):
    """todo mate menos metal, vidrio, agua y ojos; el contraluz solo toca a los personajes"""
    d["mate"] = True; d["modulos"] = d["modulos"] + [MATE] * (MATE not in d["modulos"]); d["capas"].append(dict(tipo="materiales", **k)); return d
if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["kit"]: kit(); raise SystemExit
    if a[0] == "modulos": modulos()
    else:
        for n in a[1:]:
            if n.startswith("--") or a[a.index(n) - 1] == "--de": continue
            d = json.load(open(f"{V}/{a[a.index('--de') + 1] if '--de' in a else 'toma3'}/{n}.json", encoding="utf8")); an = "--antes" in a
            if "--mide" in a: d["midePies"] = True; d["modulos"] = [re.sub(r"capas_(%s)\.js$" % "|".join(VIGENTES), r"capas_\1_cu.js", m) for m in d["modulos"]]
            if not an: aplica(d, n)
            json.dump(d, open(f"{V}/toma_aj/{'n' if an else 'm'}_{n}.json", "w", encoding="utf8"), ensure_ascii=False)
