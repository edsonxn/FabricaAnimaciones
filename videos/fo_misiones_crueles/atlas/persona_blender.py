# -*- coding: utf-8 -*-
"""Corre DENTRO de Blender (lo llama personas.py): arma un PERSONAJE de Fallout: New Vegas con UNA armadura hecha del skeleton.nif
y le hornea VARIOS clips .kf del juego → .glb con piel y animaciones con nombre (`anims` / `anim` de la capa modelo).
Diferencia con pose_kf.py del kit (estático): aquí el actor SE MUEVE (toca la guitarra, cava, embiste, cae).
  blender -b --factory-startup --python persona_blender.py -- <plan.json>
plan = {salida, esq, nifs: [{ruta, hueso?, animobj?, quita?, solo?, tinte?, tex?, escala?}], clips: [{nombre, kfs: [ruta…], t0?, t1?, vel?, raiz?: "quieta"}], fps}
Lo RÍGIDO (pelo, sombrero, arma, guitarra) trae en el .nif el hueso donde se cuelga (cadena «Prn»): el launcher lo pasa en `hueso`.
"""
import json, math, os, re, sys
import bpy
from mathutils import Matrix, Quaternion, Vector

P = json.load(open(sys.argv[sys.argv.index("--") + 1], encoding="utf-8"))
KIT = P["kit"]
sys.path.insert(0, P["pynifly"]); sys.path.insert(0, KIT)
import io_scene_nifly  # noqa: E402
io_scene_nifly.register()
import nif as NIF  # noqa: E402
import kf as KFM  # noqa: E402

for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
FPS = P.get("fps", 20)
bpy.context.scene.render.fps = FPS
GORE = re.compile(r"meat|(head|neck|body|limb)caps?\b|(head|neck|body|limb)caps?[:.\d]|blown ?offs?|pip ?boy ?on|pipboyarm|bhk|collision|editormarker|_lod|shadow", re.I)
CABEZA = Matrix.Translation(Vector((0, .3, 112.8)))        # sitio de las piezas de cabeza (traslación de HeadMale en headhuman.nif)

esq = KFM.esqueleto(P["esq"])
for n in P["nifs"]:                                        # nodos propios de un animobject (la guitarra): cuelgan del hueso Prn
    if n.get("animobj"):
        for k, (pa, tr, rot, esc) in KFM.esqueleto(n["ruta"]).items():
            if k not in esq:
                esq[k] = (pa if pa else n["hueso"], tr, rot, esc)

DOB = {}                                                   # arma que se DOBLA (T2): 3 huesos en cadena a lo largo del cañón
for n in P["nifs"]:
    if n.get("dobla"):
        E2 = KFM.esqueleto(n["ruta"])
        pn = next((v[1] for k, v in E2.items() if re.search("projectile|muzzle", k, re.I)), None)
        v = Vector(pn) if pn is not None else Vector((0, 60, 0))
        ej = max(range(3), key=lambda i: abs(v[i])); sg = 1 if v[ej] > 0 else -1; L = abs(v[ej])
        cortes = [L * f for f in n["dobla"]]
        DOB = dict(eje=ej, sg=sg, cortes=cortes, hueso=n.get("hueso") or "Weapon", base=[0 if i == ej else v[i] for i in range(3)])
        pa, ant = DOB["hueso"], Vector((0, 0, 0))
        for i, c0 in enumerate(cortes):
            q = Vector(DOB["base"]); q[ej] = sg * c0
            esq[f"WDobla{i + 1}"] = (pa, tuple(q - ant), Matrix.Identity(3), 1.0)
            pa, ant = f"WDobla{i + 1}", q
        print("DOBLA punta", [round(x, 1) for x in v], "cortes", [round(x, 1) for x in cortes], flush=True)


def mat(tr, rot, esc=1.0):
    m = (Matrix(rot) if not isinstance(rot, Quaternion) else rot.to_matrix()).to_4x4()
    return Matrix.Translation(Vector(tr)) @ m @ Matrix.Scale(esc, 4)


def mundo(pose, cache):
    def f(n):
        if n in cache:
            return cache[n]
        pa, tr, rot, esc = esq[n]
        if n in pose:
            a, q = pose[n]
            tr = a if a is not None else tr
            rot = Quaternion(q) if q is not None else rot
        m = mat(tr, rot, esc)
        if pa in esq and pa != n:
            m = f(pa) @ m
        cache[n] = m
        return m
    for n in esq:
        f(n)
    return cache


