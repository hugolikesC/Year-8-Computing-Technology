# python file
import time

message = "Welcome to the adventure..."

for letter in message:
    print(letter, end='', flush=True) # end='' keeps it on the same line
    time.sleep(0.1)

print() # Moves to a new line once finished

# next one
import random

def roll_dice():
    num_dice = int(input("How many dice do you want to roll? "))
    sides = int(input("How many sides on each die? "))
    
    total = 0
    print("Rolls: ", end="")
    
    for i in range(num_dice):
        roll = random.randint(1, sides)
        total += roll
        print(f"[{roll}] ", end="")
    
    print(f"\nTotal Sum: {total}")

roll_dice()

# next one
import random

items = ["Gold", "Health Potion", "Epic Sword"]
# Weights correspond to the percentages (70%, 20%, 10%)
weights = [70, 20, 10]

def monster_defeated():
    # .choices returns a list, so we use [0] to get the single item
    drop = random.choices(items, weights=weights, k=1)[0]
    print(f"The monster dropped: {drop}!")

monster_defeated()

# Module 2
inventory = {"Gold": 50, "Wood": 10}

def add_item(item, quantity):
    if item in inventory:
        inventory[item] += quantity
    else:
        inventory[item] = quantity

def remove_item(item, quantity):
    if item in inventory:
        inventory[item] -= quantity
        # Optional: Prevent negative quantities
        if inventory[item] < 0:
            inventory[item] = 0

# next one 
import math

def calculate_healing(max_health, current_health):
    missing_health = max_health - current_health
    healing_amount = (missing_health * 0.15) + 20
    return math.ceil(healing_amount)

# next one
def generate_status_bar(current_health, max_health):
    hashes = "#" * current_health
    dashes = "-" * (max_health - current_health)
    print(f"Health: [{hashes}{dashes}]")

# Example usage:
generate_status_bar(7, 10) 
# Output: Health: [#######---]

# Module 3
