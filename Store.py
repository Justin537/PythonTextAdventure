from Player import *
from Item import *

class Store:
    def __init__(self, pos_x, pos_y, player, items, weapons, armors):
        self.name = "STORE"
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.items = items
        self.weapons = weapons
        self.armors = armors

    def status(self):
        print(self.name + " IS INSTANTIATED")
        self.menu(player)

    def menu(self, player):
        print("STORE MENU")
        print("(B)UY | (S)ELL | (L)EAVE")

        user_input = player.user_input()

        if user_input == "B":
            print("BUYING")
            print("BUY (I)TEM | (W)EAPON | (A)RMOR ?")
            user_input = player.user_input()

            if user_input == "I":
                print("BUYING ITEMS")
                self.buy(player, self.items, player.items)
            elif user_input == "W":
                print("BUYING WEAPONS")
                self.buy(player, self.weapons, player.weapons)
            elif user_input == "A":
                print("BUYING ARMOR")
                self.buy(player, self.armors, player.armors)

        elif user_input == "S":
            print("SELLING")
            print("SELL (I)TEM | (W)EAPON | (A)RMOR ?")
            user_input = player.user_input()

            if user_input == "I":
                print("SELLING ITEMS")
                self.sell(player, self.items, player.items)
            elif user_input == "W":
                print("SELLING WEAPONS")
                self.sell(player, self.weapons, player.weapons)
            elif user_input == "A":
                print("SELLING ARMOR")
                self.sell(player, self.armors, player.armors)

        elif user_input == "L":
            print(player.name + " IS LEAVING")

    def buy(self, player, store_obj_list, player_obj_list):
        print(player.name + " IS BUYING")
        for i, obj in enumerate(store_obj_list, 1):
            print(f"{i} {obj.name} {obj.gp_value} GP")

        print(f"BUY WHICH NUMBER 1-{len(store_obj_list)}")
        user_input = player.user_input()

        try:
            selection = int(user_input) - 1  # Convert to 0-index
            if 0 <= selection < len(store_obj_list):
                selected_item = store_obj_list[selection]
                if player.gp >= selected_item.gp_value:
                    print(f"BUYING {selected_item.name}")
                    player.gp -= selected_item.gp_value
                    player_obj_list.append(selected_item)
                    store_obj_list.remove(selected_item)
                else:
                    print("NOT ENOUGH GP")
            else:
                print("INVALID SELECTION")
        except ValueError:
            print("INVALID INPUT")
        except IndexError:
            print("NO ITEM HERE")

    def sell(self, player, store_obj_list, player_obj_list):
        print(player.name + " IS SELLING")

        for i, obj in enumerate(player_obj_list, 1):
            print(f"{i} {obj.name} {obj.gp_value} GP")

        print(f"SELL WHICH NUMBER 1-{len(player_obj_list)}")
        user_input = player.user_input()

        try:
            selection = int(user_input) - 1  # Convert to 0-index
            if 0 <= selection < len(player_obj_list):
                selected_item = player_obj_list[selection]
                sell_price = selected_item.gp_value * 0.70  # 70% of the value
                print(f"SELLING {selected_item.name}")
                print(f"{player.name} GETS {sell_price} GP")
                player.gp += sell_price
                store_obj_list.append(selected_item)
                player_obj_list.remove(selected_item)
            else:
                print("INVALID SELECTION")
        except ValueError:
            print("INVALID INPUT")
        except IndexError:
            print("NO ITEM HERE")


# Example of creating a Store object and interacting with it
store = Store(1, 0, player, [gem, gem, gem], [], [])