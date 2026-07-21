import time
import random

play = "y"
total_score = 0
missions = list()
coins = 0
# these are the coins needed for a certain mission. see check_mission()
needed_coins = 0
person = ""
inventory = list()
# items and their price are saved together as an object/dictionary:
stock = {
    "Magic Fuel": 40,
    "Enchanted metal": 60,
    "Silk": 20,
    "Wand wood": 50,
    "Pepper": 10,
    "Magic glue": 25,
    "Magic oil": 30,
    "Enchanted fireblossom": 40,
}
# item names alone are saved in a list:
stock_items = [
    "Magic Fuel",
    "Enchanted metal",
    "Silk",
    "Wand wood",
    "Pepper",
    "Magic glue",
    "Magic oil",
    "Enchanted fireblossom",
]
# people's names alone are stored in a list while the places corresponding to them are stored with the in a dictionary/object:
people = ["fairy", "ogre", "knight", "dragon", "spider", "princess"]
places = {
    "fairy": "the enchanted gardens",
    "ogre": "the swamp",
    "knight": "the tower of guards",
    "dragon": "the volcano",
    "spider": "the mountain cave",
    "princess": "the royal palace",
}
# required items according to current mission... these are the items the player needs to buy:
required_items = {
    "fairy": ["Wand wood", "Magic glue"],
    "ogre": ["Silk", "Enchanted fireblossom", "Magic oil"],
    "knight": ["Enchanted metal", "Magic glue"],
    "dragon": ["Enchanted fireblossom", "Magic Fuel", "Pepper"],
    "spider": ["Silk", "Magic glue"],
    "princess": ["Enchanted metal", "Enchanted fireblossom", "Silk"],
}
goal_item = ""  # this is the item the person needs
# required items of the current mission only. you can write this as: required_items[current_mission]
mission_items = list()
current_mission = ""
choice_1 = ""
choice = 0
visits = 0  # this is the number of times the player has visited the place


# print the input then pause for two seconds:
def print_pause(narrative):
    print(narrative)
    time.sleep(2)


# print the score and amount of coins:
def p_info(total_score, coins, inventory):
    print_pause(f"score: {total_score}")
    print_pause(f"coins: {coins}")
    if len(inventory) > 0:
        print_pause("In your inventory, you have :")
        for item in inventory:
            print_pause(item)
    else:
        print_pause("Your inventory is empty")


# verify the input with the number of choices as the argument:
def check_input(number_of_choices):
    while True:
        choice_1 = input("choose wisely ")
        try:
            choice = int(choice_1)
        except ValueError:
            continue
        if int(choice) in range(1, number_of_choices + 1):
            choice = int(choice_1)
            break
        else:
            continue
    return choice


# choose a random person to do the mission for:
def pick_missions(people):
    for i in range(0, 3):
        length = len(people)
        pick = random.randint(0, length - 1)
        person = people[pick]
        # prevent repeating the mission again:
        people.pop(pick)
        # adding the name into a list:
        missions.append(person)
    return missions


