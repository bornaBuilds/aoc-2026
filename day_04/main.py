"""Day 4: <puzzle title>

Run with real input:     python day_04/main.py
Run with example input:  python day_04/main.py -t
"""

import sys
import time
from pathlib import Path

HERE = Path(__file__).parent


def parse(text: str):
    return text.strip().splitlines()


def minimum_pattern_instructions(barcodes: list[str]) -> list[int]:
    minimum_instructions = []

    for barcode in barcodes:
        n = len(barcode)

        for p in range(1, n + 1):
            if all(
                len({barcode[i] for i in range(start, n, p) if barcode[i] != "?"}) <= 1
                for start in range(p)
            ):
                minimum_instructions.append(p)
                break

    return minimum_instructions


def minimum_pattern_instructions_faster(barcodes: list[str]) -> list[int]:
    minimum_instructions = []

    for barcode in barcodes:
        n = len(barcode)

        for p in range(1, n + 1):
            valid = True
            for start in range(p):
                expected = None
                for i in range(start, n, p):
                    ch = barcode[i]
                    if ch != "?":
                        if expected is None:
                            expected = ch
                        elif ch != expected:
                            valid = False
                            break

            if valid:
                minimum_instructions.append(p)
                break

    return minimum_instructions


def part_1(data):
    # print("Barcodes: ", data)

    minimun_scanner_instrucions = minimum_pattern_instructions(data)

    # print("Minimum instructions list: ", minimun_scanner_instrucions)

    total_number_of_instructions = sum(minimun_scanner_instrucions)

    return total_number_of_instructions


def part_2(data):
    giant_barcode = "".join(line.strip() for line in data)

    minimum_number_of_instructions = minimum_pattern_instructions_faster(
        [giant_barcode]
    )[0]

    return minimum_number_of_instructions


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
