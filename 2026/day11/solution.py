#!/usr/bin/env python3

from collections import Counter
from pathlib import Path

INFINITY = float("inf")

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

def threshold(conditional: str) -> set:
    # the value where the condition flips
    if not conditional:
        return set()
    _, comparison, limit = conditional.split()
    return {int(limit) if comparison == "<" else int(limit) + 1}

def cut(spans: list, edges: set) -> list:
    pieces = Counter()
    for start, stop, count in spans:
        inner = sorted(edge for edge in edges if start < edge < stop)
        for piece in zip([start] + inner, inner + [stop]):
            pieces[piece] += count
    return [(start, stop, count) for (start, stop), count in pieces.items()]

def count_locations(program: list) -> int:
    # a span is (start, stop, count)
    # each acc value from start, up to but excluding stop, is reached by count locations
    # spans landing on the same values merge
    spans = [(-INFINITY, INFINITY, 1)]
    for instruction in program:
        action, _, conditional = instruction.partition(" if ")
        moved = []
        for start, stop, count in cut(spans, threshold(conditional)):
            if meets_condition(conditional, start):
                start, last = sorted((accumulate(action, start), accumulate(action, stop - 1)))
                stop = last + 1
            moved.append((start, stop, count))
        # combine overlapping spans by cutting at every span boundary
        spans = cut(moved, {edge for start, stop, _ in moved for edge in (start, stop)})
    return sum(count for start, stop, count in spans if start <= 2026 < stop)

def solution(file_name: str):
    program = Path(__file__).with_name(file_name).read_text().strip().splitlines()
    return [locate(program), count_locations(program)]

sample = solution("sample.txt")

sample_part1_expected = 3545
assert sample[0] == sample_part1_expected, f"Part 1: expected {sample_part1_expected}, got {sample[0]}"

sample_part2_expected = 40
assert sample[1] == sample_part2_expected, f"Part 2: expected {sample_part2_expected}, got {sample[1]}"

answers = solution("input.txt")
print("Answer for part 1:", answers[0])
print("Answer for part 2:", answers[1])
