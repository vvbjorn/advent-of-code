import sys


def get_input():
    with open(sys.argv[1], "r") as file:
        content = file.read().strip()

    return content


def puzzle(input_str):
    invalid_ids_part_1 = 0
    invalid_ids_part_2 = 0

    for ids in input_str.split(","):
        first_and_last = ids.split("-")
        first_id = int(first_and_last[0])
        last_id = int(first_and_last[1])

        for id in range(first_id, last_id + 1):
            id_str = str(id)
            n = len(id_str)

            if n % 2 == 0:
                half = n // 2
                if id_str[half:] == id_str[:half]:
                    invalid_ids_part_1 += id

            if id_str in (id_str + id_str)[1:-1]:
                invalid_ids_part_2 += id

    return invalid_ids_part_1, invalid_ids_part_2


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
