# -*- coding: utf-8 -*-
"""KIT RUNA · hornea la luz (Cycles, GPU) de un escenario por GRUPOS y la deja lista para three.js. SIEMPRE dentro de turno.py:
  python nucleo/atlas3d/turno.py --yo <video> "python -X utf8 nucleo/atlas3d/runa/hornear.py alcoba [cuarto_d …] [--m 128] [--px 4096] [--solo grupo,grupo]"
Cada grupo sale en <escena>/luz_<grupo>.jpg = raíz cuadrada de (luz / escala); la escala va en luz.json. Medido 29-dic (RTX 4060): 2048² con 128 muestras = 17 s."""
import json, os, subprocess, sys, time
RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..")); KIT = os.path.join(RAIZ, "videos", "_kit_atlas3d", "runa"); TEX = os.path.join(KIT, "tex")
FIJO = dict(cera=(.62, .52, .36), carbon=(.012, .009, .008), vidrio=(.05, .08, .12), follaje=(.12, .10, .03)); IMG = dict(mesa="videos/er_fia_atrocidades/atlas/fotos/mesa_disco.png", alfombra="videos/er_fia_atrocidades/atlas/fotos/alfombra.jpg", pintura="videos/er_fia_atrocidades/atlas/fotos/pintura_arbol.jpg")


