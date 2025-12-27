import sys


def get_input():
    with open(sys.argv[1], "r") as file:
        content = file.read().strip()

    return content


def puzzle(input_str):
    output_joltage = 0

    for line in input_str.splitlines():
        high = 0
        high_i = 0
        next_high = 0
        next_high_i = 0
        i = 0

        for char in line:
            battery = int(char)

            if battery > high and i + 1 != len(line):
                high = battery
                high_i = i
                if next_high_i < high_i:
                    next_high = 0
                    next_high_i = 0
            elif battery > next_high:
                next_high = battery
                next_high_i = i

            i += 1

        output_joltage += high * 10 + next_high

    return output_joltage, None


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
