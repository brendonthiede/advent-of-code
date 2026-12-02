#!/usr/bin/env python3

from pathlib import Path
from collections import Counter

COLORS = "roygbv"

def distance_to_color(position: str, color: str):
    return ((COLORS.index(color) - COLORS.index(position) - 1) % 6) + 1

def solution(file_name: str):
    program = Path(__file__).with_name(file_name).read_text().strip()

    distance = 0
    current_color = "r"
    for color in program:
        distance += distance_to_color(current_color, color)
        current_color = color

    remaining = Counter(program)
    longest_distance = 0
    current_color = "r"
    while remaining:
        print(f"Remaining: {remaining}, current_color: {current_color}")
        color = max(remaining, key=lambda c: distance_to_color(current_color, c))
        print(color)
        # Measure the distance to color from current_color, then add 6 for each additional occurrence
        longest_distance += distance_to_color(current_color, color) + (remaining.pop(color) - 1) * 6
        current_color = color

    return [distance, longest_distance]

sample = solution("sample.txt")

sample_part1_expected = 16
assert sample[0] == sample_part1_expected, f"Part 1: expected {sample_part1_expected}, got {sample[0]}"

answers = solution("input.txt")
print("Answer for part 1:", answers[0])

sample_part2_expected = 32
assert sample[1] == sample_part2_expected, f"Part 2: expected {sample_part2_expected}, got {sample[1]}"

print("Answer for part 2:", answers[1])
