import random


raw_list = ['Alice', 'bob', 'Charlie', 'dylan',
            'Emma', 'Gregory', 'john', 'kevin', 'Liam']

cap_list = [name.capitalize() for name in raw_list]
less_list = [name for name in raw_list if name[0].isupper()]
scores: dict[str, int] = {name: random.randint(1, 1000) for name in cap_list}

average = round(sum(scores.values()) / len(scores), 2)

high_scr: dict[str, int] = {
    name: score for name, score in scores.items() if score > average}

print("=== Game Data Alchemist ===\n")
print(f"Initial list of players: {raw_list}")
print(f"New list with all names capitalized: {cap_list}")
print(f"New list of capitalized names only: {less_list}")
print(f"Score dict: {scores}")
print(f"Score average is {average}")
print(f"High scores: {high_scr}")
