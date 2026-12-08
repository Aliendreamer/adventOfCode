from math import isqrt

from helpers import read_lines


def parse(day: int, test):
    # "Seed: abcde" / "Password start: 60" / "Password length: 8"
    values = [line.split(": ")[1] for line in read_lines(day, test)]
    return values[0], int(values[1]), int(values[2])


def grow(seed: str, needed: int) -> str:
    """Extend the seed step by step until it has at least `needed` letters."""
    s = list(seed)
    n = 1
    while len(s) < needed:
        # step n: the n letters starting at the nth letter, copied reversed to the end
        s.extend(reversed(s[n - 1 : 2 * n - 1]))
        n += 1
    return "".join(s)


def part1(data):
    seed, start, length = data
    # "start" counts from 1, so the password is letters start-1 .. start-1+length
    s = grow(seed, start - 1 + length)
    return s[start - 1 : start - 1 + length]


def letter_at(seed: str, p: int) -> str:
    """Letter at 0-based index p, without building the string:
    follow it back to the letter it was copied from until we land in the seed."""
    while p >= len(seed):
        # step N writes its block starting at index len(seed) + N(N-1)/2;
        # find the last step whose block starts at or before p
        m = p - len(seed)
        n = (1 + isqrt(1 + 8 * m)) // 2
        while len(seed) + n * (n - 1) // 2 > p:  # guard against rounding
            n -= 1
        while len(seed) + (n + 1) * n // 2 <= p:
            n += 1
        k = p - (len(seed) + n * (n - 1) // 2)  # offset inside step n's block
        # step n copied indexes n-1 .. 2n-2 reversed, so offset k came from 2n-2-k
        p = 2 * n - 2 - k
    return seed[p]


def part2(data):
    seed, start, length = data
    first = start + 100000000000000 - 1  # counts from 1 -> 0-based index
    return "".join(letter_at(seed, first + i) for i in range(length))