# returning back to the witch's house:
def witch(
    visits, coins, total_score, goal_item, needed_coins, mission_items, inventory
):
    print_pause("you are in the house of the witch")
    # If the player just came back from the mission place:
    if visits == 1:
        print_pause(f"you tell her about the {current_mission}")
        print_pause(f"she tells you she can make a {goal_item}")
        print_pause("she has almost all the supplies")
        print_pause("here are the things she needs:")
        for item in mission_items:
            print_pause(item)
        coins += needed_coins
        print_pause("She gives you the required amount of coins")
        p_info(total_score, coins, inventory)
        print_pause("Go get them from the magic shop")
        print_pause("Enter 1 to go to the shop")
        print_pause("Enter 2 to quit PROGRESS WILL NOT BE SAVED IF YOU QUIT")
        choice = check_input(2)
        if choice == 1:
            coins, total_score = shop(
                visits,
                coins,
                total_score,
                goal_item,
                needed_coins,
                mission_items,
                inventory,
            )
        else:
            quit()
    elif visits > 1 and inventory != mission_items:
        # the following code checks if the coins the player has is enough to complete the mission
        # req => required
        req = mission_items.copy()
        req_coins = 0
        for item in mission_items:
            if item in inventory:
                req.remove(item)

        if len(req) == 0:
            # this allows the possibility that the order of items in the inventory is not the same as the mission_items
            inventory = [goal_item]
            print_pause("You bought the all items the witch asked for correctly")
            print_pause("She is very pleased")
            print_pause(f"She makes the {goal_item} sucessfully")
            print_pause(f"you can now go give the {goal_item} to the {current_mission}")
            p_info(total_score, coins, inventory)
            print_pause(f"Enter 1 to go to the {places[current_mission]}")
            print_pause("Enter 2 to quit PROGRESS WILL NOT BE SAVED IF YOU QUIT")
            choice = check_input(2)
            if choice == 1:
                total_score, play = check_mission(
                    visits, coins, total_score, mission_items, inventory
                )
            else:
                quit()
            # now, the items inside req are the ones we have not bought yet
        elif req:
            for item in req:
                req_coins += stock[
                    item
                ]  # this adds the prices of the items we haven't bought yet
            if req_coins > coins:
                visits = 0
                coins = 0
                inventory = []
                print_pause("You bought the wrong items...")
                print_pause("...the witch is not happy.")
                print_pause(
                    "She locks you in her dungeon forever and finds a new assistant."
                )
                print_pause("Mission failed")
                print_pause("Enter 1 the restart the mission")
                print_pause("Enter 2 to quit PROGRESS WILL NOT BE SAVED IF YOU QUIT")
                choice = check_input(2)
                if choice == 1:
                    total_score, play = check_mission(
                        visits, coins, total_score, mission_items, inventory
                    )
                else:
                    quit()
            else:
                print_pause("You have not bought all the required items yet.")
                print_pause("The items are:")
                for item in mission_items:
                    print_pause(item)
                p_info(total_score, coins, inventory)
                print_pause("Go back to the shop to buy them")
                print_pause("Enter 1 to go to the shop")
                print_pause(f"Enter 2 to go to the {places[current_mission]}")
                choice = check_input(2)
                if choice == 1:
                    coins, total_score = shop(
                        visits,
                        coins,
                        total_score,
                        goal_item,
                        needed_coins,
                        mission_items,
                        inventory,
                    )
                else:
                    total_score, play = check_mission(
                        visits, coins, total_score, mission_items, inventory
                    )
    else:
        inventory = [goal_item]
        print_pause("You bought the all items the witch asked for correctly")
        print_pause("She is very pleased")
        print_pause(f"She makes the {goal_item} sucessfully")
        print_pause(f"you can now go give the {goal_item} to the {current_mission}")
        p_info(total_score, coins, inventory)
        print_pause(f"Enter 1 to go to the {places[current_mission]}")
        print_pause("Enter 2 to quit PROGRESS WILL NOT BE SAVED IF YOU QUIT")
        choice = check_input(2)
        if choice == 1:
            total_score, play = check_mission(
                visits, coins, total_score, mission_items, inventory
            )
        else:
            quit()
    return total_score


