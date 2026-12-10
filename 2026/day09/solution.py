#!/usr/bin/env python3

from pathlib import Path

DIRECTIONS = UP, DOWN, LEFT, RIGHT = (0, -1), (0, 1), (-1, 0), (1, 0)
SHAPES = {"|": {UP, DOWN}, "-": {LEFT, RIGHT}, "F": {DOWN, RIGHT}, "7": {DOWN, LEFT}, "L": {UP, RIGHT}, "J": {UP, LEFT}}
TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

def links(options: dict, x: int, y: int, dx: int, dy: int) -> set:
    # whether the tile at x,y links towards dx,dy: {True}, {False}, or both when undecided
    return {(dx, dy) in SHAPES[shape] for shape in options.get((x, y), "")} or {False}

def fits(options: dict, x: int, y: int, shape: str) -> bool:
    return all(((dx, dy) in SHAPES[shape]) in links(options, x + dx, y + dy, -dx, -dy) for dx, dy in DIRECTIONS)

def deduce(options: dict):
    changed = True
    while changed:
        changed = False
        for (x, y), shapes in options.items():
            if len(shapes) > 1:
                options[x, y] = "".join(shape for shape in shapes if fits(options, x, y, shape))
                changed = changed or options[x, y] != shapes

def circuits(options: dict) -> dict:
    # labels each tile with the first tile of the run of definite links it belongs to
    circuit = {}
    for start in options:
        remaining = [start]
        while remaining:
            x, y = remaining.pop()
            if (x, y) not in circuit:
                circuit[x, y] = start
                remaining += [(x + dx, y + dy) for dx, dy in DIRECTIONS if links(options, x, y, dx, dy) == {True}]
    return circuit

def closes(options: dict, circuit: dict, x: int, y: int, shape: str) -> bool:
    # a new link between two tiles of the same run would close a loop that misses the rest of the board
    return any(circuit[x, y] == circuit.get((x + dx, y + dy)) and links(options, x, y, dx, dy) != {True} for dx, dy in SHAPES[shape])

def print_time(options: dict) -> int:
    return sum(TIMES[shapes] * (1 + y + 1000 * x) for (x, y), shapes in options.items() if len(shapes) == 1)

def solution(file_name: str):
    lines = Path(__file__).with_name(file_name).read_text().split()
    options = {(x, y): "".join(SHAPES) if cell == "." else cell for y, row in enumerate(lines) for x, cell in enumerate(row) if cell != "#"}
    deduce(options)
    partial = print_time(options)

    while any(len(shapes) > 1 for shapes in options.values()):
        circuit = circuits(options)
        pruned = {(x, y): "".join(shape for shape in shapes if not closes(options, circuit, x, y, shape)) for (x, y), shapes in options.items()}
        assert pruned != options, "no more traces can be deduced"
        options = pruned
        deduce(options)
    assert len(set(circuits(options).values())) == 1, "traces do not form a single circuit"
    return [partial, print_time(options)]

for name, expected in [("sample1.txt", [290521, 662985]), ("sample2.txt", [50104, 50104]), ("sample3.txt", [1853455, 2663193])]:
    assert (got := solution(name)) == expected, f"{name}: expected {expected}, got {got}"

answers = solution("input.txt")
print("Answer for part 1:", answers[0])
print("Answer for part 2:", answers[1])
