import random


achievement = ['Crafting Genius', 'World Savior', 'Maste Explorer',
               'Collector Supreme', 'Untouchable', 'Boss Slayer',
               'Strategist', 'Unstoppable', 'Speed Runner', 'Survivor',
               'Treasure Hunter', 'First Steps', 'Sharp Mind']


def gen_player_ach() -> set[str]:
    i = random.randint(1, len(achievement))
    return set(random.sample(list(achievement), i))


players: dict[str, set[str]] = {
    "Alice": gen_player_ach(),
    "Bob": gen_player_ach(),
    "Charlie": gen_player_ach(),
    "Dylan": gen_player_ach(),
}

all_dist: set[str] = set.union(*players.values())
common: set[str] = set.intersection(*players.values())


def has_ach(name: str) -> set[str]:
    other_ach: set[str] = set()
    for p_name, ach in players.items():
        if p_name != name:
            other_ach.update(ach)
    return players[name].difference(other_ach)


def missing(name: str) -> set[str]:
    return all_dist.difference(players[name])


print("=== Achievement Tracker System ===\n")

print(f"Player Alice: {players['Alice']}")
print(f"Player Bob: {players['Bob']}")
print(f"Player Charlie: {players['Charlie']}")
print(f"Player Dylan: {players['Dylan']}\n")

print(f"All distinct achievements: {all_dist}\n")
print(f"Common achievements: {common}\n")

print(f"Only Alice has: {has_ach('Alice')}")
print(f"Only Bob has: {has_ach('Bob')}")
print(f"Only Charlie has: {has_ach('Charlie')}")
print(f"Only Dylan has: {has_ach('Dylan')}\n")

print(f"Alice is missing: {missing('Alice')}")
print(f"Bob is missing: {missing('Bob')}")
print(f"Charlie is missing: {missing('Charlie')}")
print(f"Dylan is missing: {missing('Dylan')}")
