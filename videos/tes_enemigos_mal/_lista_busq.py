# -*- coding: utf-8 -*-
"""Una búsqueda por FRASE del guion (§R69: el clip es ESE enemigo, su lugar o lo que le pasa)."""
G = "Skyrim gameplay no commentary"


def q(*s):
    return list(s) + [G]


L = [
 # intro
 q('Skyrim Falmer cave gameplay no commentary', 'Skyrim falmer blackreach'),
 q('Skyrim Dwarven Centurion fight', 'Skyrim troll fight'),
 q('Skyrim combat gameplay 4k', 'Skyrim boss fights'),
 q('Skyrim Bleak Falls Barrow exterior', 'Skyrim mountains landscape 4k'),
 q('Skyrim dragon fight', 'Skyrim dragon battle gameplay'),
 # p15 draugr
 q('Skyrim draugr deathlord coffin', 'Skyrim draugr awakening'),
 q('Skyrim draugr rising from coffin', 'Skyrim draugr wakes up sarcophagus'),
 q('Skyrim draugr sarcophagus opens fight', 'Skyrim draugr crypt gameplay'),
 q('Skyrim draugr fight Bleak Falls Barrow', 'Skyrim draugr scourge fight'),
 q('Skyrim Nordic ruin draugr sleeping', 'Skyrim draugr tomb walkthrough'),
 # p14 atronach
 q('Skyrim flame atronach fight', 'Skyrim flame atronach'),
 q('Skyrim flame atronach explodes death', 'Skyrim killing flame atronach'),
 q('Skyrim flame atronach combat gameplay', 'Skyrim fighting flame atronach mage'),
 q('Skyrim archer vs flame atronach', 'Skyrim ice spike flame atronach'),
 q('Skyrim flame atronach dancing', 'Skyrim flame atronach summon'),
 # p13 madre fatua
 q('Skyrim wispmother', 'Skyrim wispmother fight'),
 q('Skyrim wisps night snow', 'Skyrim wisp wispmother encounter'),
 q('Skyrim wispmother appears', 'Skyrim wispmother battle'),
 q('Skyrim wispmother shades fight', 'Skyrim the Pale Lady fight Frostmere Crypt'),
 q('Skyrim wispmother kill', 'Skyrim wispmother Labyrinthian'),
 # p12 cascarudo
 q('Skyrim chaurus fight', 'Skyrim chaurus reaper'),
 q('Skyrim chaurus spitting poison', 'Skyrim chaurus reaper fight'),
 q('Skyrim chaurus attack melee', 'Skyrim chaurus cave falmer'),
 q('Skyrim archer cave river bow gameplay', 'Skyrim chaurus archer'),
 q('Skyrim chaurus cave Darkfall', 'Skyrim falmer cave chaurus'),
 # p11 esfera
 q('Skyrim dwarven sphere fight', 'Skyrim dwarven sphere'),
 q('Skyrim dwarven sphere lightning mage', 'Skyrim destruction mage lightning dwarven ruin'),
 q('Skyrim dwarven sphere master fight', 'Skyrim dwarven sphere combat'),
 q('Skyrim dwarven sphere Alftand', 'Skyrim Mzinchaleft dwarven automatons fight'),
 q('Skyrim dwarven spider fight', 'Skyrim dwarven spiders attack'),
 q('Skyrim dwarven ruin walkthrough Mzulft', 'Skyrim dwemer ruins exploration'),
 # p10 vampiro
 q('Skyrim vampire fight cave', 'Skyrim vampire attack'),
 q('Skyrim Morvarth lair vampires', 'Skyrim master vampire fight'),
 q('Skyrim Feran Sadri Volkihar', 'Skyrim Castle Volkihar vampires court'),
 q('Skyrim killing vampires fire spell', 'Skyrim silver sword vampire'),
 q('Skyrim Dawnguard Serana vampires fight', 'Skyrim Serana fighting vampires'),
 q('Skyrim Dawnguard vampire lair gameplay', 'Skyrim vampires Fort Dawnguard attack'),
 # p9 gato sable
 q('Skyrim sabre cat attack', 'Skyrim sabre cat fight'),
 q('Skyrim sabre cat chasing', 'Skyrim sabre cat fight tundra'),
 q('Skyrim sabre cat combat gameplay', 'Skyrim snowy sabre cat fight'),
 q('Skyrim river crossing swimming gameplay', 'Skyrim White River walking'),
 q('Skyrim Riverwood chicken', 'Skyrim killing chicken Riverwood'),
 q('Skyrim killing chicken guards attack', 'Skyrim chicken Riverwood villagers attack'),
 # p8 spriggan
 q('Skyrim spriggan fight', 'Skyrim spriggan'),
 q('Skyrim spriggan healing', 'Skyrim spriggan matron fight'),
 q('Skyrim spriggan combat', 'Skyrim spriggan earth mother'),
 q('Skyrim burning spriggan flames', 'Skyrim spriggan fire mage'),
 q('Skyrim spriggan cave Moss Mother Cavern', 'Skyrim Shadowgreen Cavern spriggan'),
 q('Skyrim spriggan bear fight', 'Skyrim bear cave fight'),
 # p7 falmer
 q('Skyrim falmer fight', 'Skyrim falmer hive'),
 q('Skyrim sneaking cave dark torch', 'Skyrim falmer sneaking cave'),
 q('Skyrim falmer close up', 'Skyrim falmer warmonger fight'),
 q('Skyrim falmer stealth archer', 'Skyrim sneaking past falmer'),
 q('Skyrim falmer attack', 'Skyrim falmer Blackreach fight'),
 q('Skyrim torch cave falmer', 'Skyrim cave exploring torch gameplay'),
 # p6 sacerdote
 q('Skyrim dragon priest fight', 'Skyrim dragon priest boss'),
 q('Skyrim dragon priest Krosis fight', 'Skyrim Morokei fight'),
 q('Skyrim dragon priest melee fight', 'Skyrim Volsung dragon priest fight'),
 q('Skyrim dragon priest bursts coffin', 'Skyrim Hevnoraak dragon priest'),
 q('Skyrim Vokun dragon priest', 'Skyrim Rahgot dragon priest'),
 q('Skyrim Otar the Mad fight', 'Skyrim Nahkriin fight'),
 # p5 centurion
 q('Skyrim dwarven centurion', 'Skyrim dwarven centurion master'),
 q('Skyrim dwarven centurion steam attack', 'Skyrim dwarven centurion wakes up'),
 q('Skyrim dwarven centurion melee fight', 'Skyrim dwarven centurion Mzinchaleft'),
 q('Skyrim dwarven centurion activate Alftand', 'Skyrim unrelenting force centurion'),
 q('Skyrim centurion boss fight legendary', 'Skyrim dwarven centurion Blackreach'),
 # p4 trol
 q('Skyrim frost troll fight', 'Skyrim troll attack'),
 q('Skyrim troll fight sword', 'Skyrim troll cave fight'),
 q('Skyrim frost troll High Hrothgar 7000 steps', 'Skyrim frost troll battle'),
 q('Skyrim troll fire spell kill', 'Skyrim burning troll flames mage'),
 q('Skyrim troll gameplay forest', 'Skyrim troll encounter'),
 q('Skyrim Farkas follower fighting', 'Skyrim Farkas Companions Dustmans Cairn'),
 q('Skyrim troll close up attack', 'Skyrim frost troll den'),
 # campaña
 q('Skyrim landscape Whiterun tundra 4k', 'Skyrim sunset landscape 4k'),
 q('Skyrim Throat of the World view', 'Skyrim aurora night landscape 4k'),
 # p3 gárgola
 q('Skyrim gargoyle Dawnguard', 'Skyrim gargoyle fight Castle Volkihar'),
 q('Skyrim Volkihar courtyard gargoyle statue', 'Skyrim Castle Volkihar ruins walkthrough'),
 q('Skyrim gargoyle statue breaks awakens', 'Skyrim gargoyle bursts from stone'),
 q('Skyrim soul trap spell cast', 'Skyrim Castle Volkihar undercroft gameplay'),
 q('Skyrim gargoyle fight', 'Skyrim gargoyle brute fight'),
 q('Skyrim Chasing Echoes Volkihar ruins', 'Skyrim Dawnguard gargoyles'),
 # p2 ebano
 q('Skyrim Ebony Warrior', 'Skyrim Ebony Warrior fight'),
 q('Skyrim Ebony Warrior quest Last Vigil', 'Skyrim Ebony Warrior level 80'),
 q('Skyrim Ebony Warrior fight legendary', 'Skyrim Ebony Warrior battle sword'),
 q('Skyrim Ebony Warrior archer', 'Skyrim killing Ebony Warrior bow'),
 q('Skyrim Mehrunes Razor instant kill', 'Skyrim Mehrunes Razor Ebony Warrior'),
 q('Skyrim Ebony Warrior death', 'Skyrim Ebony Warrior easy kill'),
 # p1 dragón
 q('Skyrim ancient dragon fight', 'Skyrim dragon landing'),
 q('Skyrim dragon lands fight melee', 'Skyrim fighting dragon sword'),
 q('Skyrim killed by dragon bite animation', 'Skyrim dragon kills player killmove'),
 q('Skyrim frost dragon breath fight', 'Skyrim dragon fire breath mage'),
 q('Skyrim dragon crash landing', 'Skyrim dragon crashes down'),
 q('Skyrim dragon fight follower', 'Skyrim dragon attack Whiterun guards'),
 q('Skyrim legendary dragon fight', 'Skyrim legendary dragon battle'),
 q('Skyrim dragon killmove slay dragon', 'Skyrim dragon soul absorb'),
 # cierre
 q('Skyrim compilation combat killmoves', 'Skyrim killmoves'),
 q('Skyrim inn fire tavern bard', 'Skyrim Bannered Mare inn'),
 q('Skyrim Serana', 'Skyrim Serana follower gameplay'),
 q('Skyrim Whiterun walking 4k', 'Skyrim Dragonsreach sunset'),
 ['Fallout 4 deathclaw fight gameplay no commentary', 'Fallout 4 radiation storm gameplay no commentary'],
]
