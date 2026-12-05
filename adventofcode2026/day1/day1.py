from collections import Counter
from math import prod

from helpers import read_lines


def parse(day: int, test) -> list[int]:
    # one number per line
    return [int(l) for l in read_lines(day, test)]


def part1(nums: list[int]) -> int:
    # Counter counts how often each number appears: {number: times seen}
    # most_common(3) gives the 3 numbers seen most often, as (number, count) pairs
    top3 = Counter(nums).most_common(3)
    # multiply those 3 numbers together (the numbers themselves, not their counts)
    return prod(num for num, _ in top3)


def part2(nums: list[int]) -> int:
    # most_common() with no limit lists every number from most to least common,
    # so the last 3 are the 3 least common ones
    bottom3 = Counter(nums).most_common()[-3:]
    return prod(num for num, _ in bottom3)