# when the player visits the shop:
def shop(visits, coins, total_score, goal_item, needed_coins, mission_items, inventory):
    while (
        True
    ):  # I used a loop so that if the player has no money or wants to go back they can go back to the witch
        counter = 1
        # If the player has no money they go back automatically:
        if coins == 0:
            print_pause("You have no money. Go ask the witch for more")
            break
        print_pause("Welcome to the magic equipment shop, here are the items")
        for item in stock_items:
            print_pause(f"enter {counter} to buy {item} for {stock[item]} coins")
            counter += 1
        # checking the item the player wants and if the player can afford it:
        visits += 1
        bought = check_input(8)
        item = stock_items[bought - 1]
        print_pause(f"Are you sure you want {item} ? enter 1 if yes, enter 2 if no")
        choice = check_input(2)
        if choice == 1 and coins >= stock[item]:
            if item not in inventory:
                inventory.append(item)
                coins = coins - stock[item]
                print_pause(f"{item} has been added to your inventory")
                p_info(total_score, coins, inventory)
                print_pause("Enter 1 to go to witch")
                print_pause("Enter 2 to buy something else")
                i = check_input(2)
                if i == 2:
                    continue
                else:
                    break
            # if the item is in the inventory the purchase is denied:
            else:
                print_pause("item already aquired")
                p_info(total_score, coins, inventory)
                print_pause("Enter 1 to go to witch")
                print_pause("Enter 2 to buy something else")
                choice = check_input(2)
                if choice == 2:
                    continue
                else:
                    break
        elif choice == 1 and coins < stock[item]:
            print_pause("you do not have enough money. Go ask the witch for more.")
            break
        else:
            print_pause("Enter 1 to go to witch")
            print_pause("Enter 2 to buy something else")
            i = check_input(2)
            if i == 2:
                continue
            else:
                break
    # after the player is done they go back to the witch directly
    total_score = witch(
        visits, coins, total_score, goal_item, needed_coins, mission_items, inventory
    )
    return coins, total_score
    return inventory in inventory


# The fairy mission:
def ogre(visits, coins, total_score, goal_item, needed_coins, mission_items, inventory):
    while True:
        if visits == 0:
            coins = 0
            visits += 1
            print_pause("You are in the swamp.")
            print_pause("You see an ogre who is very angry. You ask what is wrong")
            print_pause("He tells you he was attacked by an evil knight")
            print_pause(
                "He broke the sword the knight attacked him with but his hand got hurt"
            )
            print_pause(
                "Normal bandages are too weak and small for him, so the ogre cannot use them"
            )
            print_pause("He asks if you know someone who could help")
            print_pause("Enter 1 to tell him about the witch")
            print_pause("Enter 2 to tell him you can help")
            choice = check_input(2)
            if choice == 1:
                print_pause("You forgot that people in the kingdom hate witches.")
                print_pause("The ogre pushed you into the water in the swamp")
                print_pause("The water was shallow...")
                print_pause("...but you still drowned")
                print_pause("Mission failed")
                p_info(total_score, coins, inventory)
                print_pause("Enter 1 to restart the mission")
                print_pause(
                    "Enter 2 to quit the game PROGRESS WILL NOT BE SAVED IF YOU QUIT"
                )
                visits = 0
                choice = check_input(2)
                if choice == 1:
                    continue
                else:
                    quit()
            else:
                print_pause("The ogre thanks you and says that he will wait for you")
                p_info(total_score, coins, inventory)
                print_pause("Enter 1 to go to the witch")
                print_pause("Enter 2 to go to the magic shop")
                choice = check_input(2)
                if choice == 1:
                    total_score = witch(
                        visits,
                        coins,
                        total_score,
                        goal_item,
                        needed_coins,
                        mission_items,
                        inventory,
                    )
                    break
                else:
                    coins, total_score = shop(
                        visits,
                        coins,
                        total_score,
                        goal_item,
                        needed_coins,
                        mission_items,
                        inventory,
                    )
                    break
        else:
            print_pause("You are in the swamp.")
            if "Magic bandage" in inventory:
                inventory = []
                print_pause("The ogre thanks you for helping him")
                print_pause("He likes the bandages")
                print_pause(
                    "He wraps them around his hand and it heals in a few minutes"
                )
                print_pause("The ogre mission has been completed")
                print_pause("you are going back to the witch now")
                total_score += 1
                visits = 0
                current_mission = ""
                p_info(total_score, coins, inventory)
                break
            else:
                print_pause("You are in the swamp.")
                print_pause("but you do not have the magic bandages yet...")
                print_pause("...so there is nothing for you to do here")
                p_info(total_score, coins, inventory)
                print_pause("Enter 1 to go to the witch")
                print_pause("Enter 2 to go to the magic shop")
                choice = check_input(2)
                if choice == 1:
                    total_score = witch(
                        visits,
                        coins,
                        total_score,
                        goal_item,
                        needed_coins,
                        mission_items,
                        inventory,
                    )
                    break
                else:
                    coins, total_score = shop(
                        visits,
                        coins,
                        total_score,
                        goal_item,
                        needed_coins,
                        mission_items,
                        inventory,
                    )
                    break
    return total_score


