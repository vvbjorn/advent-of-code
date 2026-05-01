import sys


def get_input():
    with open(sys.argv[1], "r") as file:
        content = file.read().strip()

    return content


def safe_index(s, i):
    try:
        return s[i]
    except IndexError:
        return ""


def puzzle(input_str):
    worksheet_sum_part_1 = 0
    worksheet_sum_part_2 = 0
    first_line = []
    second_line = []
    third_line = []
    fourth_line = []
    i = 0
    j = 0

    for line in input_str.splitlines():
        for char in line.split(" "):
            if char == "":
                continue

            match i:
                case 0:
                    first_line.append(char)
                case 1:
                    second_line.append(char)
                case 2:
                    third_line.append(char)
                case 3:
                    fourth_line.append(char)
                case 4:
                    match char:
                        case "+":
                            worksheet_sum_part_1 += (
                                int(first_line[j])
                                + int(second_line[j])
                                + int(third_line[j])
                                + int(fourth_line[j])
                            )
                            line_lens = [
                                len(first_line),
                                len(second_line),
                                len(third_line),
                                len(fourth_line),
                            ]
                            rtl_problem = []
                            for k in range(max(line_lens)):
                                res = (
                                    safe_index(first_line[j], -k - 1)
                                    + safe_index(second_line[j], -k - 1)
                                    + safe_index(third_line[j], -k - 1)
                                    + safe_index(fourth_line[j], -k - 1)
                                )
                                if res != "":
                                    rtl_problem.append(res)
                            for k in rtl_problem:
                                worksheet_sum_part_2 += int(k)
                        case "*":
                            worksheet_sum_part_1 += (
                                int(first_line[j])
                                * int(second_line[j])
                                * int(third_line[j])
                                * int(fourth_line[j])
                            )
                        case _:
                            print(f"Error: invalid operator: {char}")

                    j += 1
                    if j > 5:
                        exit()
        i += 1

    return worksheet_sum_part_1, worksheet_sum_part_2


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
