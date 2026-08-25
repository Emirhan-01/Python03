from sys import argv

print("=== Inventory System Analysis ===")

arguments: list[str] = argv[1:]
inventory: dict[str, int] = {}

for arg in arguments:
    try:
        key, value = arg.split(":")
    except Exception:
        print(f"Error - invalid parameter '{arg}'")
        continue

    if key in inventory:
        print(f"Redundant item '{key}' - discarding")
        continue

    try:
        inventory[key] = int(value)
    except ValueError as e:
        print(f"Quantity error for '{key}': {e}")

print(f"Got inventory: {inventory}")
print(f"Item list: {list(inventory.keys())}")

if inventory:
    total_value = sum(inventory.values())
    print(f"Total quantity of the {len(inventory)} items: {total_value}")

    for item, piece in inventory.items():
        percentage = (piece / total_value) * 100
        print(f"Item {item} represents {percentage:.1f}%")

    most_abu = max(inventory, key=inventory.__getitem__)
    least_abu = min(inventory, key=inventory.__getitem__)

    print(f"Item most abundant: {most_abu} "
          f"with quantity {inventory[most_abu]}")

    print(f"Item least abundant: {least_abu} "
          f"with quantity {inventory[least_abu]}")

    inventory["magic_cat"] = 42
    print(f"Updated inventory: {inventory}")
