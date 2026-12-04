#!/usr/bin/env python3

from pathlib import Path

def pattern_length(barcode: str) -> int:
    for p in range(1, len(barcode) + 1):
        if all(len(set(barcode[i::p]) - {"?"}) <= 1 for i in range(p)):
            return p
    return 1

def solution(file_name: str):
    lines = Path(__file__).with_name(file_name).read_text().strip().splitlines()
    total = 0
    for barcode in lines:
        total += pattern_length(barcode)
    singular_barcode = "".join(lines)
    return [total, pattern_length(singular_barcode)]

sample = solution("sample.txt")

sample_part1_expected = 31
assert sample[0] == sample_part1_expected, f"Part 1: expected {sample_part1_expected}, got {sample[0]}"

answers = solution("input.txt")
print("Answer for part 1:", answers[0])

sample_part2_expected = 16
assert sample[1] == sample_part2_expected, f"Part 2: expected {sample_part2_expected}, got {sample[1]}"

print("Answer for part 2:", answers[1])
