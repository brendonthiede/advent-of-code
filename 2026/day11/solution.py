#!/usr/bin/env python3

from pathlib import Path

def meets_condition(condition: str, acc: int) -> bool:
    # condition is "acc < Y", "acc > Y", or empty when the instruction always runs
    if not condition:
        return True
    _, comparison, limit = condition.split()
    return acc < int(limit) if comparison == "<" else acc > int(limit)

def accumulate(action: str, acc: int) -> int:
    # action is "acc = acc + X" or "acc = X - acc"
    _, _, left, operator, right = action.split()
    return acc + int(right) if operator == "+" else int(left) - acc

def locate(program: list) -> int:
    acc = 2026
    for instruction in program:
        action, _, conditional = instruction.partition(" if ")
        if meets_condition(conditional, acc):
            acc = accumulate(action, acc)
    return acc

def solution(file_name: str):
    program = Path(__file__).with_name(file_name).read_text().strip().splitlines()
    return [locate(program)]

sample = solution("sample.txt")

sample_part1_expected = 3545
assert sample[0] == sample_part1_expected, f"Part 1: expected {sample_part1_expected}, got {sample[0]}"

answers = solution("input.txt")
print("Answer for part 1:", answers[0])
