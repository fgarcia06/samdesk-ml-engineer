"""
FRANCIS GARCIA
https://adventofcode.com/2024/day/2

HOWTO:
    python aoc_2024_day2.py < input.txt
    python aoc_2024_day2.py input.txt
"""

import sys


def is_safe(levels: list[int]) -> bool:
    """report is safe if levels are strictly increasing or decreasing
    with adjacent differences between 1 and 3 inclusive."""
    diffs = [levels[i + 1] - levels[i] for i in range(len(levels) - 1)]
    return (
        all(1 <= d <= 3 for d in diffs) or
        all(-3 <= d <= -1 for d in diffs)
    )


def is_safe_dampened(levels: list[int]) -> bool:
    """report safe  if it is safe as-is, or if removing any single level makes it safe."""
    if is_safe(levels):
        return True
    return any(
        is_safe(levels[:i] + levels[i + 1:])
        for i in range(len(levels))
    )


def parse(input_text: str) -> list[list[int]]:
    return [
        [int(x) for x in line.split()]
        for line in input_text.strip().splitlines()
    ]


def solve(input_text: str) -> tuple[int, int]:
    reports = parse(input_text)
    part1 = sum(is_safe(r) for r in reports)
    part2 = sum(is_safe_dampened(r) for r in reports)
    return part1, part2


if __name__ == "__main__":
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as f:
            data = f.read()
    else:
        data = sys.stdin.read()

    p1, p2 = solve(data)
    print(f"Part 1: {p1}")
    print(f"Part 2: {p2}")
