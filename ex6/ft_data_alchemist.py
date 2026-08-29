import random


raw_list = ['Alice', 'bob', 'Charlie', 'dylan',
            'Emma', 'Gregory', 'john', 'kevin', 'Liam']

cap_list = [name.capitalize() for name in raw_list]
less_list = [name for name in raw_list if name[0].isupper()]
scores: dict[str, int] = {name: random.randint(1, 1000) for name in cap_list}

average = round(sum(scores.values()) / len(scores), 2)

high_scr: dict[str, int] = {
    name: score for name, score in scores.items() if score > average}

print("\n=== Game Data Alchemist ===\n")
print(f">>> Initial list of players:\n{raw_list}\n")
print(f">>> New list with all names capitalized:\n{cap_list}\n")
print(f">>> New list of capitalized names only:\n{less_list}\n")
print(f">>> Score dict:\n{scores}\n")
print(f">>> Score average is \033[4m{average}\033[0m\n")
print(f">>> High scores:\n{high_scr}")
