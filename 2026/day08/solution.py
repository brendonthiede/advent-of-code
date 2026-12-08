#!/usr/bin/env python3

from math import isqrt
from pathlib import Path

def letter(seed: str, index: int) -> str:
    # work backwards to seed letter that creates an index
    while index >= len(seed):
        # how far past the starting seed this index is
        past = index - len(seed)
        # using arithmetic series: N(N-1)/2 = past => = N^2 - N - 2 * past = 0
        N = (1 + isqrt(1 + 8 * past)) // 2
        # the position that was copied to create this index
        index = 2 * N - 2 - (past - N * (N - 1) // 2)
    return seed[index]

def password(seed: str, first: int, length: int) -> str:
    return "".join(letter(seed, index) for index in range(first, first + length))

def solution(file_name: str):
    lines = Path(__file__).with_name(file_name).read_text().strip().splitlines()
    seed, start, length = (line.split(": ")[1] for line in lines)
    first = int(start) - 1
    return [password(seed, first, int(length)), password(seed, first + 100000000000000, int(length))]

sample = solution("sample.txt")

sample_part1_expected = "dceacbed"
assert sample[0] == sample_part1_expected, f"Part 1: expected {sample_part1_expected}, got {sample[0]}"

answers = solution("input.txt")
print("Answer for part 1:", answers[0])

sample_part2_expected = "edebcaac"
assert sample[1] == sample_part2_expected, f"Part 2: expected {sample_part2_expected}, got {sample[1]}"

print("Answer for part 2:", answers[1])
