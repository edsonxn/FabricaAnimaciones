# -*- coding: utf-8 -*-
"""Orcos y trols de VANILLA, jabalí, armas de nivel 1, sonidos y el Valle de los Retos, de Classic Era (dentro de turno.py):
python exp/exporta.py [ver] [saca] [cosas] [sonidos] [terreno]"""
import json, os, re, sys, time; A = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/"); C = A + "/../../novela_comica_prueba/exp"; sys.path[:0] = [C, A + "/../../../nucleo/atlas3d/wowexport"]; sys.stdout.reconfigure(encoding="utf-8")
import classic, puente, vanilla as V, saca; from puente import js; H = V.BASE; ARG = sys.argv[1:] or ["ver", "saca", "cosas", "sonidos"]
V.Q = json.load(open(A + "/elenco.json", encoding="utf-8")); saca.OUT = A + "/crudo"; saca.AU = os.path.normpath(A + "/../audio/juego").replace("\\", "/"); os.makedirs(saca.OUT, exist_ok=True)
AN = V.ANIMS + "EmoteEat EmoteWork EmoteRoar SitGroundDown SitGroundUp Attack1H Attack2HL Sprint Kick EmoteKneel EmoteDance Dodge".split()
def oye(f, *a, **k):
    t = time.time()
    try: r = f(*a, **k)
    except Exception as x: r = "ERROR " + str(x)[:260]
    print(f"{time.time() - t:5.0f}s", *[str(q)[:60] for q in a[:2]], "→", str(r)[:300], flush=True); return r
def foto(k):
    d = js("const c=document.querySelector('.char-preview canvas'); await new Promise(r=>requestAnimationFrame(r)); return await new Promise(r=>requestAnimationFrame(()=>r(c.toDataURL('image/png'))))", 30); open(f"{A}/../previews/v_{k}.png", "wb").write(V.base64.b64decode(d.split(",")[1])); return "foto"
def idn(p): return js("return require_listfile().getByFilename(%s)" % json.dumps(p), 20)
def orejas(k):
    "los trols clásicos salían con la oreja apagada (hueco triangular y arete flotando): se prende la pieza 702"
    return js("const L=require_core().view.chrCustGeosets; const O=L.filter(g=>g.id>=700&&g.id<800); const antes=O.map(g=>[g.id,g.checked]); if(O.length>0){const m=Math.max(...O.map(g=>g.id)); for(const g of O)g.checked=(g.id===m);} return [antes,L.filter(g=>g.checked).map(g=>g.id)]", 20)
def persona(k):
    r, g, *_ = V.Q[k]; ini = time.time(); f0 = "%s/%s" % ({2: "orc", 8: "troll"}[r], ("male", "female")[g]); i = idn("character/%s/%s.m2" % (f0, f0.replace("/", "")))
    js("const v=require_core().view; Object.assign(v.config,{exportCharacterFormat:'GLB',exportModelFormat:'GLB',modelsExportAnimations:true,overwriteFiles:true,enableSharedTextures:false,exportDirectory:%s}); await window.__exportaPersonaje(); return 1" % json.dumps((H + "/export").replace("/", "\\")), 110)
    n = [os.path.join(d, f) for d, _, F in os.walk(H + "/export/character") for f in F if f.endswith(".glb") and os.path.getmtime(os.path.join(d, f)) > ini - 1]; assert n, "no salió"
    adj = js("""const c=require_core().view.casc; const M=require_M2Loader(); const L=M.M2Loader||M; const m=new L(await c.getFile(%d)); await m.load();
const o={}; for(const [n,i] of [['hombroR',5],['hombroL',6],['manoR',1],['manoL',2],['cabeza',11]]){const a=m.getAttachmentById(i); if(a)o[n]=[a.position[0],a.position[2],-a.position[1]].map(x=>+x.toFixed(4));} return o""" % i, 60)
    json.dump(adj, open(f"{A}/../npc/{k}.adj.json", "w")); q = V.subprocess.run([sys.executable, A + "/../../../nucleo/atlas3d/adelgazar.py", n[0], f"{A}/../npc/{k}.glb", *AN], capture_output=True, text=True, encoding="utf-8", errors="replace"); return adj, os.path.getsize(f"{A}/../npc/{k}.glb") // 1000, q.stderr[-160:]
