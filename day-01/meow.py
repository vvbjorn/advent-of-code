import sys


def get_input():
    with open(sys.argv[1], "r") as f:
        content = f.read()

    return content


def puzzle(input):
    dial = 50
    code_part_1 = 0
    code_part_2 = 0

    for line in input.splitlines():
        dir = line[0]
        delta = int(line[1:])

        match dir:
            case "L":
                for step in range(delta):
                    dial = (dial - 1) % 100
                    if dial == 0:
                        code_part_2 += 1

                if dial == 0:
                    code_part_1 += 1
            case "R":
                for step in range(delta):
                    dial = (dial + 1) % 100
                    if dial == 0:
                        code_part_2 += 1

                if dial == 0:
                    code_part_1 += 1
            case _:
                print(f"Invalid direction: {dir}")

    return code_part_1, code_part_2


def main():
    if len(sys.argv) < 2:
        print("Not enough args")
        print(f"Usage: {sys.argv[0]} <input file>")
        exit(1)

    input = get_input()
    (answer_part_1, answer_part_2) = puzzle(input)

    print(f"Part 1: {answer_part_1}")
    print(f"Part 2: {answer_part_2}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Goodbye!")
