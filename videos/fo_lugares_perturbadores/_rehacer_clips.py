# 15-dic: rehace los 77 clips rechazados en la revisión de medios_01..11 (§R69/§R71), uno a uno (fuentes.json no aguanta escrituras paralelas), cada uno con su búsqueda.
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

V = "fo_lugares_perturbadores"
R = """007|Bitter Springs refugee camp no commentary
008|Bitter Springs NCR tents
010|Bitter Springs graves Khan helmet
011|Bitter Springs upside down NCR flag
012|Bitter Springs massacre graves
013|Ranger Station Charlie exterior
015|Ranger Station Charlie dead rangers
016|Ranger Station Charlie shotgun trap
018|Quarry Junction deathclaws no commentary
023|Black Mountain Tabitha nightkin
026|Black Mountain radio antenna
028|Raul Black Mountain shack
029|Jacobstown lodge no commentary
031|Ultra-Luxe casino interior no commentary
032|Ultra-Luxe White Glove masks
035|White Glove Society members
036|Mortimer Beyond the Beef banquet
037|Ultra-Luxe Gourmand restaurant
039|Camp Searchlight entrance no commentary
043|Camp Searchlight radiation ghouls
045|Searchlight fire station no commentary
047|Sierra Madre Villa streets
049|Sierra Madre Villa buildings
051|Villa ghost people Dead Money
054|Dead Money ghost people
064|Hopeville silos Lonesome Road
069|Nipton tire pile burned
071|Nipton dead legionaries
072|Nipton town hall crosses
074|Caesar's Fort red tents
075|Cottonwood Cove raft Fortification Hill
077|Caesar's Fort crucified NCR
079|Fortification Hill bunker securitrons
082|Vera Keyes Sierra Madre
089|Mothership Zeta abductee recordings
090|Mothership Zeta abductees no commentary
097|The Pitt slaves steel mill
098|The Pitt Pittsburgh ruins
102|The Pitt raiders steel yard
106|Tenpenny Tower ghouls moved in
108|Tenpenny Tower basement bodies
109|Point Lookout burned out basement
110|Point Lookout Krivbeknih cave
112|Krivbeknih altar body stimpaks
114|Obadiah Blackhall basement altar
115|Krivbeknih cave totems
116|Andale houses no commentary
121|Old Man Harris Andale
122|Fallout 3 Dogmeat
127|Dunwich Building ghouls
129|Dunwich Building obelisk
130|Dunwich Building no commentary
132|Croup Manor feral ghouls
133|Croup Manor Nahant no commentary
140|Croup Manor basement key
142|Pickman Gallery exterior no commentary
144|Pickman Gallery paintings
146|Pickman Gallery tunnels bodies
147|Pickman Gallery basement
149|Grandchester Mystery Mansion entrance
160|Med-Tek Research basement
162|Med-Tek Research terminal
165|Diamond City Radio Travis
167|Covenant town walls no commentary
178|HalluciGen lobby no commentary
182|HalluciGen gunners gas
185|Institute FEV lab
192|Mechanist's Lair RobCo sales
194|Mechanist's Lair robobrain cells
196|Robobrain extraction terminal
199|Mechanist's Lair robobrains no commentary
200|Dunwich Borers entrance
204|Dunwich Borers quarry ledge
207|Dunwich Building obelisk Krivbeknih
208|Dunwich Borers pit bottom
212|Commonwealth wasteland walk no commentary
213|Andale houses Fallout 3"""


def uno(linea):
    n, q = linea.split("|", 1)
    r = subprocess.run([sys.executable, "fab.py", V, "bajar", str(int(n)), "--rehacer", "--q", q, "-j", "1"],
                       cwd="C:/FabricaAnimaciones", capture_output=True, text=True, encoding="utf-8", errors="replace")
    ult = [l for l in (r.stdout + r.stderr).splitlines() if "scene-" in l or "FALL" in l][-1:] or ["(sin salida)"]
    return f"{n} rc={r.returncode} {ult[0][:180]}"


with ThreadPoolExecutor(1) as ex:
    for res in ex.map(uno, R.splitlines()):
        print(res, flush=True)
