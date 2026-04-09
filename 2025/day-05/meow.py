import sys


def get_input():
    with open(sys.argv[1], "r") as file:
        content = file.read().strip()

    return content


def puzzle(input_str):
    input_fresh_id_ranges = []
    fresh_id_ranges = []
    fresh_ingredient_ids = 0
    fresh_ingredient_ids_num = 0
    parsing_id_ranges = True

    for line in input_str.splitlines():
        if line == "":
            parsing_id_ranges = False

            for id_range_str_1 in input_fresh_id_ranges:
                for id_range_str_2 in input_fresh_id_ranges:
                    id_range_1 = id_range_str_1.split("-")
                    first_id_1 = int(id_range_1[0])
                    last_id_1 = int(id_range_1[1])
                    id_range_2 = id_range_str_2.split("-")
                    first_id_2 = int(id_range_2[0])
                    last_id_2 = int(id_range_2[1])

                    print(id_range_1, id_range_2)

            continue

        if parsing_id_ranges:
            input_fresh_id_ranges.append(line)
        else:
            num = int(line)

            valid = False
            for id_range_str in fresh_id_ranges:
                id_range = id_range_str.split("-")
                first_id = int(id_range[0])
                last_id = int(id_range[1])

                if num >= first_id and num <= last_id:
                    valid = True
                    break

            if valid:
                fresh_ingredient_ids += 1

    return fresh_ingredient_ids, fresh_ingredient_ids_num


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
