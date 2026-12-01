#!/usr/bin/env python3

from pathlib import Path
from collections import Counter
from math import prod

def solution(file_name: str):
    ids = map(int, Path(__file__).with_name(file_name).read_text().split())
    ranked = [i for i, _ in Counter(ids).most_common()]
    return [prod(ranked[:3]), prod(ranked[-3:])]

sample = solution("sample.txt")

sample_part1_expected = 186276
assert sample[0] == sample_part1_expected, f"Part 1: expected {sample_part1_expected}, got {sample[0]}"

answers = solution("input.txt")
print("Answer for part 1:", answers[0])

sample_part2_expected = 193050
assert sample[1] == sample_part2_expected, f"Part 2: expected {sample_part2_expected}, got {sample[1]}"

print("Answer for part 2:", answers[1])
