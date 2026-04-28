import MonsterLib

print(MonsterLib.FACTOR)

print(MonsterLib.calculate_growthrate(2))

monsters = MonsterLib.spawn_monsters()

new_monster = MonsterLib.Monster("Crazy", "sashimi")
monsters.append(new_monster)

for monster in monsters:
    print(f"{monster.name} love {monster.food}!")