REPOSO = mundo({}, {})


def nif_de(bl):
    if bl in esq:
        return bl
    m = re.match(r"^(\S+) (.+)\.([LR])$", bl)
    if m:
        for c in (f"{m[1]} {m[3]} {m[2]}", f"{m[1]} {m[3]}{m[2]}"):
            if c in esq:
                return c
    return None


# --- mallas -------------------------------------------------------------------------------------------------------------
mallas = []
for n in P["nifs"]:
    antes = set(bpy.data.objects)
    for o in list(bpy.context.selected_objects):
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    bpy.ops.import_scene.pynifly(filepath=n["ruta"], do_create_bones=False, do_import_collisions=False, do_import_animations=False)
    nuevos = [o for o in bpy.data.objects if o not in antes]
    NIF.poner_difusas(nuevos, n["ruta"])
    bpy.context.view_layer.update()
    for o in nuevos:
        if o.type != "MESH" or not o.data.polygons or o.display_type in ("WIRE", "BOUNDS") or GORE.search(o.name):
            continue
        if n.get("quita") and re.search(n["quita"], o.name, re.I):
            continue
        if n.get("solo") and not re.search(n["solo"], o.name, re.I):
            continue
        piel = any(m.type == "ARMATURE" for m in o.modifiers)
        mw = o.matrix_world.copy()
        me = o.data.copy()
        nue = bpy.data.objects.new("P_" + o.name, me)
        for vg in o.vertex_groups:
            nue.vertex_groups.new(name=vg.name)
        if piel:
            me.transform(mw)
            for vg in nue.vertex_groups:
                k = nif_de(vg.name)
                if k:
                    vg.name = k
                else:
                    print("AVISO grupo sin hueso", o.name, vg.name)
        else:
            h = n.get("hueso") or "Bip01 Head"
            if n.get("animobj"):                            # malla colgada de un nodo animado propio
                nodo = next((k for k in KFM.esqueleto(n["ruta"]) if o.name.lower().startswith(k.lower())), h)
                loc = mundo_nif = Matrix.Identity(4)
                E2 = KFM.esqueleto(n["ruta"])
                def w(k):
                    pa, tr, rot, esc = E2[k]
                    m = mat(tr, rot, esc)
                    return w(pa) @ m if pa in E2 else m
                loc = w(nodo).inverted() @ mw if nodo in E2 else mw
                me.transform(REPOSO[nodo] @ loc); h = nodo
            elif h == "Bip01 Head" and "/creatures/" not in P["esq"].replace("\\", "/").lower():      # 29-dic: los perros cuelgan ojos y domo de SU cabeza, no de la humana
                me.transform(CABEZA @ mw)
            else:
                me.transform(REPOSO[h] @ mw)
            for vg in list(nue.vertex_groups):
                nue.vertex_groups.remove(vg)
            if n.get("dobla"):
                gs = [nue.vertex_groups.new(name=k) for k in (h, "WDobla1", "WDobla2", "WDobla3")]
                I = REPOSO[h].inverted()
                for vt in me.vertices:
                    z_ = (I @ vt.co)[DOB["eje"]] * DOB["sg"]; k = sum(z_ > c0 for c0 in DOB["cortes"])
                    gs[k].add([vt.index], 1.0, "REPLACE")
            else:
                nue.vertex_groups.new(name=h).add(range(len(me.vertices)), 1.0, "REPLACE")
            nue["_rigida"] = 1
        nue["_nif"] = n["ruta"]; nue["_tinte"] = json.dumps(n.get("tinte")); nue["_tex"] = n.get("tex") or ""
        bpy.context.scene.collection.objects.link(nue)
        mallas.append(nue)
        print("MALLA", os.path.basename(n["ruta"]), o.name, "piel" if piel else "rigida", "→", "" if piel else h, len(me.vertices), flush=True)
    for o in nuevos:
        bpy.data.objects.remove(o, do_unlink=True)

# --- materiales (Principled + difusa; recorte por alfa solo si lo dice el .nif) ------------------------------------------
NO_DIF = ("_n.", "_msn", "_g.", "_m.", "_e.", "_s.", "_p.", "_em.", "_sk.", "_b.", "cubemap", "/cubemaps/")


