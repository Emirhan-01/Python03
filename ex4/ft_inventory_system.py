from sys import argv

print("\n=== Inventory System Analysis ===\n")

if len(argv) == 1:
    print("\033[4mNo arguments provided!\033[0m\n")
    raise SystemExit("Usage: python3 ft_inventory_system.py "
                     "sword:1 potion:5 ...")

arguments: list[str] = argv[1:]
inventory: dict[str, int] = {}

for arg in arguments:
    try:
        key, value = arg.split(":")
    except Exception:
        print(f">>> \033[4mError - invalid parameter '{arg}'\033[0m\n")
        continue

    if not key and value:
        print(f">>> \033[4mError - invalid parameter '{arg}'\033[0m\n")
        continue

    if key in inventory:
        print(f">> Redundant item '\033[4m{key}\033[0m' - discarding\n")
        continue

    try:
        qty = int(value)
        if qty <= 0:
            raise ValueError("quantity must be greater than zero")
        inventory[key] = qty
    except ValueError as e:
        print(f">>> Quantity \033[4merror\033[0m for '{key}':"
              f" \033[4m{e}\033[0m\n")

if not inventory:
    raise SystemExit("\033[4mNo valid inventory items to process!\033[0m\n"
                     "\nUsage: python3 ft_inventory_system.py "
                     "sword:1 potion:5 ...")

print(f">> Got inventory:\n{inventory}\n")
print(f">> Item list:\n{list(inventory.keys())}\n")

if inventory:
    total_value = sum(inventory.values())
    print(f">> Total quantity of the {len(inventory)} items: {total_value}\n")

    for item, piece in inventory.items():
        percentage = (piece / total_value) * 100
        print(f"--> Item \033[4m{item}\033[0m represents"
              f" {round(percentage, 1)}%")

    most_abu = max(inventory, key=lambda k: inventory[k])
    least_abu = min(inventory, key=lambda k: inventory[k])

    print(f"\n>> Item most abundant: {most_abu} "
          f"with quantity {inventory[most_abu]}")

    print(f">> Item least abundant: {least_abu} "
          f"with quantity {inventory[least_abu]}")

    inventory["magic_cat"] = 42
    print(f"\n>> Updated inventory:\n{inventory}")