ARMAS = dict(maza=36, hacha=37, hachon=12282, daga=2092, baston=35, espada=25, espadon=49778, arco=2504, escudo=2362)
SON = dict(j_aggro1="creature/boar/mwildboaraggro1", j_aggro2="creature/boar/mwildboaraggro2", j_aggro3="creature/boar/mwildboaraggro3", j_ataque1="creature/boar/mwildboarattack1", j_herida1="creature/boar/mwildboarwound1", j_herida2="creature/boar/mwildboarwound2", j_herida3="creature/boar/mwildboarwound3", j_crit="creature/boar/mwildboarwoundcritical1", j_muere="creature/boar/mwildboardeath1",
  o_ataque1="character/playerexertions/orcmale/orcmalemainattacka", o_ataque2="character/playerexertions/orcmale/orcmalemainattackb", o_ataque3="character/playerexertions/orcmale/orcmalemainattackc", o_salto="character/playerexertions/orcmale/orcmalemainjump", o_suspiro="character/orc/orcmale/orcmalesigh01", o_risa="character/orc/orcmale/orcmalelaugh01", o_bosteza="character/orc/orcmale/orcmaleyawn01", oa_suspiro="character/orc/female/orcfemalesigh01",
  t_risa="character/troll/trollmalelaugh01", t_hola1="character/troll/trollvocalmale/trollmalehello01", t_hola2="character/troll/trollvocalmale/trollmalehello02", t_viva="character/troll/trollvocalmale/trollmalecheer01", tf_suspiro="character/troll/trollfemalesigh01",
  maza1="item/weapons/mace1h/1hmacehitflesh1a", maza2="item/weapons/mace1h/1hmacehitflesh1b", maza_crit="item/weapons/mace1h/1hmacehitfleshcrit", mazon="item/weapons/mace2h/2hmacehitflesh1a", mazon_crit="item/weapons/mace2h/2hmacehitfleshcrit", mazon_piedra="item/weapons/mace2h/2hmacehitstone1a", bebe="interface/idrinking1", nivel2="interface/levelup2", susurro="interface/itellmessage",
  amb1="ambience/zoneambience/canyondesertday", amb2="ambience/zoneambience/plainsdesertday", **{f"dig{i}": f"creature/crypt{i}" for i in ()})
SON1 = dict(ui_crea="interface/icreatecharactera", ui_boton="interface/iuimainmenubuttona", ui_boton2="interface/iuiinterfacebuttona", ui_clic="interface/magicclick", ui_error="interface/error", ui_falla="interface/igquestfailed", ui_pestana="interface/ucharactersheettab", **{f"caida_{c}": f"spells/playerdamage/fallingdamage{c}" for c in "abc"}, **{f"o_viva{i}": f"character/orc/orcvocalmale/orcmalecheer0{i}" for i in (1, 2)}, **{f"o_no{i}": f"character/orc/orcvocalmale/orcmaleno0{i}" for i in (1, 2, 3)}, **{f"o_carga{i}": f"character/orc/orcvocalmale/orcmalecharge0{i}" for i in (1, 2, 3)}, o_trompetilla="character/orc/orcvocalmale/orcmaleraspberry01", o_llora="character/orc/orcmale/orcmalecry01")
UI = ["interface/glues/common/" + q for q in ("glues-editbox-background", "glue-panel-button-up", "glue-panel-button-down", "glues-bigbutton-up", "glues-bigbutton-down", "glue-tooltip-background", "glue-tooltip-border", "wow_classic-logohr", "glue-rightarrow-button-up", "glue-leftarrow-button-up")] + ["interface/glues/charactercreate/" + q for q in ("ui-charactercreate-background", "ui-charactercreate-banners", "ui-charactercreate-classes", "ui-charactercreate-factions", "ui-charactercreate-gender", "ui-charactercreate-outerborder", "ui-charactercreate-races", "charactercreate-labelframe", "charactercreate-faction", "ui-charactercreate-iconshadow", "ui-rotationright-big-up")]
MUS = dict(mus_tema="music/gluescreenmusic/wow_main_theme", mus_seca1="music/zonemusic/barrendry/daybarrendry01", mus_seca2="music/zonemusic/barrendry/daybarrendry02", mus_seca3="music/zonemusic/barrendry/daybarrendry03", mus_des1="music/zonemusic/desert/daydesert01", mus_des2="music/zonemusic/desert/daydesert02")
def terreno(c):
    x, y = map(int, c.split("_"))
    if os.path.exists(f"{H}/export/maps/kalimdor/_{c}.ok"): return "ya"
    js("""window.__est={ok:0}; (async()=>{ try{ const c=require_core(),A=require_ADTExporter(),H=require_export_helper(),v=c.view.config;
Object.assign(v,{exportMapFormat:'OBJ',exportModelFormat:'OBJ',mapsIncludeWMO:true,mapsIncludeM2:true,mapsIncludeWMOSets:true,mapsIncludeFoliage:false,mapsIncludeLiquid:true,mapsIncludeGameObjects:false,mapsIncludeHoles:true,mapsExportRaw:false,overwriteFiles:false,modelsExportAnimations:false,modelsExportCollision:false});
const h=new H(1,'tile'); h.start(); const a=new A(1,'kalimdor',%d); const r=await a.export(H.getExportPath('maps/kalimdor'),2048,undefined,h); h.mark('t',true); h.finish(); window.__est={ok:1,r}; }catch(e){ window.__est={ok:-1,e:String(e.stack||e).slice(0,400)}; } })(); return 1""" % (x * 64 + y)); t0 = time.time()
    while time.time() - t0 < 900:
        time.sleep(3); e = js("return window.__est", 60)
        if e["ok"]: break
    if e["ok"] == 1: open(f"{H}/export/maps/kalimdor/_{c}.ok", "w").close()
    return e