def imagenes(nt, vistos=None):
    vistos = vistos or set(); out = []
    for nd in nt.nodes:
        if nd.type == "TEX_IMAGE" and nd.image:
            out.append(nd.image)
        elif nd.type == "GROUP" and nd.node_tree and nd.node_tree.name not in vistos:
            vistos.add(nd.node_tree.name); out += imagenes(nd.node_tree, vistos)
    return out


for o in mallas:
    tinte, tex = json.loads(o["_tinte"]), o["_tex"]
    for i, m in enumerate(list(o.data.materials)):
        if not m or not m.use_nodes:
            continue
        m = m.copy(); o.data.materials[i] = m
        imgs = imagenes(m.node_tree)
        dif = next((x for x in imgs if not any(s in (x.filepath or x.name).lower().replace("\\", "/") for s in NO_DIF)), None)
        if tex:
            dif = bpy.data.images.load(tex)
        alfa = bool(m["_alfa_nif"]) if "_alfa_nif" in m else getattr(m, "blend_method", "OPAQUE") != "OPAQUE"
        nt = m.node_tree; nt.nodes.clear()
        out = nt.nodes.new("ShaderNodeOutputMaterial"); b = nt.nodes.new("ShaderNodeBsdfPrincipled")
        b.inputs["Roughness"].default_value = .88
        nt.links.new(b.outputs[0], out.inputs[0])
        if dif:
            tx = nt.nodes.new("ShaderNodeTexImage"); tx.image = dif
            sal = tx.outputs["Color"]
            if tinte:                                       # color de pelo del PNJ (HCLR): factor de color del glTF
                mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"
                mx.inputs[0].default_value = 1.0
                nt.links.new(sal, mx.inputs[6]); mx.inputs[7].default_value = (*tinte, 1)
                sal = mx.outputs[2]
            nt.links.new(sal, b.inputs["Base Color"])
            if alfa:
                lt = nt.nodes.new("ShaderNodeMath"); lt.operation = "LESS_THAN"; lt.inputs[1].default_value = .4
                inv = nt.nodes.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1.0
                nt.links.new(tx.outputs["Alpha"], lt.inputs[0]); nt.links.new(lt.outputs[0], inv.inputs[1])
                nt.links.new(inv.outputs[0], b.inputs["Alpha"])
                m.blend_method = "CLIP"; m.alpha_threshold = .4
        print("MAT", o.name, "→", os.path.basename(dif.filepath) if dif else "SIN TEXTURA", "alfa" if alfa else "", flush=True)

# --- armadura propia con el reposo del juego ----------------------------------------------------------------------------
usados = {vg.name for o in mallas for vg in o.vertex_groups}
huesos = set()
for n in usados:
    while n in esq and n not in huesos:
        huesos.add(n); n = esq[n][0]
arm_d = bpy.data.armatures.new("arm"); arm = bpy.data.objects.new("actor", arm_d)
bpy.context.scene.collection.objects.link(arm)
bpy.context.view_layer.objects.active = arm; arm.select_set(True)
bpy.ops.object.mode_set(mode="EDIT")


def prof(n):
    k = 0
    while esq[n][0] in huesos:
        n = esq[n][0]; k += 1
    return k


orden = sorted(huesos, key=prof)
for n in orden:
    e = arm_d.edit_bones.new(n); e.head = (0, 0, 0); e.tail = (0, 4, 0)
    e.matrix = REPOSO[n].normalized() if hasattr(REPOSO[n], "normalized") else REPOSO[n]
    pa = esq[n][0]
    if pa in huesos:
        e.parent = arm_d.edit_bones[pa]; e.use_connect = False
bpy.ops.object.mode_set(mode="OBJECT")
MR = {n: arm_d.bones[n].matrix_local.copy() for n in orden}
CORR = {n: REPOSO[n].inverted() @ MR[n] for n in orden}
for o in mallas:
    md = o.modifiers.new("arm", "ARMATURE"); md.object = arm; o.parent = arm

# --- clips --------------------------------------------------------------------------------------------------------------
arm.animation_data_create()
dg = None


