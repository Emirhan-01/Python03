from math import sqrt


def get_player_pos() -> tuple[float, float, float]:
    while True:
        string = input("Enter new coordinates as floats in format 'x,y,z' : ")
        values = string.split(",")

        if len(values) != 3:
            print("Invalid syntax")
            continue

        try:
            x = float(values[0].strip())
            y = float(values[1].strip())
            z = float(values[2].strip())
            return (x, y, z)

        except ValueError as e:
            in_value: str = str(e).split(":")[-1].strip()
            print(f"Error on parameter '{in_value}': "
                  f"could not convert strings to float: '{in_value}'")


def main() -> None:
    try:
        print("=== Game Coordinate System ===")

        print("\nGet a first set of coordinate")
        x1, y1, z1 = get_player_pos()
        print(f"Got a first tuple: ({x1}, {y1}, {z1})")
        print(f"It includes: X={x1}, Y={y1}, Z={z1}")
        dis_center: float = sqrt(x1**2 + y1**2 + z1**2)
        print(f"Distance to center: {round(dis_center, 4)}")

        print("\nGet a second set of coordinates")
        x2, y2, z2 = get_player_pos()
        dis_btween: float = sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)
        print(f"Distance between the 2 sets of coordinates: "
              f"{round(dis_btween, 4)}")
    except EOFError:
        print("\n--> Program aborted... ")


if __name__ == "__main__":
    main()
