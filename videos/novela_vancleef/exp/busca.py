import sys, os, json; sys.path.insert(0, "nucleo/atlas3d/wowexport"); sys.stdout.reconfigure(encoding="utf-8")
from puente import js
for x in js("""const DL=require_DBCreatureList(); await DL.initialize_creature_list(); const re=new RegExp(%s,'i'); const o=[]; for(const c of DL.get_all_creatures().values()) if(re.test(c.name)) o.push([c.id,c.name,c.displayID,c.always_items]); return o.slice(0,60)""" % json.dumps(sys.argv[1])): print(x)
for x in js("""const re=new RegExp(%s,'i'); const L=require_listfile(); return (await L.getFilenamesByExtension(['.m2','.wmo'])).filter(x=>re.test(x)).slice(0,60)""" % json.dumps(sys.argv[2])) if len(sys.argv) > 2 else []: print(x)
