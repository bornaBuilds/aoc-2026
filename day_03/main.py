"""Day 3: Foggy Forest

Run with real input:     python day_03/main.py
Run with example input:  python day_03/main.py -t
"""

import sys
import time
from pathlib import Path
from itertools import combinations

HERE = Path(__file__).parent


def parse(text: str):
    return [list(line.strip()) for line in text.strip().splitlines()]

def get_trees_coordinates(grid: list[list[str]]):
    trees = [
        (r, c)
        for r, row in enumerate(grid)
        for c, val in enumerate(row)
        if val == "#"
    ]

    return trees

def count_squares(coords: list[tuple[int, int]]) -> int:
    coords_point_set = set(coords)
    square_count = 0

    for (r1, c1), (r2, c2) in combinations(coords, 2):
        if r1 == r2:
            side = abs(c2 - c1)
            if (r1 + side, c1) in coords_point_set and (r1 + side, c2) in coords_point_set:
                square_count += 1

    return square_count

def count_axis_squares(coords: list[tuple[int, int]]) -> int:
        coords_point_set = set(coords)
        square_count = 0

        for (r1, c1), (r2, c2) in combinations(coords, 2):
            dr = r2 - r1
            dc = c2 - c1

            p3 = (r1 - dc, c1 + dr)
            p4 = (r2 - dc, c2 + dr)
            if p3 in coords_point_set and p4 in coords_point_set:
                square_count +=1

            p3_alt = (r1 + dc, c1 - dr)
            p4_alt = (r2 + dc, c2 - dr)
            if p3_alt in coords_point_set and p4_alt in coords_point_set:
                square_count +=1

        return square_count // 4 # 4 edges, so every valid square is counted 4 times


def part_1(data):
    print("data", data)

    trees_coordinates = get_trees_coordinates(data)

    print("trees", trees_coordinates)

    trees_square_count = count_squares(trees_coordinates)

    return trees_square_count


def part_2(data):
    trees_coordinates = get_trees_coordinates(data)
    trees_square_count = count_axis_squares(trees_coordinates)

    return trees_square_count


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