def fairy(
    visits, coins, total_score, goal_item, needed_coins, mission_items, inventory
):
    while True:
        if visits == 0:
            coins = 0
            visits += 1
            print_pause("You are in the enchanted gardens.")
            print_pause("You see a crying fairy. You ask what is wrong")
            print_pause("She tells you that her wand was stolen by a spider")
            print_pause("She asks if you know someone who can help")
            print_pause("Enter 1 to tell her about the witch")
            print_pause("Enter 2 to tell her you can help")
            choice = check_input(2)
            if choice == 1:
                print_pause("You forgot that people in the kingdom hate witches.")
                print_pause("The fairy did not have a wand...")
                print_pause("...but she was still able to turn you into a frog")
                print_pause("Mission failed")
                p_info(total_score, coins, inventory)
                print_pause("Enter 1 to restart the mission")
                print_pause(
                    "Enter 2 to quit the game PROGRESS WILL NOT BE SAVED IF YOU QUIT"
                )
                visits = 0
                choice = check_input(2)
                if choice == 1:
                    continue
                else:
                    quit()
            else:
                print_pause("The fairy thanks you and says that she will wait for you")
                p_info(total_score, coins, inventory)
                print_pause("Enter 1 to go to the witch")
                print_pause("Enter 2 to go to the magic shop")
                choice = check_input(2)
                if choice == 1:
                    total_score = witch(
                        visits,
                        coins,
                        total_score,
                        goal_item,
                        needed_coins,
                        mission_items,
                        inventory,
                    )
                    break
                else:
                    coins, total_score = shop(
                        visits,
                        coins,
                        total_score,
                        goal_item,
                        needed_coins,
                        mission_items,
                        inventory,
                    )
                    break
        else:
            print_pause("You are in the enchanted gardens.")
            if "Magic wand" in inventory:
                inventory = []
                print_pause("The fairy thanks you for helping her")
                print_pause("She likes the new wand")
                print_pause("she says she will make sure the spider does not steal it")
                print_pause("The fairy mission has been completed")
                print_pause("you are going back to the witch now")
                total_score += 1
                visits = 0
                current_mission = ""
                p_info(total_score, coins, inventory)
                break
            else:
                print_pause("You are in the enchanted gardens.")
                print_pause("but you do not have the magic wand yet...")
                print_pause("...so there is nothing for you to do here")
                p_info(total_score, coins, inventory)
                print_pause("Enter 1 to go to the witch")
                print_pause("Enter 2 to go to the magic shop")
                choice = check_input(2)
                if choice == 1:
                    total_score = witch(
                        visits,
                        coins,
                        total_score,
                        goal_item,
                        needed_coins,
                        mission_items,
                        inventory,
                    )
                    break
                else:
                    coins, total_score = shop(
                        visits,
                        coins,
                        total_score,
                        goal_item,
                        needed_coins,
                        mission_items,
                        inventory,
                    )
                    break
    return total_score


