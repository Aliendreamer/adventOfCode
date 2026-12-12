import re

from helpers import read_lines

LINE = re.compile(r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?")

Instruction = tuple[str, int, str | None, int]


def parse(day: int, test) -> list[Instruction]:
    program = []
    for line in read_lines(day, test):
        m = LINE.fullmatch(line)
        assert m, line
        add, sub, op, limit = m.groups()
        kind, x = ("add", int(add)) if add is not None else ("sub", int(sub))
        program.append((kind, x, op, int(limit) if limit else 0))
    return program


def run(program: list[Instruction], acc: int) -> int:
    # part 1: just run it top to bottom; a line whose condition is false is skipped
    for kind, x, op, limit in program:
        if op == "<" and not acc < limit or op == ">" and not acc > limit:
            continue
        acc = acc + x if kind == "add" else x - acc
    return acc


def part1(program):
    return run(program, 2026)


INF = 10**30  # far beyond any value the program can reach

Ranges = list[tuple[int, int]]  # sorted, non-overlapping, inclusive (lo, hi)


def tidy(ranges: Ranges) -> Ranges:
    # sort, drop empty ranges, merge ones that overlap or touch
    out: Ranges = []
    for lo, hi in sorted(r for r in ranges if r[0] <= r[1]):
        if out and lo <= out[-1][1] + 1:
            out[-1] = (out[-1][0], max(out[-1][1], hi))
        else:
            out.append((lo, hi))
    return out


def clip(ranges: Ranges, lo: int, hi: int) -> Ranges:
    return tidy([(max(a, lo), min(b, hi)) for a, b in ranges])


def before(line: Instruction, after: Ranges) -> Ranges:
    """Undo one line: which acc values before it can end up in `after`?"""
    # line ran: undo it. acc + X -> shift back by X; X - acc -> mirror (it undoes itself)
    kind, x, op, limit = line
    if kind == "add":
        moved = [(a - x, b - x) for a, b in after]
    else:
        moved = [(x - b, x - a) for a, b in after]
    if op is None:
        return tidy(moved)
    # with an if: either it ran (value met the condition and was undone above)
    # or it was skipped (value failed the condition and was already in `after`)
    if op == "<":
        runs, skips = (-INF, limit - 1), (limit, INF)
    else:
        runs, skips = (limit + 1, INF), (-INF, limit)
    return tidy(clip(moved, *runs) + clip(after, *skips))


def part2(program):
    # part 2: start from the result 2026 and undo the program from the bottom up
    ranges: Ranges = [(2026, 2026)]
    for line in reversed(program):
        ranges = before(line, ranges)
    assert all(-INF < lo and hi < INF for lo, hi in ranges), "infinitely many"
    return sum(hi - lo + 1 for lo, hi in ranges)
