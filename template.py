import sys


def get_input():
    with open(sys.argv[1], "r") as f:
        content = f.read()

    return content


def puzzle(input):
    return None, None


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
