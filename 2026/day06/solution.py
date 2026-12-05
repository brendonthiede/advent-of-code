#!/usr/bin/env python3

import re
from pathlib import Path

def press(value: int, button: str) -> int:
    s = str(value)
    if button[0] == "*":
        return value * int(button[1:])
    if button[0] == "/":
        return value // int(button[1:])
    if "->" in button:
        a, b = button.split("->")
        return int(s.replace(a, b))
    if button == "oct":
        return int(oct(value)[2:])
    if button == "bksp":
        return int(s[:-1] or 0)
    return int(s + button)

def solution(file_name: str):
    buttons = re.findall(r"\[([^\]]+)\]", Path(__file__).with_name(file_name).read_text())
    seen = latest = {0}
    for _ in range(3):
        latest = {press(v, b) for v in latest for b in buttons}
        seen = seen | latest
    part1 = sum(seen)

    seen = latest = {0}
    while latest:
        latest = {n for v in latest for b in buttons if (n := press(v, b)) <= 9999}
        latest -= seen
        seen |= latest
    return [part1, sum(seen)]

sample = solution("sample.txt")

sample_part1_expected = 4268
assert sample[0] == sample_part1_expected, f"Part 1: expected {sample_part1_expected}, got {sample[0]}"

answers = solution("input.txt")
print("Answer for part 1:", answers[0])

sample_part2_expected = 35332647
assert sample[1] == sample_part2_expected, f"Part 2: expected {sample_part2_expected}, got {sample[1]}"

print("Answer for part 2:", answers[1])
