import sys


def get_input():
    with open(sys.argv[1], "r") as file:
        content = file.read().strip()

    return content


def puzzle(input_str):
    largest_area = 0
    tile_coords = []

    for line in input_str.splitlines():
        coords = line.split(",")
        x = int(coords[0])
        y = int(coords[1])
        tile_coords.append((x, y))

    for tile in tile_coords:
        print(tile)

    return largest_area, None


def main():
    if len(sys.argv) < 2:
        print("Not enough args")
        print(f"Usage: {sys.argv[0]} <input file>")
        exit(1)

    input_str = get_input()
    (answer_part_1, answer_part_2) = puzzle(input_str)

    print(f"Part 1: {answer_part_1}")
    print(f"Part 2: {answer_part_2}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Goodbye!")
