# -*- coding: utf-8 -*-
"""Una búsqueda por FRASE del guion (§R69: el clip es LO QUE se nombra)."""
G = "Skyrim gameplay no commentary"


def q(*s):
    return list(s) + [G]


L = [
 # intro
 q('Skyrim firebolt mage combat', 'Skyrim destruction mage gameplay'),
 q('Skyrim trainer training skill menu', 'Skyrim level up menu health magicka stamina'),
 q('Skyrim skills menu constellations perk trees', 'Skyrim skill tree menu'),
 q('Skyrim giant camp mammoths', 'Skyrim College of Winterhold'),
 q('Skyrim mage firebolt dungeon', 'Skyrim pure mage gameplay'),
 # p15 vender
 q('Skyrim Belethor General Goods Whiterun', 'Skyrim Riverwood Trader shop'),
 q('Skyrim selling items to merchant Belethor', 'Skyrim selling loot speech'),
 q('Skyrim barter menu selling items', 'Skyrim sell items one at a time speech skill'),
 q('Skyrim Belethor sell sister dialogue', 'Skyrim Belethor'),
 # p14 curar
 q('Skyrim healing spell restoration', 'Skyrim healing hands spell first person'),
 q('Skyrim restoration healing spell walking', 'Skyrim healing spell'),
 q('Skyrim forge fire Whiterun Warmaiden\'s standing in forge', 'Skyrim restoration leveling fire damage healing'),
 q('Skyrim Whiterun forge Adrianne', 'Skyrim Warmaiden\'s forge'),
 # p13 invocar
 q('Skyrim conjure flame atronach', 'Skyrim conjuration summon'),
 q('Skyrim College of Winterhold', 'Skyrim College of Winterhold arcanaeum hall of the elements'),
 q('Skyrim mudcrab attack', 'Skyrim mudcrab'),
 q('Skyrim bound sword spell', 'Skyrim bound sword conjuration gameplay'),
 q('Skyrim mudcrab fight', 'Skyrim mudcrab river'),
 # p12 cerraduras
 q('Skyrim lockpicking master lock', 'Skyrim lockpicking'),
 q('Skyrim make skill legendary', 'Skyrim legendary skill reset menu'),
 q('Skyrim lockpicking chest expert', 'Skyrim picking lock chest'),
 q('Skyrim lockpick breaking', 'Skyrim lockpicks break'),
 q('Skyrim thief house burglary lockpick door', 'Skyrim Thieves Guild job stealing house'),
 # p11 armadura
 q('Skyrim changing armor inventory menu', 'Skyrim steel armor inventory'),
 q('Skyrim mixed armor early game combat bandit', 'Skyrim iron helmet leather armor'),
 q('Skyrim heavy armor taking damage combat', 'Skyrim inventory armor rating heavy armor'),
 q('Skyrim fighting giant', 'Skyrim giant attack player'),
 q('Skyrim blocking shield giant', 'Skyrim shield block combat'),
 q('Skyrim giant launches player into sky', 'Skyrim giant space program'),
 # p10 sigilo
 q('Skyrim stealth archer', 'Skyrim sneak attack bow'),
 q('Skyrim sneak attack dagger backstab', 'Skyrim dagger assassin stealth kill'),
 q('Skyrim iron dagger sneak attack', 'Skyrim stealth dagger gameplay'),
 q('Skyrim sleeping bandit kill stealth', 'Skyrim assassinate sleeping'),
 q('Skyrim Dark Brotherhood stealth kill sleeping', 'Skyrim sneaking bandit camp'),
 q('Skyrim sneaking behind enemy', 'Skyrim stealth gameplay thief'),
 # p9 forjar
 q('Skyrim smithing forge', 'Skyrim blacksmith forge crafting'),
 q('Skyrim iron dagger crafting forge', 'Skyrim smithing iron daggers leveling'),
 q('Skyrim smithing leveling crafting menu', 'Skyrim forge crafting menu iron'),
 q('Skyrim gold ring crafting forge smithing', 'Skyrim crafting gold ring'),
 q('Skyrim smelter smelting ore ingots', 'Skyrim mining ore smelter'),
 q('Skyrim blacksmithing Whiterun', 'Skyrim Eorlund Gray-Mane Skyforge'),
 q('Skyrim crafting jewelry forge', 'Skyrim smithing jewelry'),
 # p8 seguidor
 q('Skyrim Lydia follower', 'Skyrim Lydia housecarl gameplay'),
 q('Skyrim follower fighting Lydia combat', 'Skyrim follower combat'),
 q('Skyrim Jorrvaskr Companions Njada Athis', 'Skyrim Companions Jorrvaskr'),
 q('Skyrim Lydia sworn to carry your burdens', 'Skyrim Lydia Breezehome'),
 q('Skyrim J\'zargo', 'Skyrim J\'zargo experiment College of Winterhold'),
 q('Skyrim Frea Solstheim', 'Skyrim Frea Dragonborn DLC'),
 q('Skyrim J\'zargo follower', 'Skyrim J\'zargo scrolls'),
 # p7 pociones
 q('Skyrim alchemy lab brewing potions', 'Skyrim alchemy table'),
 q('Skyrim alchemy crafting menu potion', 'Skyrim alchemy leveling'),
 q('Skyrim giant\'s toe alchemy fortify health', 'Skyrim giant kill loot giant\'s toe'),
 q('Skyrim giant camp Bleakwind Basin', 'Skyrim Sleeping Tree Camp'),
 q('Skyrim salmon jumping river', 'Skyrim salmon roe'),
 q('Skyrim alchemy ingredients shop Arcadia\'s Cauldron', 'Skyrim Arcadia Whiterun'),
 q('Skyrim Greybeards High Hrothgar', 'Skyrim old man npc dialogue'),
 # p6 entrenadores
 q('Skyrim trainer training', 'Skyrim skill training menu gold'),
 q('Skyrim level up', 'Skyrim training menu times trained this level'),
 q('Skyrim Eorlund Gray-Mane Skyforge', 'Skyrim Danica Pure-Spring Temple of Kynareth'),
 q('Skyrim training skill trainer', 'Skyrim Faralda College of Winterhold bridge'),
 q('Skyrim Falion Morthal', 'Skyrim Morthal'),
 q('Skyrim beginning Riverwood first time', 'Skyrim new game Riverwood'),
 q('Skyrim Hall of the Elements Tolfdir lesson', 'Skyrim College of Winterhold first lesson'),
 # p5 espada
 q('Skyrim grindstone sharpening sword', 'Skyrim daedric sword combat'),
 q('Skyrim enchanted fire sword combat', 'Skyrim one handed sword combat'),
 q('Skyrim iron sword combat', 'Skyrim steel sword fight bandit'),
 q('Skyrim one shot kill sword bandit', 'Skyrim daedric sword one hit kill'),
 q('Skyrim power attack one handed', 'Skyrim sword power attack'),
 q('Skyrim khajiit gameplay', 'Skyrim khajiit third person walking'),
 q('Skyrim sword and shield combat draugr', 'Skyrim one handed combat'),
 # p4 misma habilidad
 q('Skyrim one handed sword combat draugr', 'Skyrim draugr fight'),
 q('Skyrim skill increased level up skills menu', 'Skyrim perk tree one handed'),
 q('Skyrim fighting draugr crypt', 'Skyrim draugr overlord fight'),
 q('Skyrim many draugr fight barrow', 'Skyrim Bleak Falls Barrow'),
 q('Skyrim alteration spell oakflesh', 'Skyrim magelight candlelight spell'),
 q('Skyrim Temple of Mara Riften', 'Skyrim Riften Maramal'),
 # campana
 q('Skyrim landscape sunset', 'Skyrim aurora night sky'),
 q('Skyrim walking landscape', 'Skyrim exploration scenery'),
 # p3 subir
 q('Skyrim level up health magicka stamina', 'Skyrim leveling up'),
 q('Skyrim level up menu choose health', 'Skyrim level up'),
 q('Skyrim low health combat', 'Skyrim almost dead fight'),
 q('Skyrim skills menu level up perk', 'Skyrim perk constellations'),
 q('Skyrim dragon fight low health', 'Skyrim dragon fight'),
 q('Skyrim dragon battle', 'Skyrim Alduin fight'),
 # p2 libro
 q('Skyrim perk tree menu', 'Skyrim skill perks'),
 q('Skyrim perks selection menu', 'Skyrim character stats menu'),
 q('Skyrim Black Book Waking Dreams', 'Skyrim Temple of Miraak'),
 q('Skyrim Waking Dreams reset perks dragon soul', 'Skyrim Apocrypha'),
 q('Skyrim Miraak final fight death', 'Skyrim Miraak boss fight Summit of Apocrypha'),
 q('Skyrim level up health magicka stamina choose', 'Skyrim level up'),
 q('Skyrim Hermaeus Mora', 'Skyrim Hermaeus Mora Apocrypha dialogue'),
 # p1 destrucción
 q('Skyrim destruction mage', 'Skyrim mage fire spells'),
 q('Skyrim firebolt spell', 'Skyrim firebolt gameplay'),
 q('Skyrim firebolt early game mage', 'Skyrim flames spell beginning'),
 q('Skyrim firebolt vs draugr', 'Skyrim mage dungeon combat firebolt'),
 q('Skyrim mage struggling high level enemy', 'Skyrim mage vs draugr deathlord'),
 q('Skyrim incinerate spell', 'Skyrim expert destruction spells'),
 q('Skyrim dual cast firebolt', 'Skyrim dual casting destruction'),
 q('Skyrim fire storm master destruction spell', 'Skyrim fireball spell'),
 # cierre
 q('Skyrim level 81 character', 'Skyrim landscape exploration'),
 q('Skyrim Whiterun walking', 'Skyrim inn bard'),
 q('Skyrim khajiit caravan', 'Skyrim khajiit gameplay'),
 q('Skyrim landscape sunset', 'Skyrim Throat of the World'),
 ['Fallout 4 gameplay no commentary', 'Fallout New Vegas gameplay no commentary'],
]
