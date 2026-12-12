#!/usr/bin/env python3

from pathlib import Path

def part1(lines, lights):
    for line in lines:
        parts = line.split()
        if parts[0] == "turn":
            x1, y1 = map(int, parts[2].split(","))
            x2, y2 = map(int, parts[4].split(","))
            if parts[1] == "on":
                for i in range(x1, x2 + 1):
                    for j in range(y1, y2 + 1):
                        lights[i][j] = 1
            elif parts[1] == "off":
                for i in range(x1, x2 + 1):
                    for j in range(y1, y2 + 1):
                        lights[i][j] = 0
        elif parts[0] == "toggle":
            x1, y1 = map(int, parts[1].split(","))
            x2, y2 = map(int, parts[3].split(","))
            for i in range(x1, x2 + 1):
                for j in range(y1, y2 + 1):
                    lights[i][j] = 1 - lights[i][j]
    return sum(sum(row) for row in lights)

def part2(lines, lights):
    for line in lines:
        parts = line.split()
        if parts[0] == "turn":
            x1, y1 = map(int, parts[2].split(","))
            x2, y2 = map(int, parts[4].split(","))
            if parts[1] == "on":
                for i in range(x1, x2 + 1):
                    for j in range(y1, y2 + 1):
                        lights[i][j] += 1
            elif parts[1] == "off":
                for i in range(x1, x2 + 1):
                    for j in range(y1, y2 + 1):
                        lights[i][j] = max(0, lights[i][j] - 1)
        elif parts[0] == "toggle":
            x1, y1 = map(int, parts[1].split(","))
            x2, y2 = map(int, parts[3].split(","))
            for i in range(x1, x2 + 1):
                for j in range(y1, y2 + 1):
                    lights[i][j] += 2
    return sum(sum(row) for row in lights)

def solution(file_name: str):
    lines = Path(__file__).with_name(file_name).read_text().splitlines()
    lights = [[0] * 1000 for _ in range(1000)]

    part1_result = part1(lines, [[0] * 1000 for _ in range(1000)])
    part2_result = part2(lines, [[0] * 1000 for _ in range(1000)])
    return [part1_result, part2_result]

sample = solution("sample.txt")

sample_part1_expected = 1000000 - 1000 - 4
assert sample[0] == sample_part1_expected, f"Part 1: expected {sample_part1_expected}, got {sample[0]}"

answers = solution("input.txt")
print("Answer for part 1:", answers[0])
print("Answer for part 2:", answers[1])
