import random


achievement = ['Crafting Genius', 'World Savior', 'Maste Explorer',
               'Collector Supreme', 'Untouchable', 'Boss Slayer',
               'Strategist', 'Unstoppable', 'Speed Runner', 'Survivor',
               'Treasure Hunter', 'First Steps', 'Sharp Mind']


def gen_player_ach() -> set[str]:
    i = random.randint(1, len(achievement))
    return set(random.sample(list(achievement), i))


player_names: list[str] = ["Alice", "Bob", "Charlie", "Dylan"]
player_achs: list[set[str]] = [
    gen_player_ach(),
    gen_player_ach(),
    gen_player_ach(),
    gen_player_ach()]

all_dist: set[str] = set.union(*player_achs)
common: set[str] = set.intersection(*player_achs)


def has_ach(name: str) -> set[str]:
    idx = player_names.index(name)
    other_ach: set[str] = set()
    for i in range(len(player_names)):
        if i != idx:
            other_ach = other_ach.union(player_achs[i])
    return player_achs[idx].difference(other_ach)


def missing(name: str) -> set[str]:
    idx = player_names.index(name)
    return all_dist.difference(player_achs[idx])


def printer(piece: int) -> None:
    for _ in range(len(player_names)):
        name = str(player_names[_])
        if piece == 0:
            print(f"==> \033[4mPlayer {name}\033[0m: {player_achs[_]}\n")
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
