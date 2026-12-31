import sys; sys.path.insert(0,'C:/FabricaAnimaciones/nucleo/atlas3d/wowexport')
from puente import js
print(js("""const L=require_DBCreatureList().get_all_creatures();const v=[...L.values()];const o={};for(const x of v){if(/gr[iy](ph|f)/i.test(x.name||'')){(o[x.displayID]=o[x.displayID]||[]).push(x.name)}}
return [v.length,v[0]&&v[0].name,Object.entries(o).map(([k,w])=>[+k,[...new Set(w)].slice(0,3).join('|'),w.length]).sort((a,b)=>b[2]-a[2]).slice(0,40)]""",100))
