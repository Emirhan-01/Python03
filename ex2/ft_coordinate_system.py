from math import sqrt

def get_player_pos() -> tuple[float, float, float]:
    while True:
        raw_input: str = input(
            "Enter new coordinates as floats in format 'x,y,z': "
        )
        parts: list[str] = raw_input.split(",")

        if len(parts) != 3:
            print("Invalid syntax")
            continue

        try:
            # Elemanları temizleyip float'a çeviriyoruz
            x: float = float(parts[0].strip())
            y: float = float(parts[1].strip())
            z: float = float(parts[2].strip())
            return (x, y, z)

        except ValueError as e:
            bad_param: str = str(e).split(":")[-1].strip()
            print(
                f"Error on parameter {bad_param}: "
                f"could not convert string to float: {bad_param}"
            )


def main() -> None:
    print("=== Game Coordinate System ===")

    print("\nGet a first set of coordinates")
    x1, y1, z1 = get_player_pos()
    pos1: tuple[float, float, float] = (x1, y1, z1)

    print(f"Got a first tuple: {pos1}")
    print(f"It includes: X={x1}, Y={y1}, Z={z1}")

    dist_center: float = sqrt(x1**2 + y1**2 + z1**2)
    print(f"Distance to center: {round(dist_center, 4)}")

    print("Get a second set of coordinates")
    x2, y2, z2 = get_player_pos()

    dist_between: float = sqrt(
        (x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2
    )
    print(
        "Distance between the 2 sets of coordinates: "
        f"{round(dist_between, 4)}"
    )


if __name__ == "__main__":
    main()
