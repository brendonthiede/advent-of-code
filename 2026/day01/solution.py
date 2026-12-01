#!/usr/bin/env python3

from pathlib import Path

def solution(file_name: str, part: int):
    inputs = Path(__file__).with_name(file_name).read_text()

    ids = []

    for line in inputs.splitlines():
        ids.append(int(line))
    freqs = {x: ids.count(x) for x in set(ids)}
    freqs_sorted = sorted(freqs.items(), key=lambda x: x[1], reverse=True)
    most_freq_product = freqs_sorted[0][0] * freqs_sorted[1][0] * freqs_sorted[2][0]
    least_freq_product = freqs_sorted[-1][0] * freqs_sorted[-2][0] * freqs_sorted[-3][0]
    return most_freq_product if part == 1 else least_freq_product

sample_part1_expected = 186276
sample_part1_actual = solution("sample.txt", 1)
assert sample_part1_actual == sample_part1_expected, f"Part 1: expected {sample_part1_expected}, got {sample_part1_actual}"

print("Answer for part 1:", solution("input.txt", 1))

sample_part2_expected = 193050
sample_part2_actual = solution("sample.txt", 2)
assert sample_part2_actual == sample_part2_expected, f"Part 2: expected {sample_part2_expected}, got {sample_part2_actual}"

print("Answer for part 2:", solution("input.txt", 2))