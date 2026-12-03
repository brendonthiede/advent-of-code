#!/usr/bin/env python3

from pathlib import Path
from collections import Counter

def solution(file_name: str):
    forest = [list(row) for row in Path(__file__).with_name(file_name).read_text().strip().splitlines()]
    squares = 0

    for r, row in enumerate(forest):
        for c, cell in enumerate(row):
            if cell != "#":
                continue
            for c2 in range(c + 1, len(row)):
                if row[c2] != "#":
                    continue
                d = c2 - c
                if r + d < len(forest) and c2 < len(forest[r + d]) and forest[r + d][c] == "#" and forest[r + d][c2] == "#":
                    squares += 1

    trees = {(c, r) for r, row in enumerate(forest) for c, cell in enumerate(row) if cell == "#"}
    rotated_squares = 0
    for x, y in trees:
        for x2, y2 in trees:
            a, b = x2 - x, y2 - y
            if a > 0 and b >= 0 and (x - b, y + a) in trees and (x2 - b, y2 + a) in trees:
                rotated_squares += 1

    return [squares, rotated_squares]

sample = solution("sample1.txt")

sample_part1_expected = 1
assert sample[0] == sample_part1_expected, f"Part 1: expected {sample_part1_expected}, got {sample[0]}"

sample_part2_expected = 5
assert sample[1] == sample_part2_expected, f"Part 2: expected {sample_part2_expected}, got {sample[1]}"

sample = solution("sample2.txt")

sample_part1_expected = 91
assert sample[0] == sample_part1_expected, f"Part 1: expected {sample_part1_expected}, got {sample[0]}"

sample_part2_expected = 196
assert sample[1] == sample_part2_expected, f"Part 2: expected {sample_part2_expected}, got {sample[1]}"

answers = solution("input.txt")
print("Answer for part 1:", answers[0])

print("Answer for part 2:", answers[1])
