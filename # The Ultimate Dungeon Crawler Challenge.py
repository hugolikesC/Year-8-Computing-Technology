# The Ultimate Dungeon Crawler Challenge.pdfThe Ultimate Dungeon Crawler Challenge 
import time
import random
import math
import os

player_inventory = {"Gold": 0, "Health Potions": 2}

def dramatic_print(text):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(0.05)
    print()

start_time = time.time()
dramatic_print("Welcome to the Ultimate Dungeon Crawler!")

def clear_screen():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

def roll_dice(sides):
    return random.randint(1, sides)

def display_health(name, current_hp, max_hp):
    if current_hp < 0:
        current_hp = 0
    bar_length = int((current_hp / max_hp) * 10)
    health_bar = "#" * bar_length
    print(f"{name}: [{health_bar}] {current_hp}/{max_hp}")

def drink_potion(current_hp, max_hp):
    missing_health = max_hp - current_hp
    healing = (missing_health * 0.15) + 20
    return math.ceil(healing)

player_hp = 50
player_max = 50
boss_hp = 100
boss_max = 100

while player_hp > 0 and boss_hp > 0:
    clear_screen()
    display_health("Hero", player_hp, player_max)
    display_health("Boss", boss_hp, boss_max)

    valid_input = False
    while not valid_input:
        try:
            choice = int(input("Enter 1 to Attack or 2 to Heal: "))
            if choice == 1 or choice == 2:
                valid_input = True
            else:
                print("Invalid choice. Please enter 1 or 2.")
        except ValueError:
            print("Invalid text. Please enter a number.")

    if choice == 1:
        damage = roll_dice(20)
        boss_hp -= damage
        print(f"You attacked the boss for {damage} damage!")
    elif choice == 2:
        if player_inventory["Health Potions"] > 0:
            healed = drink_potion(player_hp, player_max)
            player_hp += healed
            if player_hp > player_max:
                player_hp = player_max
            player_inventory["Health Potions"] -= 1
            print(f"You drank a potion and healed for {healed} HP!")
        else:
            print("You have no Health Potions left!")

    if boss_hp > 0:
        boss_damage = roll_dice(10)
        player_hp -= boss_damage
        print(f"The boss attacked you for {boss_damage} damage!")

    time.sleep(2.5)

if player_hp > 0:
    print("You defeated the boss! Victory!")
    
    loot_items = ["Gold", "Health Potion", "Epic Sword"]
    loot_weights = [70, 20, 10]
    dropped_item = random.choices(loot_items, weights=loot_weights, k=1)[0]
    
    print(f"The boss dropped: {dropped_item}")
    
    if dropped_item == "Health Potion":
        player_inventory["Health Potions"] += 1
    else:
        if dropped_item not in player_inventory:
            player_inventory[dropped_item] = 0
        player_inventory[dropped_item] += 1
        
    print("Updated Inventory:")
    print(player_inventory)
else:
    print("You were defeated by the boss. Game Over.")

end_time = time.time()
duration = end_time - start_time
print(f"Speed-run time: {round(duration, 2)} seconds")
