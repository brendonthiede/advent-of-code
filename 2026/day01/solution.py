#!/usr/bin/env python3

from pathlib import Path
from collections import Counter
from math import prod

def solution(file_name: str, part: int):
    ids = map(int, Path(__file__).with_name(file_name).read_text().split())
    ranked = [i for i, _ in Counter(ids).most_common()]
    return prod(ranked[:3] if part == 1 else ranked[-3:])

sample_part1_expected = 186276
sample_part1_actual = solution("sample.txt", 1)
assert sample_part1_actual == sample_part1_expected, f"Part 1: expected {sample_part1_expected}, got {sample_part1_actual}"

print("Answer for part 1:", solution("input.txt", 1))

sample_part2_expected = 193050
sample_part2_actual = solution("sample.txt", 2)
assert sample_part2_actual == sample_part2_expected, f"Part 2: expected {sample_part2_expected}, got {sample_part2_actual}"

print("Answer for part 2:", solution("input.txt", 2))