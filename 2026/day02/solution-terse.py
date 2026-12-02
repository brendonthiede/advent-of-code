#!/usr/bin/env python3

from pathlib import Path

COLORS = "roygbv"

def distance_to_color(position: str, color: str):
    return ((COLORS.index(color) - COLORS.index(position) - 1) % 6) + 1

def solution(file_name: str):
    program = Path(__file__).with_name(file_name).read_text().strip()

    distance = sum(distance_to_color(a, b) for a, b in zip("r" + program, program))

    # Every instruction is a full lap of 6, minus one step per position the robot backs up.
    longest_distance = 6 * len(program) - max("rvbgyo".index(c) for c in program)

    return [distance, longest_distance]

sample = solution("sample.txt")

sample_part1_expected = 16
assert sample[0] == sample_part1_expected, f"Part 1: expected {sample_part1_expected}, got {sample[0]}"

answers = solution("input.txt")
print("Answer for part 1:", answers[0])

sample_part2_expected = 32
assert sample[1] == sample_part2_expected, f"Part 2: expected {sample_part2_expected}, got {sample[1]}"

print("Answer for part 2:", answers[1])
