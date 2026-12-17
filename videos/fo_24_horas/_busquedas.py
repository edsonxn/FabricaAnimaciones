# Genera busquedas.json: una lista de búsquedas (respaldos en orden) por beat. Gameplay puro (§R71): «no commentary».
# Cada beat muestra lo que NOMBRA su frase (§R69), del juego correcto.
import json, os
NV, F3, F4, F76, F1, F2 = "Fallout New Vegas", "Fallout 3", "Fallout 4", "Fallout 76", "Fallout 1", "Fallout 2"
HH = f"{NV} Honest Hearts"
nc = " no commentary"

# beat -> búsquedas (la primera manda; las demás son respaldo)
B = {}
def rango(a, b, qs):
    for i in range(a, b + 1):
        B[i] = qs[(i - a) % len(qs)] if isinstance(qs[0], list) else qs

# gancho: Randall Clark (Utah → Zion), los destellos
B[1] = [f"Zion Canyon {HH}{nc}", f"Zion National Park {HH}"]
B[2] = [f"Randall Clark Survivalist cave {HH}{nc}", f"Survivalist Randall Clark {HH}"]
B[3] = [f"Zion Canyon road {HH}{nc}", f"Zion Canyon {HH}"]
B[4] = [f"Fallen Rock Cave {HH}{nc}", f"Survivalist cave {HH}"]
B[5] = [f"Zion Canyon overlook {HH}{nc}", f"Zion Canyon {HH}"]
B[6] = [f"Fallen Rock Cave Survivalist terminal {HH}", f"Fallen Rock Cave {HH}{nc}"]
B[7] = [f"Survivalist terminal logs {HH}", f"Fallen Rock Cave {HH}{nc}"]
# cap. 1 minuto cero: The Switchboard (terminal DEFCON)
rango(8, 13, [[f"The Switchboard {F4}{nc}", f"The Switchboard {F4}"],
              [f"The Switchboard terminal {F4}", f"Switchboard DEFCON terminal {F4}"],
              [f"The Switchboard Brotherhood holotape {F4}", f"The Switchboard {F4}{nc}"]])
B[14] = [f"Black Mountain {NV}{nc}", f"Black Mountain radio station {NV}"]
# Black Mountain: los registros
rango(15, 17, [[f"Black Mountain terminal {NV}", f"Black Mountain {NV}{nc}"],
               [f"Black Mountain {NV}{nc}", f"Black Mountain satellite array {NV}"]])
B[17] = [f"Black Mountain radiation {NV}{nc}", f"Black Mountain {NV}"]
B[18] = [f"Nellis Air Force Base {NV}{nc}", f"Nellis Air Force Base Boomers {NV}"]
B[19] = [f"Clark Field {NV}{nc}", f"Clark Field golden geckos {NV}"]
B[20] = [f"New Vegas Strip {NV}{nc}", f"The Strip {NV}{nc}"]
B[21] = [f"Lucky 38 {NV}{nc}", f"The Strip {NV}"]
B[22] = [f"{NV} Mojave Wasteland walk Radio New Vegas{nc}", f"{NV} Mojave Wasteland{nc}"]
B[23] = [f"The Strip night {NV}{nc}", f"New Vegas Strip {NV}"]
B[24] = [f"{F4} prewar bombs drop Sanctuary Hills{nc}", f"{F4} opening nuclear explosion{nc}"]
# cap. 2 la primera hora en la capital
B[25] = [f"{F3} Washington DC ruins{nc}", f"{F3} Capital Wasteland{nc}"]
B[26] = [f"Carol Underworld {F3}", f"Carol's Place Underworld {F3}{nc}"]
B[27] = [f"Underworld Museum of History {F3}{nc}", f"Carol Underworld {F3}"]
B[28] = [f"{F3} nuclear shadow wall", f"{F3} Washington DC ruins{nc}"]
B[29] = [f"Fort Bannister {F3}{nc}", f"Fort Bannister {F3}"]
B[30] = [f"Germantown Police HQ {F3}{nc}", f"Germantown police headquarters {F3}"]
B[31] = [f"Germantown Police HQ terminal {F3}", f"Germantown Police HQ {F3}{nc}"]
rango(32, 34, [[f"Lamplight Caverns {F3}{nc}", f"Lamplight Caverns {F3}"],
               [f"Lamplight Caverns entrance {F3}", f"Lamplight Caverns {F3}{nc}"],
               [f"Lamplight Caverns gift shop {F3}", f"Lamplight Caverns {F3}"]])
