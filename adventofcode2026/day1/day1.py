from collections import Counter
from math import prod

from helpers import read_lines


def parse(day: int, test) -> list[int]:
    return [int(l) for l in read_lines(day, test)]


def part1(nums: list[int]) -> int:
    top3 = Counter(nums).most_common(3)  # [(number, count), ...]
    return prod(num for num, _ in top3)


def part2(nums: list[int]) -> int:
    bottom3 = Counter(nums).most_common()[-3:]  # least common 3
    return prod(num for num, _ in bottom3)
