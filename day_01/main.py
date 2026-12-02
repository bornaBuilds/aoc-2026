"""Day 1: Dusty Shed

Run with real input:     python day_01/main.py
Run with example input:  python day_01/main.py -t
"""

import sys
import time
from pathlib import Path
from tokenize import Number
# import itertools
# import operator
from collections import Counter

HERE = Path(__file__).parent


def parse(text: str):
    return text.strip().splitlines()

# def most_common(list):
#     sorted_list = sorted((x, i) for i, x in enumerate(list))

#     groups = itertools.groupby(sorted_list, key=operator.itemgetter(0))

#     def _auxfun(g):
#         item, iterable = g
#         count = 0
#         min_index = len(list)

#         for _, where in iterable:
#             count += 1
#             min_index = min(min_index, where)

#         return count, -min_index

#     return max(groups, key=_auxfun)[0]

def most_common_n_numbers(nums: list[int], n: int) -> list[int]:
    x = Counter(nums)
    y = x.most_common(n)

    return [i[0] for i in y]

def mult_list(num_list: list[int]) -> int:
    res = 1

    for num in num_list:
        res = res * num

    return res

def part_1(data):
    # print("data original", data)

    numbers_list = []

    for num in data:
        casted_num = int(num)
        numbers_list.append(casted_num)

    # print("numbers", numbers_list)

    # print ("most common", most_common(numbers_list))

    first_3_common_numbers = most_common_n_numbers(numbers_list, 3)

    # print('First 3 most common numbers: ', first_3_common_numbers)

    result = mult_list(first_3_common_numbers)

    return result


def part_2(data):
    return None


def input_path(part: int, test: bool) -> Path:
    if not test:
        return HERE / "input.txt"
    # Part 2 sometimes has its own example; use it if you've created this file.
    part_2_example = HERE / "test-input-2.txt"
    if part == 2 and part_2_example.exists():
        return part_2_example
    return HERE / "test-input.txt"


def main() -> None:
    test = "-t" in sys.argv or "--test" in sys.argv

    for part, solve in ((1, part_1), (2, part_2)):
        path = input_path(part, test)
        text = path.read_text() if path.exists() else ""
        if not text.strip():
            print(f"Part {part}: {path.name} is empty, paste the input in first")
            continue

        # Parse fresh for each part so part 1 can't mutate part 2's data.
        start = time.perf_counter()
        answer = solve(parse(text))
        ms = (time.perf_counter() - start) * 1000
        print(f"Part {part}: {answer}  ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