B[35] = [f"Point Lookout {F3}{nc}", f"Point Lookout DLC gameplay"]
B[36] = [f"Pilot's Landing Point Lookout {F3}", f"Point Lookout black box pilot"]
B[37] = [f"Pilot's Landing parachute Point Lookout", f"Point Lookout {F3}{nc}"]
# cap. 3 la primera semana en Boston
B[38] = [f"{F4} Boston downtown{nc}", f"{F4} Commonwealth{nc}"]
B[39] = [f"Mahkra Fishpacking {F4}{nc}", f"Mahkra Fishpacking {F4}"]
B[40] = [f"Mahkra Fishpacking terminal {F4}", f"Mahkra Fishpacking {F4}{nc}"]
B[41] = [f"Diamond City Fenway Park {F4}{nc}", f"Diamond City {F4}"]
B[42] = [f"Skylanes Flight 1665 {F4}{nc}", f"Skylanes Flight 1665 {F4}"]
B[43] = [f"Skylanes Flight 1665 black box {F4}", f"Skylanes Flight 1665 {F4}{nc}"]
B[44] = [f"Museum of Freedom roof vertibird {F4}{nc}", f"Museum of Freedom power armor {F4}"]
B[45] = [f"Concord first power armor vertibird {F4}", f"Museum of Freedom roof {F4}{nc}"]
B[46] = [f"Museum of Freedom Concord {F4}{nc}", f"Concord {F4}{nc}"]
B[47] = [f"Cabot House {F4}{nc}", f"Cabot House {F4}"]
B[48] = [f"Emogene Cabot {F4}", f"Cabot House {F4}{nc}"]
B[49] = [f"Boylston Club {F4}{nc}", f"Boylston Club {F4}"]
B[50] = [f"Boylston Club toast holotape {F4}", f"Boylston Club {F4}{nc}"]
B[51] = [f"Kiddie Kingdom Nuka World{nc}", f"Kiddie Kingdom {F4} Nuka World"]
B[52] = [f"Kiddie Kingdom tunnels Nuka World", f"Kiddie Kingdom Nuka World{nc}"]
B[53] = [f"{F4} Commonwealth walk Diamond City Radio{nc}", f"{F4} wasteland{nc}"]
B[54] = [f"Boylston Club {F4}", f"{F4} Boston downtown{nc}"]
# cap. 4 el búnker del Whitespring
B[55] = [f"Whitespring Resort {F76}{nc}", f"Whitespring {F76}"]
B[56] = [f"Whitespring bunker {F76}{nc}", f"Whitespring bunker {F76}"]
B[57] = [f"Whitespring bunker Enclave {F76}{nc}", f"Whitespring bunker {F76}"]
B[58] = [f"Enclave bunker MODUS {F76}", f"Whitespring bunker Enclave {F76}"]
B[59] = [f"Raven Rock {F3}{nc}", f"Whitespring bunker {F76}{nc}"]
B[60] = [f"{F2} Enclave oil rig{nc}", f"Whitespring bunker {F76}"]
B[61] = [f"Thomas Eckhart {F76}", f"Whitespring bunker Eckhart {F76}"]
B[62] = [f"Whitespring Resort hotel {F76}{nc}", f"Whitespring Resort {F76}"]
B[63] = [f"Whitespring Resort robots {F76}{nc}", f"Whitespring Mister Handy {F76}"]
B[64] = [f"Whitespring Resort {F76}{nc}", f"Whitespring Resort robots {F76}"]
B[65] = [f"Legion assassins hit squad {NV}{nc}", f"Caesar's Legion assassins {NV}"]
B[66] = [f"Whitespring bunker {F76}{nc}", f"Whitespring bunker Enclave {F76}"]
B[67] = [f"Whitespring bunker Enclave {F76}", f"Enclave bunker {F76}{nc}"]
# cap. 5 el éxodo de Maxson (Mariposa = Fallout 1)
rango(68, 73, [[f"Mariposa Military Base {F1}{nc}", f"Mariposa Military Base {F1}"],
               [f"Mariposa Military Base {F1} gameplay", f"Mariposa {F1}"],
               [f"Captain Maxson diary Citadel {F3}", f"Mariposa Military Base {F1}"]])
