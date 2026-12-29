# -*- coding: utf-8 -*-
"""Escribe busquedas.json de cod_prohibidos (29-dic-2026).
A diferencia de las plantillas, los clips van por FRASE (R69): F[(escena, n.º de frase)] = [«ID@s», …]; cada beat toma la frase que
más tiempo ocupa en él y gasta sus fuentes en orden. «post» = beats del hueco donde suena el audio original. Segundos ubicados a ojo en las
tiras `_sb/` (_tiras.py). SIN esvásticas, caras de creador ni tarjetas."""
import json
import os
AQUI = os.path.dirname(os.path.abspath(__file__))

F = {
 ("intro", 0): ["1etyamgN-60@537.5"],
 ("intro_b", 0): ["4eAIurG2s70@293", "k-njFRK56K4@698", "FYF03XFb0YE@484"], ("intro_b", 1): ["1etyamgN-60@570.5", "4eAIurG2s70@302"],
 ("p20", 0): ["4eAIurG2s70@303"], ("p20", 1): ["JwlEcKQMC3E@296", "jjL8RgwlP0o@249", "4eAIurG2s70@305"], ("p20", 2): ["4eAIurG2s70@308.5", "CUfHxi4ULcY@427"],
 ("p20", 3): ["4eAIurG2s70@311"], ("p20", 4): ["JwlEcKQMC3E@288", "4eAIurG2s70@315"],
 ("p19", 0): ["1etyamgN-60@211"], ("p19", 1): ["1etyamgN-60@212", "1etyamgN-60@223.5", "1etyamgN-60@246"], ("p19", 2): ["1etyamgN-60@252", "Tw4FRhHQTEc@40"],
 ("p19", 3): ["1etyamgN-60@260", "1etyamgN-60@256"], ("p19", 4): ["1etyamgN-60@200", "Tw4FRhHQTEc@209"],
 ("p18", 0): ["UvoUS-RnLIE@1424"], ("p18", 1): ["1Gvn9DCw0rU@688", "UvoUS-RnLIE@1431", "1etyamgN-60@680"], ("p18", 2): ["UvoUS-RnLIE@1588", "UvoUS-RnLIE@1604"],
 ("p18", 3): ["1Gvn9DCw0rU@857"], ("p18", 4): ["UvoUS-RnLIE@1440", "1etyamgN-60@697"],
 ("p17", 0): ["wsN1Lni8wcY@749"], ("p17", 1): ["OMMXZEH6cJ0@482", "vmO_5GuBqs0@536", "OMMXZEH6cJ0@596"], ("p17", 2): ["4eAIurG2s70@293", "wsN1Lni8wcY@741", "wsN1Lni8wcY@119"],
 ("p17", 3): ["wsN1Lni8wcY@656", "wsN1Lni8wcY@679"], ("p17", 4): ["AdZQDB83WZg@907", "4eAIurG2s70@286"],
 ("p16", 0): ["2jxK_4P8_hM@462"], ("p16", 1): ["xwd_kcsdfhM@2421", "2jxK_4P8_hM@476"], ("p16", 2): ["2jxK_4P8_hM@480", "2jxK_4P8_hM@493"],
 ("p16", 3): ["2jxK_4P8_hM@535", "xwd_kcsdfhM@2526", "xwd_kcsdfhM@2501"], ("p16", 4): ["2jxK_4P8_hM@504"],
 ("p15", 0): ["DM6ME83c7To@934"], ("p15", 1): ["Tw4FRhHQTEc@249", "Tw4FRhHQTEc@298"], ("p15", 2): ["y5eAPhloMtc@486", "DM6ME83c7To@950"],
 ("p15", 3): ["y5eAPhloMtc@494", "DM6ME83c7To@925"], ("p15", 4): ["Tw4FRhHQTEc@1153", "y5eAPhloMtc@476"],
 ("p14", 0): ["2jxK_4P8_hM@769"], ("p14", 1): ["Qi7u0kXqIV8@637", "2jxK_4P8_hM@762", "2jxK_4P8_hM@788"], ("p14", 2): ["2jxK_4P8_hM@776", "2jxK_4P8_hM@781"],
 ("p14", 3): ["Qi7u0kXqIV8@1135", "Qi7u0kXqIV8@846", "Qi7u0kXqIV8@1344", "Qi7u0kXqIV8@3116"],
 ("p13", 0): ["kOFRToqe0hU@434"], ("p13", 1): ["kOFRToqe0hU@447", "kOFRToqe0hU@474"], ("p13", 2): ["kOFRToqe0hU@499", "dYx9DOm7McQ@190", "kOFRToqe0hU@488"],
 ("p13", 3): ["ohdyNbdzIpI@286", "kOFRToqe0hU@478"], ("p13", 4): ["ohdyNbdzIpI@178", "ohdyNbdzIpI@424", "ohdyNbdzIpI@602"],
 ("p12", 0): ["Y3pURqEtYHY@497"], ("p12", 1): ["Y3pURqEtYHY@875", "kOFRToqe0hU@799", "kOFRToqe0hU@807"], ("p12", 2): ["kOFRToqe0hU@974", "kOFRToqe0hU@937"],
 ("p12", 3): ["Tw4FRhHQTEc@1412", "Tw4FRhHQTEc@249"], ("p12", "post"): ["Tw4FRhHQTEc@1290", "Tw4FRhHQTEc@298"],
 ("p12b", 0): ["Y3pURqEtYHY@1373"], ("p12b", 1): ["kOFRToqe0hU@936", "kOFRToqe0hU@968"],
 ("p11", 0): ["FYF03XFb0YE@439"], ("p11", 1): ["FYF03XFb0YE@444", "FYF03XFb0YE@477", "FYF03XFb0YE@486"], ("p11", 2): ["2jxK_4P8_hM@80", "2jxK_4P8_hM@92", "2jxK_4P8_hM@110"],
 ("p11", 3): ["7eGsKqV-93A@188", "FYF03XFb0YE@489"], ("p11", 4): ["7eGsKqV-93A@1160", "7eGsKqV-93A@1794", "7eGsKqV-93A@962"],
 ("meta1", 0): ["1AvwVoWRYXQ@1372", "GkkT4XMF7Uw@2071", "qVlyyduz5yY@1698"], ("meta1", 1): ["Y3pURqEtYHY@2188", "7eGsKqV-93A@2132"], ("meta1", 2): ["uFEoYtnca4o@2318"],
 ("p10", 0): ["QWYtlV9HQKI@1343"], ("p10", 1): ["QWYtlV9HQKI@60", "n7WGmtJhLNU@753", "n7WGmtJhLNU@773"], ("p10", 2): ["QWYtlV9HQKI@896", "n7WGmtJhLNU@2030", "n7WGmtJhLNU@2050"],
 ("p10", 3): ["n7WGmtJhLNU@2056"], ("p10", 4): ["QWYtlV9HQKI@1413", "n7WGmtJhLNU@2077"],
 ("p09", 0): ["BCkTg1seBxs@150"], ("p09", 1): ["BCkTg1seBxs@229", "y5eAPhloMtc@595.5"], ("p09", 2): ["y5eAPhloMtc@601", "QbKMAfJMzgc@790", "QbKMAfJMzgc@808"],
 ("p09", 3): ["OMMXZEH6cJ0@1396", "OMMXZEH6cJ0@1404"], ("p09", 4): ["BCkTg1seBxs@708", "QbKMAfJMzgc@672", "BCkTg1seBxs@1655"],
 ("p08", 0): ["GkkT4XMF7Uw@119"], ("p08", 1): ["GkkT4XMF7Uw@179", "GkkT4XMF7Uw@2130", "uFld4ZaGubk@1396"], ("p08", 2): ["y5eAPhloMtc@398", "y5eAPhloMtc@405", "y5eAPhloMtc@412"],
 ("p08", 3): ["y5eAPhloMtc@432", "y5eAPhloMtc@444"], ("p08", 4): ["GkkT4XMF7Uw@1274", "uFld4ZaGubk@528"],
 ("p07", 0): ["DnAKsq8Nm1A@11"], ("p07", 1): ["DnAKsq8Nm1A@0", "r6s62vROs9Q@912"], ("p07", 2): ["QdAotPRQDB8@556", "r6s62vROs9Q@894"],
 ("p07", 3): ["2jxK_4P8_hM@1104", "r6s62vROs9Q@918", "r6s62vROs9Q@886"], ("p07", 4): ["QdAotPRQDB8@562", "r6s62vROs9Q@906"],
 ("p06", 0): ["y5eAPhloMtc@363"], ("p06", 1): ["uFld4ZaGubk@2129", "y5eAPhloMtc@371"], ("p06", 2): ["fstjzGJcxPo@0", "y5eAPhloMtc@375"],
 ("p06", 3): ["uFld4ZaGubk@2139", "y5eAPhloMtc@379"], ("p06", "post"): ["fstjzGJcxPo@7", "fstjzGJcxPo@11"],
 ("p06b", 0): ["uFld4ZaGubk@2133"], ("p06b", 1): ["uFld4ZaGubk@2145"],
 ("p05", 0): ["oPNREo2rLWc@284"], ("p05", 1): ["mIC4_iUJ5sQ@3", "ECUXVW6PVBU@1433"], ("p05", 2): ["y5eAPhloMtc@1282", "y5eAPhloMtc@1288", "ECUXVW6PVBU@1448"],
 ("p05", 3): ["y5eAPhloMtc@1304", "y5eAPhloMtc@1309"], ("p05", 4): ["oPNREo2rLWc@268", "oPNREo2rLWc@276"],
 ("p04", 0): ["qVlyyduz5yY@814"], ("p04", 1): ["qVlyyduz5yY@1480", "qVlyyduz5yY@2026"], ("p04", 2): ["x0o8YnOeqd0@194", "x0o8YnOeqd0@311", "k-njFRK56K4@694"],
 ("p04", 3): ["qVlyyduz5yY@50", "k-njFRK56K4@674", "k-njFRK56K4@680"], ("p04", 4): ["x0o8YnOeqd0@351", "k-njFRK56K4@708", "qVlyyduz5yY@109"],
 ("p03", 0): ["OMMXZEH6cJ0@830"], ("p03", 1): ["OMMXZEH6cJ0@813.5", "OMMXZEH6cJ0@818"], ("p03", 2): ["OMMXZEH6cJ0@804", "OMMXZEH6cJ0@846", "JwlEcKQMC3E@1121"],
 ("p03", 3): ["OMMXZEH6cJ0@800", "JwlEcKQMC3E@1112"], ("p03", 4): ["ohdyNbdzIpI@700", "ohdyNbdzIpI@20", "OMMXZEH6cJ0@808"],
 ("p02", 0): ["uFEoYtnca4o@547"], ("p02", 1): ["uFEoYtnca4o@1890", "vmO_5GuBqs0@1628"], ("p02", 2): ["vmO_5GuBqs0@1639.5", "vmO_5GuBqs0@1634"],
 ("p02", 3): ["vmO_5GuBqs0@1646"], ("p02", 4): ["uFEoYtnca4o@1403", "uFEoYtnca4o@1711", "vmO_5GuBqs0@1677"],
 ("p01", 0): ["AJT1x_bQXuA@2330"], ("p01", 1): ["1etyamgN-60@524", "AJT1x_bQXuA@2400"], ("p01", 2): ["1etyamgN-60@560", "1etyamgN-60@566", "1etyamgN-60@543"],
 ("p01", 3): ["1etyamgN-60@538"], ("p01", 4): ["1etyamgN-60@532", "1etyamgN-60@551", "1etyamgN-60@571"], ("p01", 5): ["AJT1x_bQXuA@3076", "AJT1x_bQXuA@557", "1etyamgN-60@526"],
 ("cierre", 0): ["wsN1Lni8wcY@126", "AJT1x_bQXuA@4102", "FYF03XFb0YE@495"], ("cierre", 1): ["AJT1x_bQXuA@4356"], ("cierre", "post"): ["AJT1x_bQXuA@4356"],
}