def dur_kf(ruta):
    """(t0, t1) del clip: se sondea con kf.pose en None/fin leyendo la cabecera."""
    b = open(ruta, "rb").read()
    tipos, pos, cad, _ = KFM._bloques(b)
    j = next(i for i, x in enumerate(tipos) if x == "NiControllerSequence")
    L = KFM._L(b, pos[j]); L.i32(); nb = KFM._n(L, 2000); L.u32()
    for _ in range(nb):
        L.i32(); L.i32(); L.u8(); L.i32()
        for _ in range(4):
            L.i32()
    KFM._f(L); L.i32(); L.u32(); KFM._f(L)
    return KFM._f(L), KFM._f(L)


for c in P["clips"]:
    dd = [dur_kf(k) for k in c["kfs"]]
    t0, t1 = dd[-1]
    a, z = c.get("t0", t0), c.get("t1", t1)
    if z == "fin":
        z = t1
    if c.get("fijo") is not None:                          # pose quieta (un cuadro) sostenida
        a = z = c["fijo"] if c["fijo"] != "fin" else t1
    nf = max(2, int(round((z - a) * FPS)) + 1)
    marcos = []
    for i in range(nf):
        t = a + (z - a) * i / (nf - 1)
        pz = {}
        for k, (k0, k1) in zip(c["kfs"], dd):
            tk = t if k is c["kfs"][-1] else k0 + (t - a) % max(k1 - k0, .01)
            pz.update({q: v for q, v in KFM.pose(k, tk).items()})
        if c.get("piernas"):                                # de la cintura para abajo manda OTRO clip (sentado) y el torso conserva su postura en el mundo
            sit = KFM.pose(c["piernas"], 0); ql = lambda d, b: Quaternion(d[b][1])
            wg, ws = ql(pz, "Bip01 NonAccum") @ ql(pz, "Bip01 Pelvis"), ql(sit, "Bip01 NonAccum") @ ql(sit, "Bip01 Pelvis")
            lat = lambda Q_: (lambda v: math.atan2(v.y, v.x))(Q_ @ Vector((0, 0, 1)))
            wsp = Quaternion((0, 0, 1), lat(ws) - lat(wg)) @ wg @ ql(pz, "Bip01 Spine")
            for q, v in sit.items():
                if re.search(r"NonAccum|Pelvis|Thigh|Calf|Foot|Toe", q):
                    pz[q] = v
            pz["Bip01 Spine"] = (pz["Bip01 Spine"][0], tuple(ws.inverted() @ wsp))
            GU = "Dummy_Main_Anim"                              # la guitarra cuelga de la pelvis: acompaña al torso, no a la pelvis sentada
            if GU in esq:
                T_, pa = Matrix.Identity(4), esq[GU][0]
                while pa in esq and pa != "Bip01 Pelvis":
                    T_ = mat(*esq[pa][1:]) @ T_; pa = esq[pa][0]
                gi = (ws.inverted() @ Quaternion((0, 0, 1), lat(ws) - lat(wg)) @ wg).to_matrix().to_4x4()
                a_, q_ = pz.get(GU, (None, None))
                m_ = T_.inverted() @ gi @ T_ @ mat(a_ if a_ is not None else esq[GU][1], Quaternion(q_) if q_ is not None else esq[GU][2])
                pz[GU] = (tuple(m_.translation), tuple(m_.to_quaternion()))
        if c.get("sin"):
            for q in [q for q in pz if re.search(c["sin"], q)]:
                pz.pop(q)
        if DOB and c.get("dobla"):                          # grados que se tuerce el cañón: de → a en `dur` s
            d0, d1, du = c["dobla"]; k = min(1.0, (t - a) / max(du, .01)); k = 1 - (1 - k) ** 3
            ax = Vector([0, 0, 0]); ax[(DOB["eje"] + 2) % 3] = 1.0 * DOB["sg"]
            for i in (1, 2, 3):
                pz[f"WDobla{i}"] = (None, tuple(Quaternion(ax, math.radians((d0 + (d1 - d0) * k) / 3))))
        marcos.append(mundo(pz, {}))
    # rumbo: frente medio del clip (muslos) → +Y; la raíz no avanza (el motor mueve al actor con `camina`)
    fr = Vector((0, 0, 0))
    if "Bip01 L Thigh" in esq:
        for M in marcos[:: max(1, len(marcos) // 8)]:
            iz = M["Bip01 L Thigh"].translation - M["Bip01 R Thigh"].translation
            fr += Vector((iz.x, iz.y, 0)).cross(Vector((0, 0, 1)))
    yaw = math.atan2(fr.x, fr.y) if fr.length > 1 and not c.get("sinrumbo") else 0.0
    R = Matrix.Rotation(yaw + math.radians(c.get("giro", 0)), 4, "Z")
    ref = "Bip01 Pelvis" if "Bip01 Pelvis" in esq else orden[0]
    p0, pn = marcos[0][ref].translation.copy(), marcos[-1][ref].translation.copy()
    corr = []
    for i in range(nf):
        d = p0.copy()
        if c.get("raiz") != "libre":
            d = p0.lerp(pn, i / (nf - 1))
        corr.append(R @ Matrix.Translation(Vector((-d.x, -d.y, 0))))
    marcos = [{n: corr[i] @ marcos[i][n] @ CORR[n] for n in orden} for i in range(nf)]
    act = bpy.data.actions.new(c["nombre"]); act.use_fake_user = True
    arm.animation_data.action = act

    def escribe(dz):
        for n in orden:
            pb = arm.pose.bones[n]; pb.rotation_mode = "QUATERNION"
            pa = esq[n][0]
            L_, Q_, ant = [], [], None
            for M in marcos:
                X = Matrix.Translation(Vector((0, 0, dz))) @ M[n]
                if pa in huesos:
                    Pm = Matrix.Translation(Vector((0, 0, dz))) @ M[pa]
                    B = (MR[pa].inverted() @ MR[n]).inverted() @ (Pm.inverted() @ X)
                else:
                    B = MR[n].inverted() @ X
                l, q, _ = B.decompose()
                if ant is not None and ant.dot(q) < 0:
                    q = -q
                ant = q; L_.append(l); Q_.append(q)
            dp = f'pose.bones["{n}"].'
            for prop, vals, k in (("location", L_, 3), ("rotation_quaternion", Q_, 4)):
                for ix in range(k):
                    fc = act.fcurves.find(dp + prop, index=ix) or act.fcurves.new(dp + prop, index=ix)
                    if len(fc.keyframe_points) != nf:
                        fc.keyframe_points.add(nf)
                    co = []
                    for i in range(nf):
                        co += [i, vals[i][ix]]
                    fc.keyframe_points.foreach_set("co", co); fc.update()

    escribe(0)
    lo, hi = 1e9, -1e9
    bx = [1e9, -1e9, 1e9, -1e9]
    for i in sorted({0, nf // 4, nf // 2, 3 * nf // 4, nf - 1}):
        bpy.context.scene.frame_set(i)
        dg = bpy.context.evaluated_depsgraph_get()
        l2 = 1e9
        for o in mallas:
            ev = o.evaluated_get(dg); mm = ev.to_mesh()
            zs = [(ev.matrix_world @ v.co) for v in mm.vertices]
            if not (o.get("_rigida") and any(not m.get("_rigida") for m in mallas)):      # el piso lo marcan los pies, no la pala
                l2 = min(l2, min(v.z for v in zs))
            hi = max(hi, max(v.z for v in zs))
            bx = [min(bx[0], min(v.x for v in zs)), max(bx[1], max(v.x for v in zs)), min(bx[2], min(v.y for v in zs)), max(bx[3], max(v.y for v in zs))]
            ev.to_mesh_clear()
        lo = min(lo, l2)
    if c.get("suelo") != False:  # noqa: E712
        escribe(-lo)
    tr = arm.animation_data.nla_tracks.new(); tr.name = c["nombre"]
    tr.strips.new(c["nombre"], 0, act); tr.mute = True
    print("CLIP", c["nombre"], "t %.2f-%.2f" % (a, z), nf, "cuadros; giro %.0f" % math.degrees(yaw), "suelo %.1f alto %.0f" % (lo, hi - lo),
          "caja", [round(v) for v in bx], flush=True)
arm.animation_data.action = None
for tr in arm.animation_data.nla_tracks:
    tr.mute = False
bpy.context.scene.frame_set(0)
os.makedirs(os.path.dirname(P["salida"]), exist_ok=True)
bpy.ops.export_scene.gltf(filepath=P["salida"], export_format="GLB", export_animations=True, export_animation_mode="NLA_TRACKS",
                          export_skins=True, export_def_bones=False, export_apply=False, export_image_format="JPEG", export_jpeg_quality=88,
                          export_morph=False, export_lights=False, export_cameras=False, export_optimize_animation_size=True)
print("GLB", P["salida"], os.path.getsize(P["salida"]), flush=True)
