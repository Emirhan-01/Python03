from sys import argv

print("=== Inventory System Analysis ===")

arguments: list[str] = argv[1:]
inventory: dict[str, int] = {}

for arg in arguments:
    if ":" not in arg:
        print(f"Error - invalid parameter '{arg}'")
        continue

    key, value = arg.split(":", 1)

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
    total_q = sum(inventory.values())
    print(f"Total quantity of the {len(inventory)} items: {total_q}")

    for item, qty in inventory.items():
        percentage = (qty / total_q) * 100
        print(f"Item {item} represents {percentage:.1f}%")

    most_abundant = max(inventory, key=inventory.__getitem__)
    least_abundant = min(inventory, key=inventory.__getitem__)

    print(
        f"Item most abundant: {most_abundant} "
        f"with quantity {inventory[most_abundant]}"
    )
    print(
        f"Item least abundant: {least_abundant} "
        f"with quantity {inventory[least_abundant]}"
    )

    inventory["magic_item"] = 1
    print(f"Updated inventory: {inventory}")
