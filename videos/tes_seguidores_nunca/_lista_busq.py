# -*- coding: utf-8 -*-
"""Una búsqueda por FRASE del guion (§R69: el clip es LO QUE se nombra: ESE seguidor, su lugar o lo que le pasa)."""
G = "Skyrim gameplay no commentary"


def q(*s):
    return list(s) + [G]


L = [
 # intro
 q('Skyrim Belrand follower', 'Skyrim hire Belrand Winking Skeever'),
 q('Skyrim Golldir follower Ancestral Worship', 'Skyrim Dark Brotherhood Initiate follower'),
 q('Skyrim follower combat gameplay', 'Skyrim companions followers fighting dragon'),
 q('Skyrim Solitude walking', 'Skyrim Solstheim Raven Rock walking'),
 q('Skyrim Serana walking follower', 'Skyrim Serana follower gameplay'),
 # p15 Golldir
 q('Skyrim Ancestral Worship Hillgrund\'s Tomb', 'Skyrim Hillgrund\'s Tomb Golldir'),
 q('Skyrim Golldir Hillgrund\'s Tomb quest', 'Skyrim Ancestral Worship quest Golldir'),
 q('Skyrim Golldir follower', 'Skyrim follower sneaking crouched'),
 q('Skyrim Golldir Ancestral Worship walkthrough', 'Skyrim Hillgrund\'s Tomb draugr'),
 # p14 Belrand
 q('Skyrim Belrand Winking Skeever Solitude', 'Skyrim Winking Skeever inn'),
 q('Skyrim Belrand hireling', 'Skyrim Winking Skeever'),
 q('Skyrim Belrand follower combat', 'Skyrim Belrand mercenary spellsword'),
 q('Skyrim Belrand follower armor inventory', 'Skyrim follower inventory steel plate armor'),
 q('Skyrim Belrand', 'Skyrim Solitude Winking Skeever gameplay'),
 # p13 Sven
 q('Skyrim Sven Riverwood follower', 'Skyrim Sven Riverwood bard'),
 q('Skyrim Sven follower gameplay', 'Skyrim Sven and Faendal Riverwood quest'),
 q('Skyrim Sven Camilla letter Riverwood', 'Skyrim Riverwood Sleeping Giant Inn Sven'),
 q('Skyrim Sven playing flute', 'Skyrim bard playing flute inn'),
 q('Skyrim dragon attacks Riverwood', 'Skyrim dragon attack village'),
 # p12 Kharjo
 q('Skyrim Kharjo follower', 'Skyrim Kharjo khajiit follower'),
 q('Skyrim Kharjo moon amulet quest', 'Skyrim Kharjo khajiit caravan Ahkari'),
 q('Skyrim khajiit caravan walking road', 'Skyrim khajiit caravan Dawnstar'),
 q('Skyrim khajiit caravan Riften', 'Skyrim khajiit caravan camp trading'),
 q('Skyrim Kharjo follower gameplay', 'Skyrim Kharjo'),
 # p11 Stenvar
 q('Skyrim Stenvar follower', 'Skyrim Stenvar Candlehearth Hall'),
 q('Skyrim Stenvar Windhelm Candlehearth Hall hire', 'Skyrim Candlehearth Hall Windhelm'),
 q('Skyrim Stenvar follower combat', 'Skyrim Stenvar mercenary gameplay'),
 q('Skyrim Companions Farkas quest Dustman\'s Cairn', 'Skyrim Companions Aela radiant quest'),
 q('Skyrim Stenvar', 'Skyrim Windhelm inn walking'),
 q('Skyrim Candlehearth Hall', 'Skyrim Windhelm walking'),
 # p10 Annekke
 q('Skyrim Annekke Crag-Jumper follower', 'Skyrim Annekke Darkwater Crossing'),
 q('Skyrim Darkwater Crossing Annekke Verner', 'Skyrim Darkwater Crossing'),
 q('Skyrim Annekke follower combat', 'Skyrim Annekke pickaxe follower'),
 q('Skyrim Sylgja Shor\'s Stone', 'Skyrim marry Sylgja'),
 q('Skyrim Goldenrock Mine Darkwater Crossing', 'Skyrim mining corundum ore'),
 # p9 Talvas
 q('Skyrim Talvas Fathryon', 'Skyrim Talvas Tel Mithryn'),
 q('Skyrim Tel Mithryn Talvas follower', 'Skyrim Tel Mithryn'),
 q('Skyrim Talvas follower combat', 'Skyrim Talvas Reluctant Steward ash guardian'),
 q('Skyrim Talvas merchant spells', 'Skyrim Tel Mithryn Neloth Talvas'),
 q('Skyrim Tel Mithryn walking', 'Skyrim Solstheim exploration'),
 q('Skyrim Neloth Talvas Tel Mithryn quest', 'Skyrim Talvas ash guardian'),
 # p8 Illia
 q('Skyrim Illia Darklight Tower', 'Skyrim Repentance quest Illia'),
 q('Skyrim Illia Repentance quest hagraven mother', 'Skyrim Darklight Tower'),
 q('Skyrim Illia follower ice storm', 'Skyrim ice storm spell'),
 q('Skyrim Illia follower combat', 'Skyrim ice storm hits player'),
 q('Skyrim Illia follower gameplay', 'Skyrim Illia mage follower'),
 q('Skyrim Darklight Tower Silvia hagraven fight', 'Skyrim Illia Darklight Tower ending'),
 # p7 Vigilancia
 q('Skyrim Vigilance dog Markarth', 'Skyrim buying Vigilance dog Banning'),
 q('Skyrim Banning Markarth Stables war dog', 'Skyrim Vigilance war dog'),
 q('Skyrim Markarth Stables', 'Skyrim Vigilance dog follower'),
 q('Skyrim dog follower fighting bandits', 'Skyrim Meeko dog combat'),
 q('Skyrim dog follower walking', 'Skyrim Meeko dog follower'),
 q('Skyrim Vigilance dog follower combat', 'Skyrim dog companion gameplay'),
 # p6 Eola
 q('Skyrim Eola Namira cannibal quest', 'Skyrim Taste of Death Eola'),
 q('Skyrim Taste of Death feast Brother Verulus', 'Skyrim Taste of Death quest Reachcliff Cave'),
 q('Skyrim Eola follower', 'Skyrim Eola follower gameplay'),
 q('Skyrim Eola follower combat', 'Skyrim Reachcliff Cave draugr Eola'),
 q('Skyrim Jorrvaskr Companions followers', 'Skyrim Farkas follower combat'),
 q('Skyrim Hall of the Dead Markarth Eola', 'Skyrim Markarth Hall of the Dead'),
 # p5 Durak
 q('Skyrim Durak Dawnguard recruit', 'Skyrim Dawnguard Durak'),
 q('Skyrim Durak follower Dawnguard crossbow', 'Skyrim Fort Dawnguard Durak'),
 q('Skyrim Durak follower combat', 'Skyrim Dawnguard crossbow gameplay'),
 q('Skyrim Riften guard arrest bounty', 'Skyrim Riften stealing guards attack'),
 q('Skyrim Fort Dawnguard walkthrough', 'Skyrim Dawnguard Isran Fort Dawnguard'),
 q('Skyrim crossbow gameplay vampires', 'Skyrim Dawnguard crossbow combat'),
 # p4 Teldryn
 q('Skyrim Teldryn Sero', 'Skyrim Teldryn Sero Retching Netch'),
 q('Skyrim Teldryn Sero Raven Rock hire', 'Skyrim Retching Netch Raven Rock'),
 q('Skyrim Teldryn Sero follower combat', 'Skyrim Teldryn Sero flame atronach'),
 q('Skyrim flame atronach combat', 'Skyrim Teldryn Sero gameplay'),
 q('Skyrim Iona housecarl Riften', 'Skyrim Sky Haven Temple Blades recruit follower'),
 q('Skyrim flame atronach fight', 'Skyrim flame atronach attacks player'),
 # campana
 q('Skyrim landscape sunset', 'Skyrim aurora night sky'),
 q('Skyrim walking landscape', 'Skyrim exploration scenery'),
 # p3 Iniciados
 q('Skyrim Dark Brotherhood Initiate follower', 'Skyrim Dawnstar Sanctuary initiate'),
 q('Skyrim Dawnstar Sanctuary Dark Brotherhood ending', 'Skyrim Dawnstar Sanctuary'),
 q('Skyrim Dark Brotherhood Initiate combat', 'Skyrim follower trade inventory menu'),
 q('Skyrim Dark Brotherhood initiates', 'Skyrim Dawnstar Sanctuary Nazir'),
 q('Skyrim Aventus Aretino black sacrament', 'Skyrim Innocence Lost Aventus Aretino'),
 q('Skyrim Dawnstar Sanctuary Cicero Nazir initiates', 'Skyrim Dark Brotherhood assassin gameplay'),
 # p2 Cicerón
 q('Skyrim Cicero follower', 'Skyrim Cicero jester'),
 q('Skyrim The Cure for Madness spare Cicero', 'Skyrim Cicero Dawnstar Sanctuary'),
 q('Skyrim Cicero follower gameplay', 'Skyrim Cicero follower dialogue'),
 q('Skyrim Cicero follower combat', 'Skyrim Cicero dancing'),
 q('Skyrim Cicero kill or spare Cure for Madness', 'Skyrim Cicero wounded Dawnstar Sanctuary'),
 q('Skyrim Cicero laughing', 'Skyrim Cicero The Cure for Madness'),
 # p1 Serana
 q('Skyrim Serana', 'Skyrim Serana Dimhollow Crypt'),
 q('Skyrim Serana follower combat', 'Skyrim Serana dialogue Dawnguard'),
 q('Skyrim Serana raise zombie necromancy', 'Skyrim Serana raising dead combat'),
 q('Skyrim Serana daylight hood follower', 'Skyrim Serana walking sun'),
 q('Skyrim Serana vampiric drain combat', 'Skyrim Serana fighting'),
 q('Skyrim Serana dialogue follow me', 'Skyrim Serana Castle Volkihar'),
 q('Skyrim Serana Soul Cairn', 'Skyrim Serana Forgotten Vale'),
 q('Skyrim Dimhollow Crypt Serana awakening', 'Skyrim waking Serana Dimhollow Crypt'),
 # cierre
 q('Skyrim followers party', 'Skyrim Dovahkiin walking with follower'),
 q('Skyrim Lydia follower gameplay', 'Skyrim Serana follower walking'),
 q('Skyrim Dwarven Centurion', 'Skyrim dwarven centurion fight'),
 q('Skyrim landscape sunset', 'Skyrim Throat of the World'),
 ['Elden Ring gameplay no commentary', 'Elden Ring exploration no commentary'],
]
