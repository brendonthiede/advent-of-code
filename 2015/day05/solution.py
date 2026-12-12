#!/usr/bin/env python3

from pathlib import Path

BAD_COMBOS = ["ab", "cd", "pq", "xy"]

def has_bad_combo(s: str) -> bool:
    return any(bad in s for bad in BAD_COMBOS)

def has_three_vowels(s: str) -> bool:
    return sum(1 for c in s if c in "aeiou") >= 3

def has_double_letter(s: str) -> bool:
    return any(s[i] == s[i + 1] for i in range(len(s) - 1))

def is_nice(s: str) -> bool:
    return has_three_vowels(s) and has_double_letter(s) and not has_bad_combo(s)

def has_two_pairs(s: str) -> bool:
    return any(s[i:i+2] in s[i+2:] for i in range(len(s) - 1))

def has_repeat_with_one_between(s: str) -> bool:
    return any(s[i] == s[i + 2] for i in range(len(s) - 2))

def is_nice_part2(s: str) -> bool:
    return has_two_pairs(s) and has_repeat_with_one_between(s)

def solution(file_name: str):
    lines = Path(__file__).with_name(file_name).read_text().splitlines()
    part1 = sum(1 for line in lines if is_nice(line))
    part2 = sum(1 for line in lines if is_nice_part2(line))
    return [part1, part2]

sample = solution("sample.txt")

sample_part1_expected = 2
assert sample[0] == sample_part1_expected, f"Part 1: expected {sample_part1_expected}, got {sample[0]}"
sample_part2_expected = 2
assert sample[1] == sample_part2_expected, f"Part 2: expected {sample_part2_expected}, got {sample[1]}"

answers = solution("input.txt")
print("Answer for part 1:", answers[0])
print("Answer for part 2:", answers[1])