B[71] = [f"{F1} power armor Mariposa", f"Mariposa Military Base {F1}{nc}"]
B[74] = [f"Lost Hills Brotherhood of Steel bunker {F1}{nc}", f"Lost Hills {F1}"]
B[75] = [f"Lost Hills Brotherhood of Steel {F1}", f"{F4} Brotherhood of Steel Prydwen{nc}"]
B[76] = [f"The Glow West Tek {F1}{nc}", f"The Glow {F1}"]
B[77] = [f"The Glow {F1}{nc}", f"The Glow West Tek {F1}"]
B[78] = [f"Prydwen {F4}{nc}", f"Prydwen arrival {F4}"]
B[79] = [f"Prydwen airship {F4}{nc}", f"Prydwen {F4}"]
B[80] = [f"{F4} Brotherhood of Steel Prydwen{nc}", f"Prydwen {F4}"]
B[81] = [f"Lost Hills bunker {F1}{nc}", f"Zion Canyon {HH}{nc}"]
# cap. 6 la cueva de Zion
B[82] = [f"Zion Canyon {HH}{nc}", f"Zion National Park {HH}"]
B[83] = [f"Fallen Rock Cave {HH}{nc}", f"Survivalist cave {HH}"]
B[84] = [f"Zion Canyon {HH} gameplay", f"Zion Canyon {HH}{nc}"]
B[85] = [f"Fallen Rock Cave {HH}", f"Survivalist cave {HH}{nc}"]
B[86] = [f"Fallen Rock Cave Survivalist terminal {HH}", f"Fallen Rock Cave {HH}{nc}"]
B[87] = [f"Fallen Rock Cave inside {HH}{nc}", f"Survivalist cave {HH}"]
B[88] = [f"Fallen Rock Cave entrance {HH}", f"Fallen Rock Cave {HH}{nc}"]
B[89] = [f"Dead Horses tribe {HH}{nc}", f"Dead Horses {HH}"]
B[90] = [f"Dead Horses camp {HH}", f"Dead Horses {HH}{nc}"]
B[91] = [f"Zion Canyon {HH}{nc}", f"Fallen Rock Cave {HH}"]
B[92] = [f"Dead Horses {HH}{nc}", f"Zion Canyon {HH}"]
# cap. 7 Vault-Tec University (refugio de simulación)
rango(93, 99, [[f"Vault-Tec University {F76}{nc}", f"Vault-Tec University {F76}"],
               [f"Vault-Tec University simulation vault {F76}", f"Vault-Tec University {F76}{nc}"],
               [f"Vault-Tec University overseer office {F76}", f"Vault-Tec University {F76}"]])
