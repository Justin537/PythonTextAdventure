from Character import *
from Item import *
from Room import *
from Player import *
from Store import *
import random


class Game:
    def __init__(self):
        self.name = "GAME"

    def status(self):
        print(f"{self.name} IS INSTANTIATED")

    def options(self, player):
        print("MOVE: (N), (E), (S), (W) | (L)OOK")
        user_input = player.user_input().upper()  # normalize input

        if user_input == "N":
            player.pos_y += 1
        elif user_input == "E":
            player.pos_x += 1
        elif user_input == "S":
            player.pos_y -= 1
        elif user_input == "W":
            player.pos_x -= 1
        elif user_input == "L":
            print("LOOKING")
        else:
            print("INVALID CHOICE")

    def battle(self, attacker, defender):
        """
        Battle loop until one character is dead.
        Initiative is rolled at the start.
        """
        def to_hit(attacker, defender):
            print(f"{attacker.name} IS ATTACKING {defender.name}")
            if attacker.roll_die(100) >= defender.roll_die(100):
                print(f"{attacker.name} HITS {defender.name}")
                defender.hp -= attacker.dmg
                print(f"{attacker.name} DOES {attacker.dmg} DAMAGE")
                print(f"{defender.name} NOW HAS {defender.hp} HP")
            else:
                print(f"{attacker.name} MISSES {defender.name}")

        # Determine initiative
        if attacker.roll_die(100) + attacker.dex / 5 >= defender.roll_die(100) + defender.dex / 5:
            first, second = attacker, defender
        else:
            first, second = defender, attacker

        print(f"{first.name} HAS INITIATIVE")

        # Battle loop
        while attacker.hp > 0 and defender.hp > 0:
            to_hit(first, second)
            if second.hp <= 0:
                print(f"{second.name} HAS BEEN DEFEATED!")
                break
            to_hit(second, first)
            if first.hp <= 0:
                print(f"{first.name} HAS BEEN DEFEATED!")
                break

    def grid(self, player):
        rooms = [start_room, peon_room, gem_room, store]

        player.status()
        self.options(player)

        for room in rooms:
            if player.pos_x == room.pos_x and player.pos_y == room.pos_y:
                room.status()
                player.inventory(room)

                if hasattr(room, "enemies") and room.enemies:
                    for enemy in room.enemies[:]:  # copy list to safely remove during iteration
                        enemy.pos_x = room.pos_x
                        enemy.pos_y = room.pos_y

                        if enemy.pos_x == player.pos_x and enemy.pos_y == player.pos_y:
                            self.battle(player, enemy)

                            # Remove enemy if dead
                            if enemy.hp <= 0:
                                enemy.queue_free(enemy, room)
                                room.enemies.remove(enemy)  # make sure enemy is removed from room

    def main_loop(self, player):
        self.status()
        player.create()
        while True:
            self.grid(player)

    def random_encounter(self, player):
        enemies = [orc_peon, orc_peon]
        roll = random.randint(0, 100)

        if roll <= 10:
            print(f"{enemies[0].name} and {enemies[1].name} appear!")
        elif 11 <= roll <= 20:
            print(f"{enemies[0].name} appears!")
        elif 21 <= roll <= 95:
            print("NO ENCOUNTERS")
        elif roll >= 96:
            print("TREASURE ROOM")


# Start the game
game = Game()
game.main_loop(player)