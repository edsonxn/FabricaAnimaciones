# -*- coding: utf-8 -*-
"""Escribe busquedas.json de cod_perturbadores (25-dic-2026).
A diferencia de las plantillas, los clips van por FRASE (R69): F[(escena, n.º de frase)] = [«ID@s», …]; cada beat toma la frase que
más tiempo ocupa en él y gasta sus fuentes en orden. «post» = beats del hueco donde suena el audio original. Segundos ubicados a ojo en las
tiras `_sb/` (_tiras.py). SIN esvásticas, caras de creador ni tarjetas."""
import json
import os
AQUI = os.path.dirname(os.path.abspath(__file__))

F = {
 ("intro", 0): ["DGbCM-at9io@22", "K_IP9uf_tMw@155"], ("intro", "post"): ["DGbCM-at9io@99", "DGbCM-at9io@34"],
 ("intro_b", 0): ["uKBq0XNUL5I@205", "zj_ZN5hNJsw@284", "fcljJU1LU6o@374"], ("intro_b", 1): ["u6OMWWAwxIk@2", "u6OMWWAwxIk@10"],
 ("p20", 0): ["u6OMWWAwxIk@6"], ("p20", 1): ["u6OMWWAwxIk@73", "u6OMWWAwxIk@14"], ("p20", 2): ["u6OMWWAwxIk@138", "u6OMWWAwxIk@92"],
 ("p20", 3): ["Dut2Lvi3Y60@42", "Dut2Lvi3Y60@52"], ("p20", 4): ["T_GZplDzftc@41", "T_GZplDzftc@50"], ("p20", 5): ["T_GZplDzftc@66", "Dut2Lvi3Y60@70"],
 ("p19", 0): ["ZTe8bR6nDlo@236"], ("p19", 1): ["ZTe8bR6nDlo@244", "ZTe8bR6nDlo@10", "c2_TsYNW5gs@497"], ("p19", 2): ["c2_TsYNW5gs@1074", "ZTe8bR6nDlo@60"],
 ("p19", 3): ["c2_TsYNW5gs@1293", "c2_TsYNW5gs@2158"], ("p19", 4): ["c2_TsYNW5gs@1581"],
 ("p18", 0): ["zj_ZN5hNJsw@285"], ("p18", 1): ["zj_ZN5hNJsw@288", "zj_ZN5hNJsw@530"], ("p18", 2): ["zj_ZN5hNJsw@504", "zj_ZN5hNJsw@514"],
 ("p18", 3): ["zj_ZN5hNJsw@433", "zj_ZN5hNJsw@439"], ("p18", 4): ["zj_ZN5hNJsw@474", "zj_ZN5hNJsw@482", "zj_ZN5hNJsw@490"],
 ("p17", 0): ["xKG10grniew@147"], ("p17", 1): ["xKG10grniew@155.5", "xKG10grniew@149"], ("p17", 2): ["xKG10grniew@161.6", "Q7puQLlbCIE@30"],
 ("p17", 3): ["Q7puQLlbCIE@50", "Q7puQLlbCIE@14"], ("p17", 4): ["Q7puQLlbCIE@75", "Q7puQLlbCIE@95"],
 ("p16", 0): ["xKG10grniew@1482"], ("p16", 1): ["xKG10grniew@1483", "fcljJU1LU6o@163"], ("p16", 2): ["fcljJU1LU6o@28", "fcljJU1LU6o@42", "fcljJU1LU6o@143"],
 ("p16", 3): ["fcljJU1LU6o@52", "fcljJU1LU6o@150"],
 ("p15", 0): ["iyXePnVSzRg@30"], ("p15", 1): ["iyXePnVSzRg@60", "iyXePnVSzRg@110", "iyXePnVSzRg@160"], ("p15", 2): ["GkT73ylsTzQ@379", "GkT73ylsTzQ@1984", "GkT73ylsTzQ@1136"],
 ("p15", 3): ["rzS4SLv1Rck@70", "rzS4SLv1Rck@80"], ("p15", 4): ["iyXePnVSzRg@220"],
 ("p14", 0): ["eVR-hyiyMuc@357"], ("p14", 1): ["eVR-hyiyMuc@338", "eVR-hyiyMuc@491", "eVR-hyiyMuc@372"], ("p14", 2): ["PbSY4W1mHGg@55", "PbSY4W1mHGg@14", "GkT73ylsTzQ@1605"],
 ("p14", 3): ["eVR-hyiyMuc@322"],
 ("p13", 0): ["uKBq0XNUL5I@228"], ("p13", 1): ["uKBq0XNUL5I@113", "uKBq0XNUL5I@140", "uKBq0XNUL5I@162"], ("p13", 2): ["uKBq0XNUL5I@206", "uKBq0XNUL5I@283"],
 ("p13", 3): ["P4q-SirIy5M@24", "P4q-SirIy5M@1", "uKBq0XNUL5I@264"], ("p13", 4): ["uKBq0XNUL5I@245", "KomAVd0KPFw@28"], ("p13", 5): ["P4q-SirIy5M@36", "KomAVd0KPFw@37"],
 ("p12", 0): ["ZbDVRGOF13I@27"], ("p12", 1): ["zJq4cAILj3E@935", "ZbDVRGOF13I@34", "fcljJU1LU6o@378"], ("p12", 2): ["fcljJU1LU6o@397", "zJq4cAILj3E@956", "ZbDVRGOF13I@50"],
 ("p12", 3): ["ZbDVRGOF13I@60", "fcljJU1LU6o@371", "zJq4cAILj3E@523"],
 ("p11", 0): ["e4wdm2rO4rQ@77"], ("p11", 1): ["e4wdm2rO4rQ@89", "2VjlHkICIBc@108", "2VjlHkICIBc@116"], ("p11", 2): ["2VjlHkICIBc@135", "e4wdm2rO4rQ@139"],
 ("p11", 3): ["e4wdm2rO4rQ@160", "e4wdm2rO4rQ@172"], ("p11", 4): ["rMAFoqO71Mo@28", "eNb43DhitrI@81", "rMAFoqO71Mo@108", "eNb43DhitrI@24"],
 ("meta1", 0): ["pYrtpmyROzA@438"], ("meta1", 1): ["pYrtpmyROzA@967", "c2_TsYNW5gs@865", "c2_TsYNW5gs@1870"], ("meta1", 2): ["pYrtpmyROzA@2989"],
 ("p10", 0): ["zj_ZN5hNJsw@462"], ("p10", 1): ["liThPUZEWzw@119", "zj_ZN5hNJsw@305"], ("p10", 2): ["zj_ZN5hNJsw@345", "zj_ZN5hNJsw@352", "BpFs15Uy9SI@2655"],
 ("p10", 3): ["liThPUZEWzw@26"], ("p10", 4): ["liThPUZEWzw@108", "liThPUZEWzw@40", "zj_ZN5hNJsw@385"],
 ("p09", 0): ["TfY4NqetG3s@54"], ("p09", 1): ["TfY4NqetG3s@55", "TfY4NqetG3s@12", "TfY4NqetG3s@34"], ("p09", 2): ["S32uIMXM46M@8", "TfY4NqetG3s@40", "pHguGg7YFUA@139"],
 ("p09", 3): ["TfY4NqetG3s@0", "TfY4NqetG3s@58"], ("p09", 4): ["pHguGg7YFUA@2", "TfY4NqetG3s@9"],
 ("p08", 0): ["ZTe8bR6nDlo@100"], ("p08", 1): ["c2_TsYNW5gs@70", "c2_TsYNW5gs@1730", "c2_TsYNW5gs@288"], ("p08", 2): ["Mm28dj40DBw@8", "Mm28dj40DBw@57"],
 ("p08", "post"): ["Mm28dj40DBw@37", "Mm28dj40DBw@71", "Mm28dj40DBw@90"],
 ("p08b", 0): ["c2_TsYNW5gs@2447", "ZTe8bR6nDlo@140", "c2_TsYNW5gs@3023"], ("p08b", 1): ["K1knrlS32cg@379", "K1knrlS32cg@1287", "K1knrlS32cg@2454"],
 ("p07", 0): ["xkLZfo8SkYU@103"], ("p07", 1): ["GkT73ylsTzQ@847", "dcZnxYDhbiE@352", "GkT73ylsTzQ@2462"], ("p07", 2): ["xkLZfo8SkYU@145", "xkLZfo8SkYU@187"],
 ("p07", 3): ["dcZnxYDhbiE@645", "GkT73ylsTzQ@2931"], ("p07", 4): ["xkLZfo8SkYU@216", "dcZnxYDhbiE@208"],
 ("p06", 0): ["Smp11LYpZvA@149"], ("p06", 1): ["P20KkcWnoF8@6.2", "Smp11LYpZvA@298", "Smp11LYpZvA@477"], ("p06", "post"): ["P20KkcWnoF8@14", "Smp11LYpZvA@626", "P20KkcWnoF8@112"],
 ("p06b", 0): ["Smp11LYpZvA@775"], ("p06b", 1): ["Smp11LYpZvA@1073", "P20KkcWnoF8@45"],
 ("p05", 0): ["FWw7GwjF0Ow@130"], ("p05", 1): ["FWw7GwjF0Ow@278", "FWw7GwjF0Ow@40", "FWw7GwjF0Ow@326"], ("p05", 2): ["gu7Ou74qbZQ@1100", "gu7Ou74qbZQ@1596", "FWw7GwjF0Ow@160"],
 ("p05", 3): ["meXCXexHWHc@2315", "meXCXexHWHc@1158"], ("p05", 4): ["1Gvn9DCw0rU@259", "1Gvn9DCw0rU@598", "1Gvn9DCw0rU@1894", "1Gvn9DCw0rU@2761"],
 ("p04", 0): ["KvVYULPbXBE@4"], ("p04", 1): ["KvVYULPbXBE@14", "KvVYULPbXBE@28", "HhejT1QNdzw@13", "HhejT1QNdzw@20"], ("p04", 2): ["xKG10grniew@786", "xKG10grniew@846", "xKG10grniew@876", "xKG10grniew@895"],
 ("p04", 3): ["neBYXPlk3uU@4", "xKG10grniew@1040"], ("p04", 4): ["_D7y-86BJ10@60", "KvVYULPbXBE@100", "_D7y-86BJ10@80", "KvVYULPbXBE@51"],
 ("p03", 0): ["2blZbJmQBOo@30"], ("p03", 1): ["Smp11LYpZvA@258", "P20KkcWnoF8@59"], ("p03", 2): ["Smp11LYpZvA@1556", "P20KkcWnoF8@93"],
 ("p03", 3): ["pYrtpmyROzA@169", "pYrtpmyROzA@1754"], ("p03", 4): ["2blZbJmQBOo@27", "2blZbJmQBOo@34"], ("p03", 5): ["2blZbJmQBOo@47", "2blZbJmQBOo@50"],
 ("p02", 0): ["JrFkCPRMU_A@108"], ("p02", 1): ["JrFkCPRMU_A@174", "pyV5NoL-9Io@55", "UX0Tkh6tncg@168"], ("p02", 2): ["UX0Tkh6tncg@282", "pyV5NoL-9Io@69", "UX0Tkh6tncg@306"],
 ("p02", 3): ["UX0Tkh6tncg@316", "UX0Tkh6tncg@188", "UX0Tkh6tncg@326"], ("p02", 4): ["UX0Tkh6tncg@336", "UX0Tkh6tncg@208"], ("p02", 5): ["UX0Tkh6tncg@262"],
 ("p01", 0): ["DGbCM-at9io@20"], ("p01", 1): ["zj_ZN5hNJsw@396", "BpFs15Uy9SI@3432", "zj_ZN5hNJsw@358"], ("p01", 2): ["MhCfImnirY0@2520", "K_IP9uf_tMw@8"],
 ("p01", "post"): ["DGbCM-at9io@84", "DGbCM-at9io@113"],
 ("p01b", 0): ["DGbCM-at9io@133", "DGbCM-at9io@145"], ("p01b", 1): ["K_IP9uf_tMw@157", "MhCfImnirY0@2524", "nX7m47AjzmQ@2324"], ("p01b", 2): ["1FdkPfLqDek@9", "1FdkPfLqDek@17"],
 ("p01b", 3): ["1FdkPfLqDek@22", "1FdkPfLqDek@24"],
 ("cierre", 0): ["uKBq0XNUL5I@240", "iyXePnVSzRg@250"], ("cierre", 1): ["DGbCM-at9io@153"],
}
FIJO = {   # beat → «ID@s» (25-dic, hojas miradas: fuera rótulos, tarjetas, esvásticas y arranques en negro)
 "scene-004": "fcljJU1LU6o@374", "scene-008": "u6OMWWAwxIk@33", "scene-012": "c2_TsYNW5gs@497", "scene-025": "xKG10grniew@1457", "scene-026": "xKG10grniew@1494",
 "scene-028": "WroohTBC9wM@124.5", "scene-042": "ZbDVRGOF13I@25", "scene-043": "ZbDVRGOF13I@35", "scene-046": "e4wdm2rO4rQ@24",
 "scene-104": "DGbCM-at9io@157", "scene-107": "DGbCM-at9io@99.5", "scene-106": "DGbCM-at9io@136", "scene-109": "1FdkPfLqDek@15",
 "scene-049": "rMAFoqO71Mo@124", "scene-056": "liThPUZEWzw@83", "scene-059": "TfY4NqetG3s@46.5",
}


