from Player import *
from Character import *
from Item import *

class Quest():
    def __init__(self, name, desc, pos_x, pos_y, npcs, enemies, items, weapons, armors, ender):
        self.name = name
        self.desc = desc
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.npcs = npcs
        self.enemies = enemies
        self.items = items
        self.armors = armors
        self.weapons = weapons
        self.ender = ender
        # self.complete = False  # If you want to track quest completion state

    def status(self):
        print(self.name)
        print(self.desc)
        print("QUEST X: " + str(self.pos_x))
        print("QUEST Y: " + str(self.pos_y))

        if not self.ender.quest_ended:
            self.uncompleted()
        else:
            self.completed()

        print("YOU SEE:")
        for npc in self.npcs:
            print(npc.name)
        for enemy in self.enemies:
            print(enemy.name)
        for item in self.items:
            print(item.name)
        for weapon in self.weapons:
            print(weapon.name)
        for armor in self.armors:
            print(armor.name)

    def uncompleted(self):
        print("QUEST STARTS HERE AND IS NOT COMPLETED")

    def completed(self):
        print("QUEST IS COMPLETED")

class Quest_Ender():
    def __init__(self, name, desc, pos_x, pos_y, npcs, enemies, items, armors, weapons):
        self.name = name
        self.desc = desc
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.npcs = npcs
        self.enemies = enemies
        self.items = items
        self.armors = armors
        self.weapons = weapons
        self.quest_ended = False

    def status(self):
        print("YOU SEE:")
        for npc in self.npcs:
            print(npc.name)
        for enemy in self.enemies:
            print(enemy.name)
        for item in self.items:
            print(item.name)
        for weapon in self.weapons:
            print(weapon.name)
        for armor in self.armors:
            print(armor.name)

        # Updated logic for checking if the quest is completed
        if len(self.enemies) == 0:
            print("PLAYER HAS COMPLETED THE QUEST")
            self.quest_ended = True


# Define a basic NPC and Enemy class for testing purposes
class NPC:
    def __init__(self, name):
        self.name = name

class Enemy:
    def __init__(self, name):
        self.name = name

class Item:
    def __init__(self, name):
        self.name = name

class Armor:
    def __init__(self, name):
        self.name = name

class Weapon:
    def __init__(self, name):
        self.name = name

# Example Enemy: 'orc_peon'
orc_peon = Enemy("Orc Peon")

### QUEST ENDERS    name,desc,pos_x,pos_y,npcs,enemies,items,armors,weapons
quest_1_ender = Quest_Ender(
    "QUEST 1 ENDER", 
    "THIS ENDS QUEST 1", 
    3, 0, 
    [],  # NPCs list (empty for now)
    [orc_peon],  # Enemies list (assuming 'orc_peon' is a valid enemy object)
    [],  # Items list (empty for now)
    [],  # Armors list (empty for now)
    []   # Weapons list (empty for now)
)

### QUESTS - The quests themselves
quest_1 = Quest(
    "QUEST 1", 
    "THIS IS QUEST ONE", 
    2, 0, 
    [],  # NPCs list (empty for now)
    [],  # Enemies list (empty for now)
    [],  # Items list (empty for now)
    [],  # Weapons list (empty for now)
    [],  # Armors list (empty for now)
    quest_1_ender  # Ending condition for this quest
)

# Test the quest status
quest_1.status()

# Test the quest_ender status (checking if quest is completed)
quest_1_ender.status()