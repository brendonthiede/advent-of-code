#!/usr/bin/env python3

from pathlib import Path

def solution(file_name: str):
    lines = Path(__file__).with_name(file_name).read_text().split()
    trees = {(x, y) for y, row in enumerate(lines) for x, cell in enumerate(row) if cell == "#"}
    aligned = rotated = 0
    for x, y in trees:
        for x2, y2 in trees:
            a, b = x2 - x, y2 - y
            if a > 0 and b >= 0 and (x - b, y + a) in trees and (x2 - b, y2 + a) in trees:
                rotated += 1
                aligned += b == 0
    return [aligned, rotated]

for name, expected in [("sample1.txt", [1, 5]), ("sample2.txt", [91, 196])]:
    assert (got := solution(name)) == expected, f"{name}: expected {expected}, got {got}"

answers = solution("input.txt")
print("Answer for part 1:", answers[0])
print("Answer for part 2:", answers[1])