def main():
    beats = json.load(open(os.path.join(AQUI, "beats.json"), encoding="utf-8"))
    tl = json.load(open(os.path.join(AQUI, "timeline.json"), encoding="utf-8"))
    tramos = []
    for i, e in enumerate(tl["escenas"]):
        fr = e["frases"]
        for j, f in enumerate(fr):
            tramos.append((float(f["t0"]), float(f["t1"]), (e["id"], j)))
        sig = tl["escenas"][i + 1]["frases"][0]["t0"] if i + 1 < len(tl["escenas"]) else fr[-1]["t1"] + 1
        if (e["id"], "post") in F:
            tramos.append((float(fr[-1]["t1"]), float(sig), (e["id"], "post")))
    out, usos, falta = {}, {}, []
    for b in beats:
        t0, t1 = float(b["t0"]), float(b["t1"])
        k = max(tramos, key=lambda x: min(t1, x[1]) - max(t0, x[0]))[2]
        n = usos.get(k, 0)
        usos[k] = n + 1
        L = F[k]
        v = FIJO.get(b["id"]) or L[n % len(L)]
        if n >= len(L) and b["id"] not in FIJO:
            falta.append((b["id"], k, n))
        vid, s = v.split("@")
        out[b["id"]] = {"url": "https://youtu.be/" + vid, "desde": float(s) + (4 * (n // len(L)) if b["id"] not in FIJO else 0)}
        print(f"{b['id']} {t0:7.1f}-{t1:6.1f} {k[0]:8s}{k[1]!s:5s}{v}")
    json.dump(out, open(os.path.join(AQUI, "busquedas.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(out), "beats; repiten fuente:", falta)
    print("frases sin beat propio:", [k for k in F if k not in usos])


if __name__ == "__main__":
    main()
