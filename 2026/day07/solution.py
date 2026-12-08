#!/usr/bin/env python3

from fractions import Fraction
from pathlib import Path

def pair(text: str) -> tuple:
    return tuple(int(n) for n in text.split(","))

def equation(line: str) -> dict:
    parts = line.split()
    if parts[2] == "at":
        x, y = pair(parts[3])
        return {parts[0]: 1, "x": x, "y": y}
    if parts[2] == "between":
        return {parts[0]: 2, parts[3]: -1, parts[5]: -1}
    dx, dy = pair(parts[2])
    return {parts[0]: 1, parts[4]: -1, "x": dx, "y": dy}

def eliminate(row: dict, pivot: dict, name: str) -> dict:
    if name not in row:
        return row
    combined = {key: row.get(key, 0) - row[name] * pivot.get(key, 0) for key in row.keys() | pivot.keys()}
    return {key: value for key, value in combined.items() if value}

def coordinates(solved: dict, name: str) -> str:
    assert all(key in (name, "x", "y") for key in solved[name]), f"{name} is not pinned down"
    return "%d,%d" % (solved[name].get("x", 0), solved[name].get("y", 0))

def solution(file_name: str):
    lines = Path(__file__).with_name(file_name).read_text().strip().splitlines()
    seen = {}
    for _ in lines:
        for line in lines:
            parts = line.split()
            if parts[2] == "at":
                seen[parts[0]] = pair(parts[3])
            elif parts[2] == "between" and parts[3] in seen and parts[5] in seen:
                (ax, ay), (bx, by) = seen[parts[3]], seen[parts[5]]
                seen[parts[0]] = ((ax + bx) / 2, (ay + by) / 2)
            elif parts[3] == "from" and parts[4] in seen:
                (x, y), (dx, dy) = seen[parts[4]], pair(parts[2])
                seen[parts[0]] = (x + dx, y + dy)
        if "SHOVEL" in seen:
            break
    part1 = "%d,%d" % seen["SHOVEL"]

    solved = {}
    for line in lines:
        row = equation(line)
        for name, pivot in solved.items():
            row = eliminate(row, pivot, name)
        name = next((key for key in row if key.isupper()), None)
        if name:
            row = {key: Fraction(value, row[name]) for key, value in row.items()}
            solved = {other: eliminate(pivot, row, name) for other, pivot in solved.items()}
            solved[name] = row
    assert coordinates(solved, "SHOVEL") == part1
    return [part1, coordinates(solved, "X") if "X" in solved else None]

sample = solution("sample.txt")

sample_part1_expected = "10185,13797"
assert sample[0] == sample_part1_expected, f"Part 1: expected {sample_part1_expected}, got {sample[0]}"

answers = solution("input.txt")
print("Answer for part 1:", answers[0])

print("Answer for part 2:", answers[1])
