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


def get_program_indexes(program: list[str], skip_first: bool = False) -> list[int]:
    stream = enumerate(cycle(REPEATING_PATTERN))
    if skip_first:
        next(stream)  # Consume (0, 'r') so the first move starts at index 1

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


def maximize_input_order_distance(program: list[str]) -> list[str]:
    remaining = program.copy()
    ordered_program = []

    current_virtual_index = 0

    while remaining:
        best_index = -1
        max_distance = -1
        chosen_next_virtual_index = -1

        for i, letter in enumerate(remaining):
            distance = 1
            while True:
                check_index = current_virtual_index + distance
                if REPEATING_PATTERN[check_index % len(REPEATING_PATTERN)] == letter:
                    break
                distance += 1

            if distance > max_distance:
                max_distance = distance
                best_index = i
                chosen_next_virtual_index = current_virtual_index + distance

        ordered_program.append(remaining.pop(best_index))
        current_virtual_index = chosen_next_virtual_index

    return ordered_program


def part_1(data):
    list_letters = list(data)

    matched_program_path_indexes = get_program_indexes(list_letters, skip_first=False)

    final_program_path_indexes = [0] + matched_program_path_indexes

    program_distances = get_waypoint_distances(final_program_path_indexes)

    total_distance = add_list(program_distances)

    return total_distance


def part_2(data):
    list_letters = list(data)

    best_order = maximize_input_order_distance(list_letters)

    matched_program_path_indexes = get_program_indexes(best_order, skip_first=True)

    final_program_path_indexes = [0] + matched_program_path_indexes

    program_distances = get_waypoint_distances(final_program_path_indexes)

    total_distance = add_list(program_distances)

    return total_distance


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
