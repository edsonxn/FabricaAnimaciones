# Genera busquedas.json: una lista de búsquedas (respaldos en orden) por beat. Gameplay puro (§R71): «no commentary».
import json
NV, F3, F4 = "Fallout New Vegas", "Fallout 3", "Fallout 4"
nc = " no commentary"

# beat -> búsquedas (la primera manda; las demás son respaldo)
B = {
 1: [f"{NV} Mojave Wasteland sunrise{nc}", f"{NV} wasteland walk{nc}"],
 2: [f"Sierra Madre Casino {NV} Dead Money{nc}", "Dead Money Sierra Madre casino gameplay"],
 3: [f"Andale {F3}{nc}", f"Andale {F3} gameplay"],
 4: [f"Covenant {F4}{nc}", f"Covenant SAFE test {F4}"],
 5: [f"The Compound Covenant {F4}{nc}", f"Covenant Human Error {F4}{nc}"],
 6: [f"{F4} terminal hacking{nc}", f"{F3} terminal{nc}"],
}
def rango(a, b, qs):
    for i in range(a, b + 1):
        B[i] = qs[(i - a) % len(qs)] if isinstance(qs[0], list) else qs

# p25 Bitter Springs
rango(7, 12, [[f"Bitter Springs {NV}{nc}", f"Bitter Springs {NV}"],
              [f"Bitter Springs refugee camp {NV}{nc}", f"Bitter Springs {NV}"],
              [f"Bitter Springs massacre graves {NV}", f"Bitter Springs {NV}{nc}"]])
B[10] = [f"Bitter Springs graves {NV}", f"Bitter Springs Khan graves {NV}"]
B[11] = [f"Bitter Springs NCR flag {NV}", f"Bitter Springs {NV}{nc}"]
# p24 Ranger Station Charlie
rango(13, 20, [[f"Ranger Station Charlie {NV}{nc}", f"Ranger Station Charlie {NV}"],
               [f"Ranger Station Charlie massacre {NV}", f"Ranger Station Charlie {NV}"],
               [f"Ranger Station Charlie trap mine {NV}", f"Ranger Station Charlie {NV}{nc}"]])
B[18] = [f"Quarry Junction deathclaws {NV}{nc}", f"Quarry Junction {NV}"]
B[19] = [f"Quarry Junction deathclaw hunting rifle {NV}", f"Quarry Junction {NV}{nc}"]
B[20] = [f"Ranger Station Charlie {NV}{nc}", f"NCR rangers {NV}{nc}"]
B[21] = [f"Black Mountain {NV}{nc}", f"Black Mountain radio {NV}"]
# p23 Black Mountain
rango(22, 31, [[f"Black Mountain {NV}{nc}", f"Black Mountain {NV}"],
               [f"Black Mountain Tabitha {NV}", f"Black Mountain {NV}{nc}"],
               [f"Black Mountain super mutants {NV}{nc}", f"Black Mountain {NV}"]])
B[22] = [f"Black Mountain {NV}{nc}", f"Black Mountain satellite {NV}"]
B[23] = [f"Tabitha Black Mountain {NV}", f"Black Mountain {NV}{nc}"]
B[24] = [f"Marcus Jacobstown {NV}", f"Jacobstown {NV}{nc}"]
B[26] = [f"Black Mountain radio Tabitha {NV}", f"Black Mountain {NV}{nc}"]
B[27] = [f"Raul Tejada Black Mountain {NV}", f"Raul Black Mountain rescue {NV}"]
B[28] = [f"Jacobstown {NV}{nc}", f"Jacobstown {NV}"]
B[29] = [f"Jacobstown nightkin {NV}{nc}", f"Jacobstown {NV}"]
B[31] = [f"Ultra-Luxe casino {NV}{nc}", f"Ultra Luxe {NV}"]
# p22 Ultra-Luxe
rango(32, 39, [[f"Ultra-Luxe casino {NV}{nc}", f"Ultra Luxe {NV}"],
               [f"White Glove Society {NV}", f"Ultra Luxe {NV}{nc}"],
               [f"Beyond the Beef {NV}", f"Ultra Luxe Gourmand {NV}"]])
B[37] = [f"New Vegas Strip{nc}", f"The Strip {NV}{nc}"]
B[39] = [f"Searchlight Camp {NV}{nc}", f"Camp Searchlight {NV}"]
# p21 Camp Searchlight
rango(40, 46, [[f"Camp Searchlight {NV}{nc}", f"Camp Searchlight {NV}"],
               [f"Camp Searchlight ghouls {NV}", f"Camp Searchlight {NV}{nc}"],
               [f"Camp Searchlight fire station {NV}", f"Camp Searchlight {NV}"]])
B[41] = [f"Camp Searchlight radioactive barrels {NV}", f"Camp Searchlight {NV}{nc}"]
B[44] = [f"Camp Searchlight feral ghoul troopers {NV}", f"Camp Searchlight {NV}{nc}"]
B[47] = [f"Villa Dead Money {NV}{nc}", f"Dead Money Villa {NV}"]
# p20 Villa de la Sierra Madre
rango(48, 55, [[f"Dead Money Villa{nc}", f"Villa Sierra Madre Dead Money"],
               [f"Dead Money Cloud{nc}", f"Dead Money red cloud"],
               [f"Dead Money ghost people{nc}", f"Dead Money Ghost People"]])
