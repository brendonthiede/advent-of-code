#!/usr/bin/env python3

from heapq import heappop, heappush
from pathlib import Path

DIRECTIONS = NORTH, SOUTH, WEST, EAST = (0, -1), (0, 1), (-1, 0), (1, 0)

# getting from one side of an empty space to another takes no steps
EMPTY = {".": {door: {other: 0 for other in DIRECTIONS} for door in DIRECTIONS}}

def walk(tiles: dict, start: tuple) -> dict:
    # fewest steps from the start to every reachable (x, y, door): the door of the tile at x, y that faces that direction
    # Dijkstra's algorithm
    seen = {}
    queue = [(0, start)]
    while queue:
        steps, (x, y, door) = heappop(queue)
        if (x, y) in tiles and (x, y, door) not in seen:
            seen[x, y, door] = steps
            dx, dy = door
            # through the door to the facing door of the neighboring tile
            heappush(queue, (steps + 1, (x + dx, y + dy, (-dx, -dy))))
            # across the tile to its other doors
            for other, across in tiles[x, y][door].items():
                heappush(queue, (steps + across, (x, y, other)))
    return seen

def crossings(diagram: list, known: dict) -> dict:
    # fewest steps from each door of a room to each door reachable from it, given the same for every tile in its diagram
    # a door is named for the direction it faces and is in the middle of its wall
    # in all the input data, the other openings in the outer walls of an expanded room are dead ends
    middle = len(diagram) // 2
    tiles = {(x, y): known[cell] for y, row in enumerate(diagram) for x, cell in enumerate(row) if cell in known}
    doors = {(dx, dy): (middle + dx * middle, middle + dy * middle, (dx, dy)) for dx, dy in DIRECTIONS}
    found = {}
    for door, start in doors.items():
        seen = walk(tiles, start)
        found[door] = {other: seen[spot] for other, spot in doors.items() if spot in seen}
    return found

def fewest_steps(rooms: dict) -> int:
    known = {name: crossings(mundane, EMPTY) for name, (_, mundane) in rooms.items()}
    for _ in range(9):
        known = {name: crossings(recursive, known) for name, (recursive, _) in rooms.items()}
    return known["T"][WEST][EAST]

def solution(file_name: str):
    rooms = {}
    for room in Path(__file__).with_name(file_name).read_text().split("Room ")[1:]:
        name, *rows = room.split()
        rooms[name[1]] = rows[:len(rows) // 2], rows[len(rows) // 2:]
    return [fewest_steps(rooms)]

sample = solution("sample.txt")

sample_part1_expected = 19472200
assert sample[0] == sample_part1_expected, f"Part 1: expected {sample_part1_expected}, got {sample[0]}"

answers = solution("input.txt")
print("Answer for part 1:", answers[0])
