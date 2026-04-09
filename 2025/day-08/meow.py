import sys
import math
import hashlib


def get_input():
    with open(sys.argv[1], "r") as file:
        content = file.read().strip()

    return content


def calculate_euclidian_distance(coords1, coords2):
    return math.sqrt(
        (coords1[0] - coords2[0]) ** 2
        + (coords1[1] - coords2[1]) ** 2
        + (coords1[2] - coords2[2]) ** 2
    )


def puzzle(input_str):
    junction_boxes = []
    closest_junction_boxes = []
    closest_junction_boxes_sum = 0

    for line in input_str.splitlines():
        coords = line.split(",")
        x = int(coords[0])
        y = int(coords[1])
        z = int(coords[2])
        junction_boxes.append((x, y, z))

    for i, junction_box_1 in enumerate(junction_boxes):
        for j in range(i + 1, len(junction_boxes)):
            junction_box_2 = junction_boxes[j]

            euclidian_distance = calculate_euclidian_distance(
                junction_box_1, junction_box_2
            )

            closest_junction_boxes.append((euclidian_distance, i, j))

        i += 1

    closest_junction_boxes.sort()
    connection_str = str(closest_junction_boxes[0][1]) + "-" + str(closest_junction_boxes[0][2])
    connections = [connection_str]

    for i in range(10 - 1):
        idx_1 = closest_junction_boxes[i][1]
        idx_2 = closest_junction_boxes[1][2]

        # so close

    print(closest_junction_boxes)
    print(connections)

    return None, None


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
