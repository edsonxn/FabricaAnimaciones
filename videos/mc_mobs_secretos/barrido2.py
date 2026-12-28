import sys, barrido as b
b.Q = {
 "phantom2": ["minecraft phantom 1.13 snapshot new mob phantom membrane", "minecraft how to find phantoms and kill them java vanilla", "minecraft phantom farm gameplay", "phantoms attacking me in minecraft", "minecraft phantom sound and behavior", "minecraft mob of the week phantom"],
 "zombie2": ["minecraft zombie vanilla gameplay fighting zombies first night java", "minecraft zombie sounds", "minecraft every zombie variant vanilla", "minecraft zombies burning in sunlight", "minecraft zombie spawner xp farm vanilla"],
 "ravager2": ["minecraft ravager vs iron golem", "minecraft ravager vs villagers", "minecraft 1.14 ravager new mob snapshot", "ravager minecraft all sounds", "minecraft how to trap a ravager"],
 "enderman2": ["minecraft enderman moving blocks timelapse", "minecraft enderman carrying pumpkin", "minecraft enderman stole my grass block", "minecraft enderman facts vanilla", "minecraft enderman wiki block pick up test", "Minecraft The Great Wild The End nature documentary"],
 "axolotl2": ["minecraft caves and cliffs axolotl official", "minecraft axolotl playing dead", "minecraft axolotls attack drowned", "minecraft all axolotl colors"],
 "creaking2": ["minecraft creaking mob vanilla 1.21.4 fight", "minecraft pale garden night creaking chasing", "minecraft creaking all sounds", "minecraft creaking vs iron golem"],
}
for k in sys.argv[1:]:
    try: b.hoja(k, 7)
    except Exception as e: print(k, repr(e)[:200])