# p19 Hopeville / Divide
rango(56, 64, [[f"Lonesome Road Hopeville{nc}", f"Hopeville Lonesome Road"],
               [f"Lonesome Road Divide{nc}", f"The Divide Lonesome Road"],
               [f"Lonesome Road marked men{nc}", f"Lonesome Road Divide storm"]])
B[59] = [f"Lonesome Road Hopeville silos{nc}", f"Lonesome Road Hopeville"]
B[60] = [f"Lonesome Road Divide{nc}", f"Lonesome Road ending missile"]
B[62] = [f"Colonel Royez Lonesome Road", f"Lonesome Road Royez"]
B[63] = [f"Gaius Magnus Lonesome Road", f"Lonesome Road Magnus"]
# p18 Nipton
rango(65, 73, [[f"Nipton {NV}{nc}", f"Nipton {NV}"],
               [f"Nipton crosses {NV}", f"Nipton Legion {NV}"],
               [f"Vulpes Inculta Nipton {NV}", f"Nipton {NV}{nc}"]])
B[68] = [f"Nipton town hall {NV}", f"Nipton {NV}{nc}"]
B[69] = [f"Nipton tire pile {NV}", f"Nipton {NV}{nc}"]
B[70] = [f"Boxcars Nipton {NV}", f"Nipton lottery {NV}"]
B[73] = [f"Nipton {NV}{nc}", f"Fortification Hill {NV}"]
# p17 Fortification Hill
rango(74, 80, [[f"Fortification Hill {NV}{nc}", f"Caesar's Fort {NV}"],
               [f"Caesar's Legion camp {NV}{nc}", f"Fortification Hill {NV}"],
               [f"Fortification Hill arena {NV}", f"Caesar's Fort {NV}{nc}"]])
B[75] = [f"Cottonwood Cove raft {NV}", f"Cottonwood Cove {NV}{nc}"]
B[78] = [f"Fortification Hill bunker securitrons {NV}", f"Securitron army {NV}"]
B[80] = [f"Sierra Madre Casino Dead Money{nc}", f"Sierra Madre casino Dead Money"]
# p16 Casino Sierra Madre
rango(81, 88, [[f"Sierra Madre Casino Dead Money{nc}", f"Dead Money casino"],
               [f"Sierra Madre vault Dead Money", f"Dead Money vault"],
               [f"Dead Money hologram{nc}", f"Dead Money Sierra Madre"]])
B[82] = [f"Vera Keyes Dead Money", f"Sierra Madre Vera Keyes"]
B[83] = [f"Dean Domino Dead Money", f"Dead Money Dean Domino"]
B[85] = [f"Sinclair terminal Dead Money", f"Sierra Madre vault Dead Money"]
B[88] = [f"Mothership Zeta {F3}{nc}", f"Mothership Zeta gameplay"]
# p15 Mothership Zeta
rango(89, 95, [[f"Mothership Zeta{nc}", f"Mothership Zeta gameplay"],
               [f"Mothership Zeta abductees{nc}", f"Mothership Zeta lab"],
               [f"Mothership Zeta abomination", f"Mothership Zeta{nc}"]])
B[95] = [f"The Pitt {F3}{nc}", f"The Pitt DLC gameplay"]
# p14 The Pitt
rango(96, 102, [[f"The Pitt {F3}{nc}", f"The Pitt DLC gameplay"],
                [f"The Pitt steel mill{nc}", f"The Pitt Downtown {F3}"],
                [f"The Pitt trogs{nc}", f"The Pitt {F3}"]])
B[98] = [f"Elder Lyons {F3}", f"Citadel Lyons {F3}"]
B[99] = [f"Ashur The Pitt {F3}", f"The Pitt Ashur"]
B[100] = [f"The Pitt Sandra {F3}", f"The Pitt Haven {F3}"]
B[102] = [f"Tenpenny Tower {F3}{nc}", f"Tenpenny Tower"]
# p13 Tenpenny Tower
rango(103, 108, [[f"Tenpenny Tower {F3}{nc}", f"Tenpenny Tower"],
                 [f"Roy Phillips Tenpenny Tower", f"Tenpenny Tower ghouls"],
                 [f"Tenpenny Tower basement bodies", f"Tenpenny Tower {F3}"]])
# p12 Point Lookout
rango(109, 115, [[f"Point Lookout {F3}{nc}", f"Point Lookout DLC gameplay"],
                 [f"Point Lookout Krivbeknih", f"Point Lookout burned basement"],
                 [f"Point Lookout Obadiah Blackhall", f"Blackhall Manor Point Lookout"]])