def dragon(
    visits, coins, total_score, goal_item, needed_coins, mission_items, inventory
):
    while True:
        if visits == 0:
            coins = 0
            visits += 1
            print_pause("You are in the Volcano.")
            print_pause("You see an sad dragon. You ask what is wrong")
            print_pause("He tells you that he cannot breathe fire anymore")
            print_pause(
                "He tells you went to the castle to ask for help but everyone just ran away"
            )
            print_pause("He asks if you know someone who can help")
            print_pause("Enter 1 to tell him about the witch")
            print_pause("Enter 2 to tell him you can help")
            choice = check_input(2)
            if choice == 1:
                print_pause("You forgot that people in the kingdom hate witches.")
                print_pause("The dragon could not breathe fire...")
                print_pause("...but he was still able to eat you")
                print_pause("Mission failed")
                p_info(total_score, coins, inventory)
                print_pause("Enter 1 to restart the mission")
                print_pause(
                    "Enter 2 to quit the game PROGRESS WILL NOT BE SAVED IF YOU QUIT"
                )
                visits = 0
                choice = check_input(2)
                if choice == 1:
                    continue
                else:
                    quit()
            else:
                print_pause("The dragon thanks you and says that he will wait for you")
                p_info(total_score, coins, inventory)
                print_pause("Enter 1 to go to the witch")
                print_pause("Enter 2 to go to the magic shop")
                choice = check_input(2)
                if choice == 1:
                    total_score = witch(
                        visits,
                        coins,
                        total_score,
                        goal_item,
                        needed_coins,
                        mission_items,
                        inventory,
                    )
                    break
                else:
                    coins, total_score = shop(
                        visits,
                        coins,
                        total_score,
                        goal_item,
                        needed_coins,
                        mission_items,
                        inventory,
                    )
                    break
        else:
            print_pause("You are in the volcano.")
            if "Fire potion" in inventory:
                inventory = []
                print_pause("The dragon thanks you for helping him")
                print_pause("He drinks the potion and is able to breathe fire again.")
                print_pause("The dragon mission has been completed")
                print_pause("you are going back to the witch now")
                total_score += 1
                visits = 0
                current_mission = ""
                p_info(total_score, coins, inventory)
                break
            else:
                print_pause("You are in the volcano.")
                print_pause("but you do not have the fire potion yet...")
                print_pause("...so there is nothing for you to do here")
                p_info(total_score, coins, inventory)
                print_pause("Enter 1 to go to the witch")
                print_pause("Enter 2 to go to the magic shop")
                choice = check_input(2)
                if choice == 1:
                    total_score = witch(
                        visits,
                        coins,
                        total_score,
                        goal_item,
                        needed_coins,
                        mission_items,
                        inventory,
                    )
                    break
                else:
                    coins, total_score = shop(
                        visits,
                        coins,
                        total_score,
                        goal_item,
                        needed_coins,
                        mission_items,
                        inventory,
                    )
                    break
    return total_score


def knight(
    visits, coins, total_score, goal_item, needed_coins, mission_items, inventory
):
    while True:
        if visits == 0:
            coins = 0
            visits += 1
            print_pause("You are in the tower of guards.")
            print_pause("You see an upset knight. You ask what is wrong")
            print_pause("He tells you that his sword was broken by an ogre")
            print_pause("He wants a new one that would never break")
            print_pause("He asks if you know someone who can help")
            print_pause("Enter 1 to tell him about the witch")
            print_pause("Enter 2 to tell him you can help")
            choice = check_input(2)
            if choice == 1:
                print_pause("You forgot that people in the kingdom hate witches.")
                print_pause("The Knight only had his broken sword...")
                print_pause("...but it was still sharp enough to hurt you.")
                print_pause("Mission failed")
                p_info(total_score, coins, inventory)
                print_pause("Enter 1 to restart the mission")
                print_pause(
                    "Enter 2 to quit the game PROGRESS WILL NOT BE SAVED IF YOU QUIT"
                )
                visits = 0
                choice = check_input(2)
                if choice == 1:
                    continue
                else:
                    quit()
            else:
                print_pause("The knight thanks you and says that he will wait for you")
                print_pause("Enter 1 to go to the witch")
                print_pause("Enter 2 to go to the magic shop")
                choice = check_input(2)
                if choice == 1:
                    total_score = witch(
                        visits,
                        coins,
                        total_score,
                        goal_item,
                        needed_coins,
                        mission_items,
                        inventory,
                    )
                    break
                else:
                    coins, total_score = shop(
                        visits,
                        coins,
                        total_score,
                        goal_item,
                        needed_coins,
                        mission_items,
                        inventory,
                    )
                    break
        else:
            print_pause("You are in the tower of guards.")
            if "Enchanted sword" in inventory:
                inventory = []
                print_pause("The knight thanks you for helping him.")
                print_pause("He likes the new sword.")
                print_pause("He says he is sure it would never break.")
                print_pause("The knight mission has been completed")
                print_pause("you are going back to the witch now")
                total_score += 1
                visits = 0
                current_mission = ""
                p_info(total_score, coins, inventory)
                break
            else:
                print_pause("You are in the tower of guards.")
                print_pause("but you do not have the enchanted sword yet...")
                print_pause("...so there is nothing for you to do here")
                p_info(total_score, coins, inventory)
                print_pause("Enter 1 to go to the witch")
                print_pause("Enter 2 to go to the magic shop")
                choice = check_input(2)
                if choice == 1:
                    total_score = witch(
                        visits,
                        coins,
                        total_score,
                        goal_item,
                        needed_coins,
                        mission_items,
                        inventory,
                    )
                    break
                else:
                    coins, total_score = shop(
                        visits,
                        coins,
                        total_score,
                        goal_item,
                        needed_coins,
                        mission_items,
                        inventory,
                    )
                    break
    return total_score


