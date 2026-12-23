# -*- coding: utf-8 -*-
"""Criaturas de Retail con su ropa, sus armas y sus animaciones, por el puente propio: python criaturas.py lista.json salida/
lista.json = {clave: [displayID, armas]} (armas = cuántos objetos en la mano debe traer; se busca un PNJ real con ese aspecto y ese número).
Quedan en salida/<clave>.glb, ya adelgazadas a las animaciones de pelea (`ANIMS`)."""
import json, os, subprocess, sys, time
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from puente import js, BASE
sys.stdout.reconfigure(encoding="utf-8")
EXP = BASE + "/export"
ANIMS = ("Stand Run Walk Ready1H Ready2H Ready2HL ReadyUnarmed ReadyBow Attack1H Attack2H Attack2HL AttackUnarmed AttackUnarmedOff AttackOff AttackBow AttackRifle FireBow LoadBow "
         "SpellCastDirected SpellCastOmni ReadySpellDirected ReadySpellOmni ChannelCastDirected ChannelCastOmni Death Dead JumpStart Jump Hover Fly CombatWound StandWound Swim "
         "MonkOffenseReady MonkOffenseAttackUnarmed MonkOffenseAttackUnarmedOff MonkOffenseSpecialUnarmed MonkHealReady MonkHealAttackUnarmed MonkHealChannelDirected MonkSpinningKick").split()


def una(k, disp, armas):
    sal = f"{EXP}/creatures/{k}.glb"
    if not os.path.exists(sal):
        n = js("""const c=require_core();const L=require_DBCreatureList().get_all_creatures();const v=[...L.values()].filter(x=>x.displayID===%d);if(!v.length)return null;
const b=v.sort((a,b)=>Math.abs(a.always_items.length-%d)-Math.abs(b.always_items.length-%d))[0];const id=9000000+b.id,e=%s+' ['+id+']';
L.set(id,{...b,id,name:%s});if(!c.view.listfileCreatures.includes(e))c.view.listfileCreatures.push(e);c.view.creatureViewerAnims=[];c.view.selectionCreatures=[e];return [b.name,b.always_items.length]""" % (disp, armas, armas, json.dumps(k), json.dumps(k)), 60)
        if not n:
            return "ese aspecto no existe"
        for _ in range(60):                                # hasta que la vista previa esté completa (con ropa y armas)
            time.sleep(1)
            if js("const v=require_core().view;return !v.isBusy&&v.creatureViewerAnims.length>0?1:0", 60):
                break
        time.sleep(1)
        js("""const w=ms=>new Promise(r=>setTimeout(r,ms));const c=require_core();for(let i=0;i<60&&c.view.isBusy;i++)await w(500);
const b=[...document.querySelectorAll('input[type=button]')].find(x=>x.offsetParent&&/^Export/.test(x.value))||[...document.querySelectorAll('.ui-menu-button input,.ui-menu-button .button')].find(x=>x.offsetParent);if(!b)throw new Error('sin boton');b.click();return 1""", 60)
        for _ in range(80):
            time.sleep(1.5)
            if os.path.exists(sal) and js("return require_core().view.isBusy", 60) == 0:
                break
        else:
            return "NO SALIO"
    os.makedirs(SAL, exist_ok=True)
    adj = sal + ".adj.json"                               # puntos de anclaje de verdad (armas, hombreras, casco): los lee arenas.py y se los da al motor
    if os.path.exists(adj):
        N = {"Shoulder (R)": "hombroR", "Shoulder (L)": "hombroL", "Main-hand": "manoR", "Off-hand": "manoL", "Shield": "manoL", "Head": "cabeza"}
        json.dump({N[a]: [round(x, 4) for x in q] for a, q in json.load(open(adj)).items() if a in N}, open(f"{SAL}/{k}.adj.json", "w"))
    r = subprocess.run([sys.executable, os.path.join(AQUI, "../adelgazar.py"), sal, f"{SAL}/{k}.glb", *ANIMS], capture_output=True, text=True, encoding="utf-8", errors="replace")
    return ("" if os.path.exists(adj) else "SIN EQUIPO · ") + f"{os.path.getsize(sal) / 1e6:.1f} MB crudo, {os.path.getsize(f'{SAL}/{k}.glb') / 1e6:.1f} MB" if r.returncode == 0 else r.stderr[-300:]


if __name__ == "__main__":
    SAL = sys.argv[2]
    js("""const v=require_core().view;v.config.exportCreatureFormat='GLB';v.config.exportModelFormat='GLB';v.config.modelsExportAnimations=true;v.config.modelsExportSkins=false;require_modules().tab_creatures.setActive();await new Promise(r=>setTimeout(r,3000));return 1""", 60)
    for k, (d, a) in json.load(open(sys.argv[1], encoding="utf-8")).items():
        try:
            print(k, una(k, d, a), flush=True)
        except Exception as x:
            print(k, "ERROR", (x.read().decode("utf-8", "ignore") if hasattr(x, "read") else repr(x))[:300], flush=True)
