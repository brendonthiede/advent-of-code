#!/usr/bin/env python3

from heapq import heappop, heappush
from pathlib import Path

DIRECTIONS = (0, -1), (0, 1), (-1, 0), (1, 0)

def distances(tiles: dict, shelter: tuple) -> dict:
    # distance from the shelter to every reachable tile
    # in all the input data, each robot is isolated by walls: each shelter can only be reached by one robot
    # use breadth first search
    seen = {shelter: 0}
    remaining = [shelter]
    while remaining:
        x, y = remaining.pop(0)
        for spot in [(x + dx, y + dy) for dx, dy in DIRECTIONS]:
            if spot in tiles and spot not in seen:
                seen[spot] = seen[x, y] + 1
                remaining.append(spot)
    return seen

def shelter_distances(tiles: dict) -> dict:
    home = {}
    for spot, cell in tiles.items():
        if cell == "S":
            home |= distances(tiles, spot)
    return home

def furthest(home: dict, robots: tuple) -> int:
    # furthest robot from its shelter for A* heuristic
    return max(home[robot] for robot in robots)

def moved(tiles: dict, robots: tuple, dx: int, dy: int) -> tuple:
    return tuple((x + dx, y + dy) if (x + dx, y + dy) in tiles else (x, y) for x, y in robots)

def broadcast(tiles: dict, home: dict, robots: tuple) -> int:
    # A* over the location of each robot at once, using the furthest robot's distance from shelter as the heuristic
    seen = set()
    queue = [(furthest(home, robots), 0, robots)]
    while queue:
        _, steps, robots = heappop(queue)
        if furthest(home, robots) == 0:
            return steps
        if robots not in seen:
            seen.add(robots)
            for dx, dy in DIRECTIONS:
                after = moved(tiles, robots, dx, dy)
                heappush(queue, (steps + 1 + furthest(home, after), steps + 1, after))
    return -1

def solution(file_name: str):
    regions = Path(__file__).with_name(file_name).read_text().strip().split("\n\n")
    part1 = part2 = 1
    for region in regions:
        tiles = {(x, y): cell for y, row in enumerate(region.splitlines()) for x, cell in enumerate(row) if cell != "#"}
        robots = tuple(spot for spot, cell in tiles.items() if cell == "@")
        home = shelter_distances(tiles)
        part1 *= sum(home[robot] for robot in robots)
        part2 *= broadcast(tiles, home, robots)
    return [part1, part2]

sample = solution("sample.txt")

sample_part1_expected = 48384
assert sample[0] == sample_part1_expected, f"Part 1: expected {sample_part1_expected}, got {sample[0]}"

answers = solution("input.txt")
print("Answer for part 1:", answers[0])

sample_part2_expected = 11424
assert sample[1] == sample_part2_expected, f"Part 2: expected {sample_part2_expected}, got {sample[1]}"

print("Answer for part 2:", answers[1])