def spider(
    visits, coins, total_score, goal_item, needed_coins, mission_items, inventory
):
    while True:
        if visits == 0:
            coins = 0
            visits += 1
            print_pause("You are in the mountain cave.")
            print_pause(
                "You see a giant spider who is very upset. You ask what is wrong"
            )
            print_pause(
                "She tells you that she is very hungry because her web is not sticky anymore."
            )
            print_pause(
                "She tells you she borrowed a magic wand from a fairy to fix it... but it did not work"
            )
            print_pause("She asks if you know someone who can help")
            print_pause("Enter 1 to tell her about the witch")
            print_pause("Enter 2 to tell her you can help")
            choice = check_input(2)
            if choice == 1:
                print_pause("You forgot that people in the kingdom hate witches.")
                print_pause("The spider was very hungry...")
                print_pause("...so she decided to eat you")
                print_pause("Mission failed")
                p_info(total_score, coins, inventory)
                print_pause("Enter 1 to restart the mission")
                print_pause(
                    "Enter 2 to quit the game PROGRESS WILL NOT BE SAVED IF YOU QUIT"
                )
                visits = 0
                choice = check_input(2)
                if choice == 1:
                    continue
                else:
                    quit()
            else:
                print_pause("The spider thanks you and says that she will wait for you")
                p_info(total_score, coins, inventory)
                print_pause("Enter 1 to go to the witch")
                print_pause("Enter 2 to go to the magic shop")
                choice = check_input(2)
                if choice == 1:
                    total_score = witch(
                        visits,
                        coins,
                        total_score,
                        goal_item,
                        needed_coins,
                        mission_items,
                        inventory,
                    )
                    break
                else:
                    coins, total_score = shop(
                        visits,
                        coins,
                        total_score,
                        goal_item,
                        needed_coins,
                        mission_items,
                        inventory,
                    )
                    break
        else:
            print_pause("You are in the mountain cave.")
            if "Enchanted spider silk" in inventory:
                inventory = []
                print_pause("The spider thanks you for helping her")
                print_pause("She likes the new silk.")
                print_pause(
                    "she says she will turn it into a web now so it catches insects."
                )
                print_pause("The spider mission has been completed")
                print_pause("you are going back to the witch now")
                total_score += 1
                visits = 0
                current_mission = ""
                p_info(total_score, coins, inventory)
                break
            else:
                print_pause("You are in the mountain cave.")
                print_pause("but you do not have the enchanted spider silk yet...")
                print_pause("...so there is nothing for you to do here")
                p_info(total_score, coins, inventory)
                print_pause("Enter 1 to go to the witch")
                print_pause("Enter 2 to go to the magic shop")
                choice = check_input(2)
                if choice == 1:
                    total_score = witch(
                        visits,
                        coins,
                        total_score,
                        goal_item,
                        needed_coins,
                        mission_items,
                        inventory,
                    )
                    break
                else:
                    coins, total_score = shop(
                        visits,
                        coins,
                        total_score,
                        goal_item,
                        needed_coins,
                        mission_items,
                        inventory,
                    )
                    break
    return total_score