# cap. 8 el rancho Hidalgo: Raul
B[100] = [f"Raul Tejada {NV}{nc}", f"Raul Tejada companion {NV}"]
B[101] = [f"Raul Tejada backstory {NV}", f"Raul Tejada {NV}{nc}"]
B[102] = [f"Old School Ghoul Raul {NV}", f"Raul Tejada {NV}"]
B[103] = [f"Raul Tejada {NV}", f"Raul Tejada companion {NV}{nc}"]
B[104] = [f"Raul Tejada vaquero outfit {NV}", f"Raul Tejada {NV}{nc}"]
B[105] = [f"Goodsprings sunset {NV}{nc}", f"{NV} Mojave Wasteland walk{nc}"]
B[106] = [f"{NV} Mojave Wasteland walk Radio New Vegas{nc}", f"Novac {NV}{nc}"]
B[107] = [f"Raul Black Mountain rescue {NV}", f"Raul Tejada {NV}{nc}"]
B[108] = [f"Raul Tejada repair {NV}", f"Raul Tejada {NV}{nc}"]
# cap. 9 los niños de Lamplight
B[109] = [f"Lamplight Caverns {F3}{nc}", f"Lamplight Caverns {F3}"]
B[110] = [f"Little Lamplight {F3}{nc}", f"Little Lamplight {F3}"]
B[111] = [f"Little Lamplight {F3}", f"Lamplight Caverns {F3}{nc}"]
B[112] = [f"Little Lamplight kids {F3}{nc}", f"Little Lamplight {F3}"]
B[113] = [f"Little Lamplight Great Caverns {F3}", f"Little Lamplight {F3}{nc}"]
B[114] = [f"Vault 87 door Little Lamplight {F3}", f"Vault 87 {F3}{nc}"]
B[115] = [f"Vault 87 {F3}{nc}", f"Great Caverns Vault 87 door {F3}"]
# cap. 10 los gemelos de Reeb
B[116] = [f"Reeb Marina {F4}{nc}", f"Reeb Marina {F4}"]
B[117] = [f"Reeb Marina boat {F4}", f"Reeb Marina {F4}{nc}"]
B[118] = [f"Reeb Marina {F4}", f"Reeb Marina twins {F4}"]
B[119] = [f"Reeb Marina protectron {F4}", f"Reeb Marina {F4}{nc}"]
B[120] = [f"Reeb Marina terminal {F4}", f"Reeb Marina {F4}"]
B[121] = [f"Reeb Marina twins Eugene Malcolm {F4}", f"Reeb Marina {F4}{nc}"]
B[122] = [f"Reeb Marina {F4}{nc}", f"Reeb Marina skeletons {F4}"]
# cap. 11 Navidad bajo tierra
B[123] = [f"Vault 111 {F4}{nc}", f"Vault 111 {F4}"]
B[124] = [f"Vault 111 cafeteria {F4}", f"Vault 111 {F4}{nc}"]
B[125] = [f"Vault 111 overseer office {F4}", f"Vault 111 {F4}{nc}"]
B[126] = [f"Sanctuary Hills settlement build {F4}{nc}", f"Sanctuary Hills {F4}"]
B[127] = [f"Red Rocket truck stop settlement {F4}", f"Sanctuary Hills {F4}{nc}"]
B[128] = [f"Vault-Tec Headquarters {F3}{nc}", f"{F4} vault interior{nc}"]
B[129] = [f"Vault-Tec Headquarters terminal {F3}", f"{F3} vault{nc}"]
B[130] = [f"{F4} vault interior{nc}", f"Vault-Tec Headquarters {F3}"]
B[131] = [f"Whitespring Resort {F76}{nc}", f"Whitespring Resort {F76}"]
B[132] = [f"Whitespring Resort robots {F76}", f"Whitespring Resort {F76}{nc}"]
B[133] = [f"Whitespring shopping mall vendors {F76}", f"Whitespring Resort {F76}{nc}"]
B[134] = [f"{F4} water purifier purified water{nc}", f"{F4} purified water settlement"]
B[135] = [f"Whitespring Resort {F76}", f"{F4} purified water{nc}"]
B[136] = [f"Whitespring bunker Enclave {F76}{nc}", f"Thomas Eckhart {F76}"]
B[137] = [f"{F76} nuclear silo launch{nc}", f"{F76} nuke launch Whitespring"]
B[138] = [f"{F76} nuke launch{nc}", f"{F76} missile silo{nc}"]
# cap. 12 año nuevo, monstruos nuevos
B[139] = [f"{F76} Savage Divide snow{nc}", f"{F76} winter snow Appalachia"]
B[140] = [f"West Tek {F76}{nc}", f"West Tek research center {F76}"]
B[141] = [f"West Tek research center {F76}", f"West Tek {F76}{nc}"]
B[142] = [f"Snallygaster {F76}{nc}", f"Snallygaster {F76}"]
B[143] = [f"Little Lamplight {F3}{nc}", f"Little Lamplight MacCready {F3}"]
B[144] = [f"Little Lamplight MacCready mayor {F3}", f"Little Lamplight {F3}{nc}"]
B[145] = [f"Whitespring bunker Enclave {F76}", f"Little Lamplight {F3}{nc}"]
# suscripción (tarjeta MG; clip atmosférico)
B[146] = [f"{NV} Mojave Wasteland walk Radio New Vegas{nc}", f"{NV} Mojave Wasteland{nc}"]
B[147] = [f"{F3} Capital Wasteland Galaxy News Radio walk{nc}", f"{F3} Capital Wasteland{nc}"]
B[148] = [f"Zion Canyon {HH}{nc}", f"Fallen Rock Cave {HH}"]
# cierre: Randall sale de la cueva
B[149] = [f"Fallen Rock Cave {HH}{nc}", f"Survivalist cave {HH}"]
B[150] = [f"Survivalist terminal logs {HH}", f"Fallen Rock Cave {HH}{nc}"]
B[151] = [f"Fallen Rock Cave inside {HH}", f"Fallen Rock Cave {HH}{nc}"]
B[152] = [f"Zion Canyon {HH}{nc}", f"Zion Canyon {HH} gameplay"]
B[153] = [f"Fallen Rock Cave entrance {HH}{nc}", f"Zion Canyon {HH}"]
B[154] = [f"Zion Canyon Virgin River {HH}", f"Fallen Rock Cave {HH}{nc}"]
B[155] = [f"Fallen Rock Cave exit {HH}", f"Zion Canyon {HH}{nc}"]
B[156] = [f"Little Lamplight {F3}{nc}", f"Zion Canyon {HH}{nc}"]
B[157] = [f"Whitespring Resort {F76}{nc}", f"Lost Hills Brotherhood of Steel {F1}"]
B[158] = [f"Vault 87 door Little Lamplight {F3}", f"Vault 87 {F3}{nc}"]
B[159] = [f"{F4} Commonwealth walk{nc}", f"{F4} wasteland{nc}"]   # promo Tamriel = tarjeta MG; el clip sigue siendo Fallout
B[160] = [f"{NV} Mojave Wasteland sunset{nc}", f"{NV} wasteland walk{nc}"]
B[161] = [f"The Strip night {NV}{nc}", f"New Vegas Strip{nc}"]

# §R71: la búsqueda principal siempre con «no commentary»
out = {f"scene-{i:03d}": [B[i][0] if B[i][0].endswith(nc) else B[i][0] + nc] + B[i][1:] for i in range(1, 162)}
assert all(out.values()), [k for k, v in out.items() if not v]
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "busquedas.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out))
