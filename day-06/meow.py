import sys


def get_input():
    with open(sys.argv[1], "r") as file:
        content = file.read().strip()

    return content


def puzzle(input_str):
    problem_sum = 0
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
                    first_line.append(int(char))
                case 1:
                    second_line.append(int(char))
                case 2:
                    third_line.append(int(char))
                case 3:
                    fourth_line.append(int(char))
                case 4:
                    match char:
                        case "+":
                            problem_sum += first_line[j] + second_line[j] + third_line[j] + fourth_line[j]
                        case "*":
                            problem_sum += first_line[j] * second_line[j] * third_line[j] * fourth_line[j]
                        case _:
                            print(f"Error: invalid operator: {char}")
                    
                    j += 1
        i += 1

    return problem_sum, None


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