def princess(
    visits, coins, total_score, goal_item, needed_coins, mission_items, inventory
):
    while True:
        if visits == 0:
            coins = 0
            visits += 1
            print_pause("You are in the royal palace.")
            print_pause("You see a crying princess. You ask what is wrong")
            print_pause(
                "She tells you that she lost her crown while running away from a dragon"
            )
            print_pause("She wants a new one that she will never lose again")
            print_pause("She asks if you know someone who can help")
            print_pause("Enter 1 to tell her about the witch")
            print_pause("Enter 2 to tell her you can help")
            choice = check_input(2)
            if choice == 1:
                print_pause("You forgot that people in the kingdom hate witches.")
                print_pause("The princess called for the guards...")
                print_pause(
                    "...and you spent the rest of your life in the royal prison"
                )
                print_pause("Mission failed")
                p_info(total_score, coins, inventory)
                print_pause("Enter 1 to restart the mission")
                print_pause(
                    "Enter 2 to quit the game PROGRESS WILL NOT BE SAVED IF YOU QUIT"
                )
                visits = 0
                choice = check_input(2)
                if choice == 1:
                    continue
                else:
                    quit()
            else:
                print_pause(
                    "The princess thanks you and says that she will wait for you"
                )
                print_pause("Enter 1 to go to the witch")
                print_pause("Enter 2 to go to the magic shop")
                choice = check_input(2)
                if choice == 1:
                    total_score = witch(
                        visits,
                        coins,
                        total_score,
                        goal_item,
                        needed_coins,
                        mission_items,
                        inventory,
                    )
                    break
                else:
                    coins, total_score = shop(
                        visits,
                        coins,
                        total_score,
                        goal_item,
                        needed_coins,
                        mission_items,
                        inventory,
                    )
                    break
        else:
            print_pause("You are in the royal palace.")
            if "Magic crown" in inventory:
                inventory = []
                print_pause("The princess thanks you for helping her")
                print_pause("She likes the new crown.")
                print_pause("she says she is sure she will never lose it now.")
                print_pause("The princess mission has been completed")
                print_pause("you are going back to the witch now")
                total_score += 1
                visits = 0
                current_mission = ""
                p_info(total_score, coins, inventory)
                break
            else:
                print_pause("You are in the royal palace.")
                print_pause("but you do not have the magic crown yet...")
                print_pause("...so there is nothing for you to do here")
                p_info(total_score, coins, inventory)
                print_pause("Enter 1 to go to the witch")
                print_pause("Enter 2 to go to the magic shop")
                choice = check_input(2)
                if choice == 1:
                    total_score = witch(
                        visits,
                        coins,
                        total_score,
                        goal_item,
                        needed_coins,
                        mission_items,
                        inventory,
                    )
                    break
                else:
                    coins, total_score = shop(
                        visits,
                        coins,
                        total_score,
                        goal_item,
                        needed_coins,
                        mission_items,
                        inventory,
                    )
                    break
    return total_score


def check_mission(visits, coins, total_score, mission_items, inventory):
    if current_mission == "fairy":
        goal_item = "Magic wand"
        needed_coins = 75
        total_score = fairy(
            visits,
            coins,
            total_score,
            goal_item,
            needed_coins,
            mission_items,
            inventory,
        )
    elif current_mission == "ogre":
        goal_item = "Magic bandage"
        needed_coins = 90
        total_score = ogre(
            visits,
            coins,
            total_score,
            goal_item,
            needed_coins,
            mission_items,
            inventory,
        )
    elif current_mission == "knight":
        goal_item = "Enchanted sword"
        needed_coins = 85
        total_score = knight(
            visits,
            coins,
            total_score,
            goal_item,
            needed_coins,
            mission_items,
            inventory,
        )
    elif current_mission == "dragon":
        goal_item = "Fire potion"
        needed_coins = 90
        total_score = dragon(
            visits,
            coins,
            total_score,
            goal_item,
            needed_coins,
            mission_items,
            inventory,
        )
    elif current_mission == "spider":
        goal_item = "Enchanted spider silk"
        needed_coins = 45
        total_score = spider(
            visits,
            coins,
            total_score,
            goal_item,
            needed_coins,
            mission_items,
            inventory,
        )
    else:
        goal_item = "Magic crown"
        needed_coins = 120
        total_score = princess(
            visits,
            coins,
            total_score,
            goal_item,
            needed_coins,
            mission_items,
            inventory,
        )
    if total_score == 3:
        print_pause("The witch congratulates you on finishing the last mission")
        print_pause("She says you are the best assistant she has ever had")
        print_pause("She allows you to leave and takes you back to the normal world")
        print_pause("You are finally able to go to your physics exam")
        print_pause("The end")
        print_pause("Enter 1 to play again")
        print_pause("Enter 2 to quit")
        choice = check_input(2)
        if choice == 1:
            play = "y"
        else:
            play = "n"
    else:
        play = "y"
    return total_score, play


