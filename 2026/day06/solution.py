#!/usr/bin/env python3

from collections import defaultdict
from pathlib import Path

def distances(wires: dict, start: str) -> dict:
    seen = {start: 0}
    remaining = [start]
    while remaining:
        light = remaining.pop(0)
        for other in wires[light] - seen.keys():
            seen[other] = seen[light] + 1
            remaining.append(other)
    return seen

def orientations(x: int, y: int) -> list:
    return [(flip_x * a, flip_y * b) for a, b in ((x, y), (y, x)) for flip_x in (1, -1) for flip_y in (1, -1)]

def solution(file_name: str, anchors: dict, target: str):
    wires = defaultdict(set)
    for line in Path(__file__).with_name(file_name).read_text().strip().splitlines():
        light, others = line.split("-")
        for other in others.split(","):
            wires[light].add(other)
            wires[other].add(light)
    # the middle has the minimum maximum distance to any corner
    corner_lights = [light for light in wires if len(wires[light]) == 2]
    corners = sorted((distances(wires, light) for light in corner_lights), key=lambda d: d[corner_lights[0]])
    middle = int(min(wires, key=lambda light: max(d[light] for d in corners)))

    # infer coordinates from distances to corners
    a, b = corners[:2]
    edge = b[corner_lights[0]]
    grid = {light: ((a[light] - b[light] + edge) // 2, (a[light] + b[light] - edge) // 2) for light in wires}

    def transformed(light: str, turn: int) -> tuple:
        dx, dy = orientations(grid[light][0] - grid["1"][0], grid[light][1] - grid["1"][1])[turn]
        return (anchors["1"][0] + dx, anchors["1"][1] + dy)

    turn = next(t for t in range(7) if all(transformed(light, t) == spot for light, spot in anchors.items()))
    return [middle, "%d,%d" % transformed(target, turn)]

sample = solution("sample.txt", {"1": (11, 20), "2": (10, 22), "3": (12, 20)}, "7")

sample_part1_expected = 6
assert sample[0] == sample_part1_expected, f"Part 1: expected {sample_part1_expected}, got {sample[0]}"

answers = solution("input.txt", {"1": (47, 30), "2": (29, 59), "3": (56, 35)}, "2026")
print("Answer for part 1:", answers[0])

sample_part2_expected = "12,22"
assert sample[1] == sample_part2_expected, f"Part 2: expected {sample_part2_expected}, got {sample[1]}"

print("Answer for part 2:", answers[1])
