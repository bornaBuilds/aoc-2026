"""Day 2: Fulminating Farmland

Run with real input:     python day_02/main.py
Run with example input:  python day_02/main.py -t
"""

import sys
import time
from itertools import cycle, pairwise
from pathlib import Path

HERE = Path(__file__).parent

REPEATING_PATTERN = ["r", "o", "y", "g", "b", "v"]


def parse(text: str):
    return text.strip()


def get_program_indexes(program: list[str]) -> list[int]:
    stream = enumerate(cycle(REPEATING_PATTERN))

    virtual_indexes = [next(idx for idx, char in stream if char == t) for t in program]

    return virtual_indexes


def get_waypoint_distances(program_path: list[int]) -> list[int]:
    distances = [b - a for a, b in pairwise(program_path)]

    return distances


def add_list(num_list: list[int]) -> int:
    res = 0

    for num in num_list:
        res = res + num

    return res


def part_1(data):

    list_letters = list(data)

    matched_program_path_indexes = get_program_indexes(list_letters)

    final_program_path_indexes = [0] + matched_program_path_indexes

    program_distances = get_waypoint_distances(final_program_path_indexes)

    total_distance = add_list(program_distances)

    return total_distance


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
