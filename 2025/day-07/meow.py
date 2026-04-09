import sys


def get_input():
    with open(sys.argv[1], "r") as file:
        content = file.read().strip()

    return content


def puzzle(input_str):
    beam_split_sum = 0
    timeline_sum = 0
    y = 0
    line_len = len(input_str.split()[0])
    num_lines = input_str.count("\n") + 1
    previous_line = ""

    for line in input_str.splitlines():
        line = list(line)

        if y == 0:
            print("".join(line))
            previous_line = line
            y += 1
            continue
        elif y == 1:
            line[line_len // 2] = "|"
            print("".join(line))
            previous_line = line
            y += 1
            continue

        for x in range(line_len):
            if previous_line[x] == "|":
                if line[x] == ".":
                    line[x] = "|"
                elif line[x] == "^":
                    if line[x - 1] == ".":
                        line[x - 1] = "|"
                        timeline_sum += 1
                    if line[x + 1] == ".":
                        line[x + 1] = "|"
                        timeline_sum += 1
                    beam_split_sum += 1
                elif line[x] != "|":
                    print(f"Error: invalid character: {line[x]}")

        previous_line = line
        y += 1
        print("".join(line))

    return beam_split_sum, timeline_sum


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