if __name__ == "__main__":
    if ARG == ["terreno"]: print("el terreno va por casillas: 40_33 39_33 40_32 39_32 40_34 39_34"); sys.exit(0)
    classic.carga()
    try:
        if "escena1" in ARG:
            for k in ("roko", "roko2", "roko3"): oye(V.viste, k); oye(foto, k); k != "roko3" and oye(persona, k)
            i = idn("interface/glues/models/ui_orc/ui_orc.m2"); oye(saca.m2, i, "ui_orc"); os.makedirs(A + "/ui", exist_ok=True)
            for n in UI:
                j = idn(n + ".blp"); oye(lambda n: js("const B=require_blp();const d=await require_core().view.casc.getFile(%d);await new B(d).saveToPNG(%s,15);return 1" % (j, json.dumps(f"{A}/ui/{n.split('/')[-1]}.png")), 60), n) if j else print("no está", n)
            for e, D in (("ogg", {**SON1, **{k: v for k, v in SON.items() if k[:2] == "o_"}}), ("mp3", {"mus_tema": MUS["mus_tema"]})):
                for n, p in D.items(): i = idn(f"sound/{p}.{e}"); oye(saca.son, i, f"{n}.{e}") if i else print("no está", p, flush=True)
        SOLO = [x for x in ARG if x in V.Q]; "saca" in ARG and ARG.append("pelo")     # python exp/exporta.py saca tomas curita = solo ésos
        for k in (SOLO or V.Q) if {"ver", "saca"} & set(ARG) else ():
            oye(V.viste, k); "ver" in ARG and oye(foto, k); "saca" in ARG and (oye(orejas, k), oye(persona, k), V.subprocess.run([sys.executable, A + "/pelo.py", "arregla", f"{A}/../npc/{k}.glb"], env=dict(os.environ, PYTHONIOENCODING="utf-8")))
        if "cosas" in ARG:
            i = idn("creature/boar/boar.m2"); print("jabalí", i, {q: idn(f"creature/boar/{q}.blp") for q in ("boarskin", "boarskinbrown", "boarskinblack", "boarskinyellow", "boarskinivory")}, flush=True)
            for q in ("boarskinbrown", "boarskin", "boarskinyellow"):
                t = idn(f"creature/boar/{q}.blp")
                if t: oye(saca.m2, i, "jabali", (t,)); break
            r = js("const I=require_DBItemModels(); const o={}; for(const i of %s){ try{o[i]=I.getItemDisplay(i,2,0,0)}catch(e){o[i]=String(e)} } return o" % json.dumps(list(ARMAS.values())), 60)
            for n, i in ARMAS.items():
                d = r[str(i)]; oye(lambda n: saca.m2(d["models"][0], n, d["textures"][:1]), n) if isinstance(d, dict) and d.get("models") else print(n, "sin modelo", d, flush=True)
        if "sonidos" in ARG:
            for e, D in (("ogg", SON), ("mp3", MUS)):
                for n, p in D.items(): i = idn(f"sound/{p}.{e}"); oye(saca.son, i, f"{n}.{e}") if i else print("no está", p, flush=True)
        if any(re.fullmatch(r"\d+_\d+", x) for x in ARG):     # una casilla por turno: python exp/exporta.py 40_33
            for c in [x for x in ARG if re.fullmatch(r"\d+_\d+", x)]: oye(terreno, c)
    finally: puente.cerrar()