def blender(esc, m, px, solo):
    import bpy, numpy as np
    from mathutils import Vector
    car = os.path.join(KIT, esc); J = json.load(open(os.path.join(car, "geo.json"))); L = json.load(open(os.path.join(car, "luces.json"))); b = open(os.path.join(car, "geo.bin"), "rb").read(); nv, ni = J["nv"], J["ni"]; o = 0; R = []
    for d, k in (("<f4", 3), ("<f4", 3), ("<f4", 2), ("<f4", 2), ("u1", 4)): c = nv * k; R.append(np.frombuffer(b, d, c, o).reshape(nv, k)); o += c * np.dtype(d).itemsize
    V, N, U, Z, T = R; F = np.frombuffer(b, "<u4", ni, o).astype(np.int32); zup = lambda a: np.stack([a[:, 0], -a[:, 2], a[:, 1]], 1).astype(np.float32); V, N = zup(V), zup(N)
    bpy.ops.wm.read_homefile(use_empty=True); sc = bpy.context.scene; sc.render.engine = "CYCLES"; pr = bpy.context.preferences.addons["cycles"].preferences; pr.compute_device_type = "OPTIX"; pr.get_devices()
    for d in pr.devices: d.use = d.type == "OPTIX"
    sc.cycles.device = "GPU"; sc.cycles.samples = m; sc.cycles.max_bounces = 5; sc.cycles.diffuse_bounces = 4; sc.cycles.sample_clamp_indirect = 4; sc.cycles.use_adaptive_sampling = False; w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[1].default_value = 0
    me = bpy.data.meshes.new(esc); n3 = ni // 3; me.vertices.add(nv); me.vertices.foreach_set("co", V.ravel()); me.loops.add(ni); me.loops.foreach_set("vertex_index", F); me.polygons.add(n3); me.polygons.foreach_set("loop_start", np.arange(0, ni, 3, dtype=np.int32)); mi = np.zeros(n3, np.int32)
    for i, (g, a, c) in enumerate(J["grupos"]): mi[a // 3:(a + c) // 3] = i
    im = bpy.data.images.new("luz", px, px, float_buffer=True, alpha=False); im.colorspace_settings.name = "Non-Color"
    for g, *_ in J["grupos"]:
        mt = bpy.data.materials.new(g); mt.use_nodes = True; nt = mt.node_tree; nt.nodes.clear(); out = nt.nodes.new("ShaderNodeOutputMaterial"); bs = nt.nodes.new("ShaderNodeBsdfDiffuse"); nt.links.new(bs.outputs[0], out.inputs[0]); uv = nt.nodes.new("ShaderNodeUVMap"); uv.uv_map = "uv"; at = nt.nodes.new("ShaderNodeAttribute"); at.attribute_name = "tinte"; mu = nt.nodes.new("ShaderNodeVectorMath"); mu.operation = "MULTIPLY"; nt.links.new(at.outputs["Color"], mu.inputs[1]); nt.links.new(mu.outputs[0], bs.inputs["Color"])
        f = os.path.join(RAIZ, IMG[g]) if g in IMG else os.path.join(TEX, g + "_c.jpg")
        if g in FIJO: mu.inputs[0].default_value = FIJO[g]
        else: q = nt.nodes.new("ShaderNodeTexImage"); q.image = bpy.data.images.load(f); nt.links.new(uv.outputs[0], q.inputs[0]); nt.links.new(q.outputs[0], mu.inputs[0])
        if g not in FIJO and g not in IMG: q = nt.nodes.new("ShaderNodeTexImage"); q.image = bpy.data.images.load(os.path.join(TEX, g + "_n.jpg")); q.image.colorspace_settings.name = "Non-Color"; nt.links.new(uv.outputs[0], q.inputs[0]); nm = nt.nodes.new("ShaderNodeNormalMap"); nm.uv_map = "uv"; nm.inputs[0].default_value = .9; nt.links.new(q.outputs[0], nm.inputs[1]); nt.links.new(nm.outputs[0], bs.inputs["Normal"])
        t = nt.nodes.new("ShaderNodeTexImage"); t.image = im; nt.nodes.active = t; me.materials.append(mt)
    me.polygons.foreach_set("material_index", mi); me.polygons.foreach_set("use_smooth", np.ones(n3, bool))
    for n, a in (("uv", U), ("luz", Z)): l = me.uv_layers.new(name=n); l.data.foreach_set("uv", a[F].astype(np.float32).ravel())
    c = me.color_attributes.new("tinte", "FLOAT_COLOR", "POINT"); q = T.astype(np.float32) / 127.5; q[:, 3] = 1; c.data.foreach_set("color", q.ravel()); me.update(calc_edges=True); me.normals_split_custom_set_from_vertices(N.tolist()); me.uv_layers.active = me.uv_layers["luz"]; me.uv_layers["luz"].active_render = True; ob = bpy.data.objects.new(esc, me); sc.collection.objects.link(ob); bpy.context.view_layer.objects.active = ob; ob.select_set(True)
    P = lambda p: Vector((p[0], -p[2], p[1]))
    def col(h): h = h.lstrip("#"); return [((int(h[i:i + 2], 16) / 255 + .055) / 1.055) ** 2.4 for i in (0, 2, 4)]
    for g, l in L["grupos"].items():
        if solo and g not in solo: continue
        LS = []; t0 = time.time(); sc.cycles.samples = int(m * (L.get("muestras") or {}).get(g, 1))
        for q in ([dict(t="punto", p=v, r=.012, e=L.get("vela_e", 1), c="#ffb468") for v in L["velas"]] if l == "velas" else l):
            tp = {"punto": "POINT", "area": "AREA", "foco": "SPOT", "sol": "SUN"}[q["t"]]; d = bpy.data.lights.new("l", tp); d.energy = q["e"]; d.color = col(q["c"]); x = bpy.data.objects.new("l", d); sc.collection.objects.link(x); x.location = P(q["p"]); LS.append(x)
            if tp in ("POINT", "SPOT"): d.shadow_soft_size = q.get("r", .05)
            if tp == "AREA": d.shape = "RECTANGLE"; d.size, d.size_y = q["s"]
            if tp == "SUN": d.angle = q.get("r", .02)
            if tp == "SPOT": d.spot_size = q["ang"]; d.spot_blend = .3
            if "n" in q: x.rotation_euler = (P(q["n"])).to_track_quat("-Z", "Y").to_euler()
        bpy.ops.object.bake(type="DIFFUSE", pass_filter={"INDIRECT"} if g in L.get("indirecto", []) else {"DIRECT", "INDIRECT"}, margin=3, margin_type="EXTEND", use_clear=True); a = np.empty(px * px * 4, np.float32); im.pixels.foreach_get(a); np.save(os.path.join(car, f"_crudo_{g}.npy"), a.reshape(px, px, 4)[::-1, :, :3].astype(np.float16)); print(f"HORNO {esc} {g}: {len(LS)} luces · {time.time() - t0:.0f} s", flush=True)
        for x in LS: bpy.data.objects.remove(x)
    if not solo or "ao" in solo:      # oclusión de contacto (R, orillas) y ancha (V, rincones), horneada: sin ruido, sin halos y sin depender de la cámara (Edson, 29-dic)
        t0 = time.time(); corto, ancho = L.get("ao", [.13, .75]); sc.cycles.samples = 48
        for mt in me.materials:
            nt = mt.node_tree; out = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"); em = nt.nodes.new("ShaderNodeEmission"); cc = nt.nodes.new("ShaderNodeCombineColor")
            for i, ds in enumerate((corto, ancho)): q = nt.nodes.new("ShaderNodeAmbientOcclusion"); q.samples = 8; q.inputs["Distance"].default_value = ds; nt.links.new(q.outputs["AO"], cc.inputs[i])
            nt.links.new(cc.outputs[0], em.inputs[0]); nt.links.new(em.outputs[0], out.inputs[0])
        bpy.ops.object.bake(type="EMIT", margin=3, margin_type="EXTEND", use_clear=True); a = np.empty(px * px * 4, np.float32); im.pixels.foreach_get(a); np.save(os.path.join(car, "_crudo_ao.npy"), a.reshape(px, px, 4)[::-1, :, :3].astype(np.float16)); print(f"HORNO {esc} ao: {corto} y {ancho} m · {time.time() - t0:.0f} s", flush=True)


def codifica(esc, solo):
    import cv2, numpy as np
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); car = os.path.join(KIT, esc); fj = os.path.join(car, "luz.json"); E = json.load(open(fj)) if os.path.exists(fj) else {}; L = json.load(open(os.path.join(car, "luces.json")))
    from previa import lee
    import malla  # noqa: F401
    J, V, N, U, Z, T, F = lee(car)
    for g in [*L["grupos"], "ao"]:
        f = os.path.join(car, f"_crudo_{g}.npy")
        if (solo and g not in solo) or not os.path.exists(f): continue
        a = np.nan_to_num(np.load(f).astype(np.float32)); px = a.shape[0]
        if "ocup" not in locals() or ocup.shape[0] != px:
            ocup = np.zeros((px, px), np.uint8); q = (np.stack([Z[:, 0], 1 - Z[:, 1]], 1) * px * 16).astype(np.int32)[F]
            for t in q: cv2.fillConvexPoly(ocup, t, 255, 8, 4)
            ocup = cv2.dilate(ocup, np.ones((3, 3), np.uint8))
        if g == "ao": a[..., 2] = 1; a = np.clip(a, 0, 1) ** 2
        r = np.sqrt(np.maximum(a, 0)); lim = cv2.medianBlur(r, 3); r = np.where(r > lim * 1.6 + .02, lim, r)      # luciérnagas
        s = cv2.bilateralFilter(r, 5, float(np.percentile(r, 95)) * .06, 1.6); esc_ = float(np.percentile(s[ocup > 0], 99.97)) ** 2 + 1e-6 if g != "ao" else 1.0; m = (ocup > 0).astype(np.float32); py = [(s * m[..., None], m)]      # relleno de los huecos: nada negro se cuela por los bordes al alejarse
        while py[-1][1].shape[0] > 8: c, w = py[-1]; py.append((cv2.resize(c, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), cv2.resize(w, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)))
        x = py[-1][0] / np.maximum(py[-1][1], 1e-6)[..., None]
        for c, w in py[-2::-1]: x = cv2.resize(x, (c.shape[1], c.shape[0]), interpolation=cv2.INTER_LINEAR); k = np.minimum(1, w * 4)[..., None]; x = np.where(w[..., None] > 1e-4, c / np.maximum(w, 1e-4)[..., None], x) * k + x * (1 - k)
        cv2.imwrite(os.path.join(car, f"luz_{g}.jpg"), (np.clip(x / esc_ ** .5, 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 95, cv2.IMWRITE_JPEG_SAMPLING_FACTOR, 0x111111]); E["_ao" if g == "ao" else g] = round(esc_, 5); os.remove(f); print("luz", esc, g, "escala", round(esc_, 5), flush=True)
    json.dump(E, open(fj, "w"))


if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]; m, px, solo = 128, None, None
    if "--m" in a: i = a.index("--m"); m = int(a[i + 1]); del a[i:i + 2]
    if "--px" in a: i = a.index("--px"); px = int(a[i + 1]); del a[i:i + 2]
    if "--solo" in a: i = a.index("--solo"); solo = a[i + 1].split(","); del a[i:i + 2]
    if "--" in sys.argv: blender(a[0], m, px, solo)
    else:
        for e in a:
            t = time.time(); q = px or json.load(open(os.path.join(KIT, e, "geo.json")))["px"]; subprocess.run(["C:/Program Files/Blender Foundation/Blender 4.2/blender.exe", "-b", "--factory-startup", "--python-exit-code", "3", "-P", os.path.abspath(__file__), "--", e, "--m", str(m), "--px", str(q)] + (["--solo", ",".join(solo)] if solo else []), check=True); codifica(e, solo); print("HORNEADO", e, round(time.time() - t), "s", flush=True)
