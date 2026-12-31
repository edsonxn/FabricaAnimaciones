# -*- coding: utf-8 -*-
"""Le pasa a un personaje las animaciones que le faltan desde otro con el MISMO esqueleto (mismos 216 huesos): python injerta.py → edwin y olmo reciben de nuevo.glb. Solo agrega; no toca lo que ya traen."""
import json, os, struct, sys
import modelos as M
A = os.path.dirname(os.path.abspath(__file__)); TAM = {5120: 1, 5121: 1, 5122: 2, 5123: 2, 5125: 4, 5126: 4}; NC = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4, MAT4=16)
def injerta(dst, src, quiero):
    f = f"{A}/npc/{dst}.glb"; j, b = M.leer(f); q, c = M.leer(f"{A}/npc/{src}.glb"); b = bytearray(b); tiene = {a["name"].split(" (")[0] for a in j["animations"]}; nodo = {}
    for i, n in enumerate(j["nodes"]): nodo.setdefault(n.get("name"), i)
    assert [j["nodes"][x]["name"] for x in j["skins"][0]["joints"]] == [q["nodes"][x]["name"] for x in q["skins"][0]["joints"]], "esqueletos distintos"
    ac = {}
    def pasa(i):
        if i in ac: return ac[i]
        a = dict(q["accessors"][i]); v = q["bufferViews"][a["bufferView"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0); n = a["count"] * NC[a["type"]] * TAM[a["componentType"]]
        while len(b) % 4: b.append(0)
        j["bufferViews"].append(dict(buffer=0, byteOffset=len(b), byteLength=n)); b.extend(c[o:o + n]); a["bufferView"] = len(j["bufferViews"]) - 1; a.pop("byteOffset", 0); j["accessors"].append(a); ac[i] = len(j["accessors"]) - 1; return ac[i]
    van = [a for a in q["animations"] if a["name"].split(" (")[0] in quiero and a["name"].split(" (")[0] not in tiene]
    for a in van: j["animations"].append(dict(name=a["name"], samplers=[dict(s, input=pasa(s["input"]), output=pasa(s["output"])) for s in a["samplers"]], channels=[dict(sampler=k["sampler"], target=dict(node=nodo[q["nodes"][k["target"]["node"]]["name"]], path=k["target"]["path"])) for k in a["channels"] if q["nodes"][k["target"]["node"]]["name"] in nodo]))
    while len(b) % 4: b.append(0)
    j["buffers"][0]["byteLength"] = len(b); t = json.dumps(j, separators=(",", ":")).encode(); t += b" " * (-len(t) % 4)
    with open(f + ".tmp", "wb") as w: w.write(struct.pack("<4sII", b"glTF", 2, 28 + len(t) + len(b)) + struct.pack("<I4s", len(t), b"JSON") + t + struct.pack("<I4s", len(b), b"BIN\0") + b)
    os.replace(f + ".tmp", f); print(dst, "+", len(van), "animaciones", round(os.path.getsize(f) / 1e6, 1), "MB")
if __name__ == "__main__":
    injerta("edwin", "nuevo", ("WAHammerLoop", "StealthWalk", "StealthStand", "EmoteBeg", "JumpStart", "Jump", "JumpEnd", "WALean01", "EmoteReadLoop", "EmoteReadStart", "EmoteReadEnd", "SitChairLow", "EmoteWave", "EmoteShout"))
    injerta("olmo", "nuevo", ("EmoteTalk", "EmoteTalkSubdued", "EmoteTalkQuestion", "EmoteTalkExclamation", "EmotePoint", "EmoteLaugh", "EmoteYes", "EmoteNo", "Parry1H", "Dodge", "KneelLoop", "EmoteUseStanding", "EmoteShout", "Cower"))
