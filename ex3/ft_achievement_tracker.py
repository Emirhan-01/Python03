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
    "Dylan": gen_player_ach()}

all_dist: set[str] = set.union(*players.values())
common: set[str] = set.intersection(*players.values())
player_names = list(players.keys())


def has_ach(name: str) -> set[str]:
    other_ach: set[str] = set()
    for p_name, ach in players.items():
        if p_name != name:
            other_ach.update(ach)
    return players[name].difference(other_ach)


def missing(name: str) -> set[str]:
    return all_dist.difference(players[name])


def printer(piece: int) -> None:
    for _ in range(len(player_names)):
        name = str(player_names[_])
        if piece == 0:
            print(f"==> \033[4mPlayer {name}\033[0m: {players[name]}\n")
        elif piece == 1:
            print(f"--> Only {name} has: {has_ach(name)}")
        elif piece == 2:
            print(f"==> \033[4m{name}\033[0m is missing: {missing(name)}\n")


if __name__ == "__main__":
    print("=== Achievement Tracker System ===\n")

    printer(0)
    print(f"\n>>> All distinct achievements:\n{all_dist}\n")
    print(f">>> Common achievements: {common}\n")
    printer(1)
    print("")
    printer(2)