# revisados a ojo en las hojas (29-dic): lo que se ve al empezar cada frase
FIJO = {"scene-151": "AJT1x_bQXuA@4343", "scene-129": "OMMXZEH6cJ0@807.7", "scene-031": "xwd_kcsdfhM@2437.5", "scene-065": "FYF03XFb0YE@483", "scene-149": "4eAIurG2s70@297.3", "scene-043": "2jxK_4P8_hM@781.4", "scene-053": "ohdyNbdzIpI@185.6", "scene-057": "kOFRToqe0hU@976.5", "scene-030": "xwd_kcsdfhM@2430.5", "scene-002": "wsN1Lni8wcY@125.5", "scene-005": "4eAIurG2s70@303.9", "scene-006": "JwlEcKQMC3E@270", "scene-011": "1etyamgN-60@208.5", "scene-024": "OMMXZEH6cJ0@483", "scene-026": "4eAIurG2s70@293.9", "scene-028": "OMMXZEH6cJ0@475", "scene-029": "2jxK_4P8_hM@462.8", "scene-042": "2jxK_4P8_hM@774.6", "scene-055": "kOFRToqe0hU@796.6", "scene-056": "kOFRToqe0hU@803", "scene-062": "kOFRToqe0hU@937.6", "scene-063": "FYF03XFb0YE@441.2", "scene-064": "FYF03XFb0YE@477.3", "scene-068": "7eGsKqV-93A@184", "scene-079": "n7WGmtJhLNU@2079.3", "scene-082": "n7WGmtJhLNU@2068", "scene-092": "y5eAPhloMtc@392.5", "scene-093": "y5eAPhloMtc@399.3", "scene-094": "y5eAPhloMtc@413", "scene-095": "y5eAPhloMtc@441.5", "scene-103": "y5eAPhloMtc@365", "scene-106": "y5eAPhloMtc@369", "scene-107": "y5eAPhloMtc@375", "scene-109": "fstjzGJcxPo@26", "scene-123": "k-njFRK56K4@682", "scene-125": "k-njFRK56K4@690", "scene-127": "OMMXZEH6cJ0@815.5", "scene-128": "OMMXZEH6cJ0@828", "scene-142": "1etyamgN-60@572.4", "scene-143": "1etyamgN-60@539.5", "scene-144": "1etyamgN-60@551.3", "scene-146": "1etyamgN-60@546"}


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
    for b in beats:                                 # cada beat sabe su frase (`_beats_frases.py`); la 2.ª parte usa la 2.ª fuente o sigue el mismo plano
        t0, t1 = float(b["t0"]), float(b["t1"])
        k = tuple(b["clave"]); n = b["parte"]
        usos[k] = n + 1
        L = F[k]
        if b["id"] in FIJO:
            v, mas = FIJO[b["id"]], 0
        elif n < len(L):
            v, mas = L[n], 0
        else:
            v = L[-1]; ini = next(x for x in beats if tuple(x["clave"]) == k and x["parte"] == len(L) - 1)
            mas = t0 - float(ini["t0"]); falta.append((b["id"], k, n))
        vid, s = v.split("@")
        out[b["id"]] = {"url": "https://youtu.be/" + vid, "desde": round(float(s) + mas, 1)}
        print(f"{b['id']} {t0:7.1f} {t1 - t0:5.1f}s {k[0]:8s}{k[1]!s:5s}{vid}@{float(s) + mas:.0f}  {b['texto'][:70]}")
    json.dump(out, open(os.path.join(AQUI, "busquedas.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(out), "beats; repiten fuente:", falta)
    print("frases sin beat propio:", [k for k in F if k not in usos])


if __name__ == "__main__":
    main()
