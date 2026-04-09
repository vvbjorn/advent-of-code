import sys


def get_input():
    with open(sys.argv[1], "r") as file:
        content = file.read().strip()

    return content


def check_valid_rolls(first_line, second_line, third_line, i, n_lines):
    valid_rolls = 0
    n = len(first_line)
    j = 0

    if i == 0:
        print("first line")
        return 0
    elif i == 1:
        print("second line")
        for roll in first_line:
            if roll:
                rolls = 0

                if j == 0:
                    if first_line[j + 1]:
                        rolls += 1
                    if second_line[j]:
                        rolls += 1
                    if second_line[j + 1]:
                        rolls += 1
                elif j == n - 1:
                    if first_line[j - 1]:
                        rolls += 1
                    if second_line[j]:
                        rolls += 1
                    if second_line[j - 1]:
                        rolls += 1
                else:
                    if first_line[j - 1]:
                        rolls += 1
                    if first_line[j + 1]:
                        rolls += 1
                    if second_line[j - 1]:
                        rolls += 1
                    if second_line[j]:
                        rolls += 1
                    if second_line[j + 1]:
                        rolls += 1

                print(f"Index: {j + 1} - Rolls: {rolls}")
                if rolls < 4:
                    valid_rolls += 1

            j += 1
    elif i == n_lines:
        print("last line")
        for roll in second_line:
            if roll:
                rolls = 0

                if j == 0:
                    if second_line[j]:
                        rolls += 1
                    if second_line[j + 1]:
                        rolls += 1
                    if third_line[j + 1]:
                        rolls += 1
                elif j == n - 1:
                    if second_line[j]:
                        rolls += 1
                    if second_line[j - 1]:
                        rolls += 1
                    if third_line[j - 1]:
                        rolls += 1
                else:
                    if second_line[j - 1]:
                        rolls += 1
                    if second_line[j]:
                        rolls += 1
                    if second_line[j + 1]:
                        rolls += 1
                    if third_line[j - 1]:
                        rolls += 1
                    if third_line[j + 1]:
                        rolls += 1

                print(f"Index: {j + 1} - Rolls: {rolls}")
                if rolls < 4:
                    valid_rolls += 1

            j += 1
    else:
        print("mid line")
        for roll in second_line:
            if roll:
                rolls = 0

                if j == 0:
                    if first_line[j]:
                        rolls += 1
                    if first_line[j + 1]:
                        rolls += 1
                    if second_line[j + 1]:
                        rolls += 1
                    if third_line[j]:
                        rolls += 1
                    if third_line[j + 1]:
                        rolls += 1
                elif j == n - 1:
                    if first_line[j - 1]:
                        rolls += 1
                    if first_line[j]:
                        rolls += 1
                    if second_line[j - 1]:
                        rolls += 1
                    if third_line[j - 1]:
                        rolls += 1
                    if third_line[j]:
                        rolls += 1
                else:
                    if first_line[j - 1]:
                        rolls += 1
                    if first_line[j]:
                        rolls += 1
                    if first_line[j + 1]:
                        rolls += 1
                    if second_line[j - 1]:
                        rolls += 1
                    if second_line[j + 1]:
                        rolls += 1
                    if third_line[j - 1]:
                        rolls += 1
                    if third_line[j]:
                        rolls += 1
                    if third_line[j + 1]:
                        rolls += 1

                print(f"Index: {j + 1} - Rolls: {rolls}")
                if rolls < 4:
                    valid_rolls += 1

            j += 1

    print(f"VALID ROLLS FOR {i}: {valid_rolls}")
    return valid_rolls


def puzzle(input_str):
    first_line = []
    second_line = []
    third_line = []
    i = 0
    n_lines = input_str.count("\n")
    rolls_of_paper = 0
    print(n_lines)

    for line in input_str.splitlines():
        if i > 2:
            match i % 3:
                case 0:
                    first_line.clear()
                case 1:
                    second_line.clear()
                case 2:
                    third_line.clear()

        for char in line:
            match char:
                case ".":
                    match i % 3:
                        case 0:
                            first_line.append(False)
                        case 1:
                            second_line.append(False)
                        case 2:
                            third_line.append(False)
                case "@":
                    match i % 3:
                        case 0:
                            first_line.append(True)
                        case 1:
                            second_line.append(True)
                        case 2:
                            third_line.append(True)
                case _:
                    print(f"Error: unknown character: {char}")

        print(first_line, second_line, third_line)
        rolls_of_paper += check_valid_rolls(
            first_line, second_line, third_line, i, n_lines
        )

        i += 1

    return rolls_of_paper, None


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