B[110] = [f"Point Lookout cave Krivbeknih", f"Point Lookout cave{nc}"]
B[111] = [f"Krivbeknih altar Point Lookout", f"Point Lookout Krivbeknih"]
# p11 Andale
rango(116, 123, [[f"Andale {F3}{nc}", f"Andale {F3}"],
                 [f"Andale Harris {F3}", f"Andale {F3}"],
                 [f"Andale cannibals {F3}", f"Andale {F3}{nc}"]])
B[122] = [f"Dogmeat {F3}{nc}", f"Capital Wasteland Dogmeat"]
# p10 Dunwich Building
rango(124, 132, [[f"Dunwich Building {F3}{nc}", f"Dunwich Building"],
                 [f"Dunwich Building obelisk", f"Dunwich Building {F3}"],
                 [f"Dunwich Building ghouls {F3}", f"Dunwich Building{nc}"]])
B[132] = [f"Croup Manor {F4}{nc}", f"Croup Manor {F4}"]
# p9 Croup Manor
rango(133, 141, [[f"Croup Manor {F4}{nc}", f"Croup Manor {F4}"],
                 [f"Croup Manor basement {F4}", f"Croup Manor ghouls"],
                 [f"Nahant {F4}{nc}", f"Croup Manor {F4}"]])
# p8 Pickman Gallery
rango(142, 148, [[f"Pickman Gallery {F4}{nc}", f"Pickman Gallery {F4}"],
                 [f"Pickman paintings {F4}", f"Pickman Gallery tunnels"],
                 [f"Pickman Gallery basement {F4}", f"Pickman {F4}"]])
# p7 Grandchester
rango(149, 158, [[f"Grandchester Mystery Mansion {F4}{nc}", f"Grandchester Mansion Nuka World"],
                 [f"Nuka World Grandchester Mansion", f"Grandchester Mystery Mansion"],
                 [f"Grandchester Mansion basement", f"Nuka World{nc}"]])
B[155] = [f"Preston Garvey {F4}", f"Preston Garvey another settlement"]
B[156] = [f"Preston Garvey {F4}", f"Minutemen {F4}{nc}"]
B[157] = [f"Nuka World{nc}", f"Nuka World park {F4}"]
B[158] = [f"Med-Tek Research {F4}{nc}", f"Med-Tek Research {F4}"]
# p6 Med-Tek
rango(159, 164, [[f"Med-Tek Research {F4}{nc}", f"Med-Tek Research {F4}"],
                 [f"Med-Tek Research basement {F4}", f"Medtek Research {F4}"]])
# subs
rango(165, 166, [[f"{F4} Diamond City radio{nc}", f"{F4} wasteland{nc}"]])
# p5 Covenant
rango(167, 176, [[f"Covenant {F4}{nc}", f"Covenant {F4}"],
                 [f"Covenant SAFE test {F4}", f"Covenant {F4}{nc}"],
                 [f"The Compound Covenant {F4}", f"Human Error {F4}"]])
# p4 HalluciGen
rango(177, 183, [[f"HalluciGen Inc {F4}{nc}", f"HalluciGen {F4}"],
                 [f"HalluciGen gas {F4}", f"HalluciGen gunners {F4}"]])
# p3 FEV lab
rango(184, 191, [[f"Institute FEV lab {F4}", f"FEV Lab Institute {F4}"],
                 [f"Institute {F4}{nc}", f"Institute BioScience {F4}"],
                 [f"Virgil {F4}", f"Institute FEV lab terminal"]])
B[191] = [f"Mechanist's Lair Automatron{nc}", f"Mechanist Lair Automatron"]
# p2 Mechanist's Lair
rango(192, 199, [[f"Mechanist's Lair Automatron{nc}", f"Mechanist Lair Automatron"],
                 [f"Automatron robobrain{nc}", f"Automatron robobrain {F4}"],
                 [f"Mechanist Lair extraction Automatron", f"Automatron Mechanist's Lair"]])
# p1 Dunwich Borers
rango(200, 209, [[f"Dunwich Borers {F4}{nc}", f"Dunwich Borers {F4}"],
                 [f"Dunwich Borers vision {F4}", f"Dunwich Borers quarry"],
                 [f"Dunwich Borers ghouls {F4}", f"Dunwich Borers{nc}"]])
B[200] = [f"Dunwich Borers {F4}{nc}", f"Dunwich Building {F3}"]
B[207] = [f"Dunwich Building obelisk {F3}", f"Point Lookout Krivbeknih"]
# cierre
B[210] = [f"{NV} wasteland{nc}", f"{F3} Capital Wasteland{nc}"]
B[211] = [f"{F4} Vault 111 exit{nc}", f"{F4} Commonwealth{nc}"]   # promo Tamriel = tarjeta MG; el clip sigue siendo Fallout
B[212] = [f"{F4} Commonwealth{nc}", f"{F4} wasteland{nc}"]
B[213] = [f"Andale {F3}{nc}", f"Andale {F3}"]

out = {f"scene-{i:03d}": B[i] for i in range(1, 214)}
assert all(out.values()), [k for k, v in out.items() if not v]
json.dump(out, open("busquedas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out))