while play == "y":
    # resetting variables at the start of every game:
    total_score = 0
    missions = list()
    coins = 0
    needed_coins = (
        0  # these are the coins needed for a certain mission. see check_mission()
    )
    person = ""
    inventory = list()
    # people's names alone are stored in a list while the places corresponding to them are stored with the in a dictionary/object at the top of the code:
    people = ["fairy", "ogre", "knight", "dragon", "spider", "princess"]
    goal_item = ""  # this is the item the person needs
    mission_items = (
        list()
    )  # required items of the current mission only. you can write this as: required_items[current_mission]
    current_mission = ""
    choice_1 = ""
    choice = 0
    visits = 0  # this is the number of times the player has visited the place
    # setting the missions:
    missions = pick_missions(people)
    print_pause(
        "On your way to your physics exam, you fall into a trap made by a witch"
    )
    print_pause("She kidnaps you and takes you into a strange world")
    print_pause("she tells you that she requires a human assistant")
    print_pause(
        "because people in the kingdom do not like witches, but she needs a job"
    )
    print_pause("She will let you leave after you help three people in the kingdom")
    print_pause("Every time you complete a mission you get a point.")
    print_pause("when you score three points, you can leave.")
    p_info(total_score, coins, inventory)
    print_pause(f"Enter 1 to invistigate in {places[missions[0]]}")
    print_pause(f"Enter 2 to invistigate in {places[missions[1]]}")
    print_pause(f"Enter 3 to invistigate in {places[missions[2]]}")
    choice = check_input(3)
    if choice == 1:
        current_mission = missions[0]
        mission_items = required_items[missions[0]]
        missions.pop(0)
    elif choice == 2:
        current_mission = missions[1]
        mission_items = required_items[missions[1]]
        missions.pop(1)
    else:
        current_mission = missions[2]
        mission_items = required_items[missions[2]]
        missions.pop(2)
    total_score, play = check_mission(
        visits, coins, total_score, mission_items, inventory
    )
    inventory = []
    print_pause("The witch congratulates you on finishing the first mission")
    print_pause("She says you are ready for the next one")
    p_info(total_score, coins, inventory)
    print_pause(f"Enter 1 to invistigate in {places[missions[0]]}")
    print_pause(f"Enter 2 to invistigate in {places[missions[1]]}")
    choice = check_input(2)
    if choice == 1:
        current_mission = missions[0]
        mission_items = required_items[missions[0]]
        missions.pop(0)
    else:
        current_mission = missions[1]
        mission_items = required_items[missions[1]]
        missions.pop(1)
    total_score, play = check_mission(
        visits, coins, total_score, mission_items, inventory
    )
    inventory = []
    print_pause("The witch congratulates you on finishing the second mission")
    print_pause("She says you are ready for the next one")
    p_info(total_score, coins, inventory)
    print_pause(f"Enter 1 to invistigate in {places[missions[0]]}")
    print_pause(f"Enter 2 to quit PROGRESS WILL NOT BE SAVED")
    choice = check_input(2)
    if choice == 1:
        current_mission = missions[0]
        mission_items = required_items[missions[0]]
        missions.pop(0)
    else:
        quit()
    total_score, play = check_mission(
        visits, coins, total_score, mission_items, inventory
    )
    inventory = []

print("Thank you for playing")
