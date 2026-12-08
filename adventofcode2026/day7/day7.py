import re
from fractions import Fraction

from helpers import read_lines

# One rule per input line. A name can appear in several rules (all must hold).
#   ("at", name, x, y)
#   ("from", name, other, dx, dy)
#   ("between", name, p, q)
Rule = tuple

# An equation:  sum(coef * location) = (x, y)
# stored as ({location: coef}, (x, y)). x and y share the same coefficients.
Row = tuple[dict[str, Fraction], tuple[Fraction, Fraction]]


def parse(day: int, test) -> list[Rule]:
    rules: list[Rule] = []
    for line in read_lines(day, test):
        if m := re.fullmatch(r"([A-Z]+) is at (-?\d+),(-?\d+)", line):
            # "A is at 10606,13707" -> known coordinates
            name, x, y = m.groups()
            rules.append(("at", name, int(x), int(y)))
        elif m := re.fullmatch(r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)", line):
            # "B is +17,-161 from A" -> A's position plus an offset
            name, dx, dy, other = m.groups()
            rules.append(("from", name, other, int(dx), int(dy)))
        elif m := re.fullmatch(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
            # "D is between E and B" -> halfway between two locations
            name, p, q = m.groups()
            rules.append(("between", name, p, q))
        else:
            raise ValueError(f"can't read line: {line!r}")
    return rules


def equation(rule: Rule) -> Row:
    """Turn one input line into an equation."""
    kind, name = rule[0], rule[1]
    if kind == "at":       # A = (x, y)
        terms, rhs = [(name, 1)], (rule[2], rule[3])
    elif kind == "from":   # B - A = (dx, dy)
        terms, rhs = [(name, 1), (rule[2], -1)], (rule[3], rule[4])
    else:                  # 2C - B - D = 0   ("C is halfway" means 2C = B + D)
        terms, rhs = [(name, 2), (rule[2], -1), (rule[3], -1)], (0, 0)
    coefs: dict[str, Fraction] = {}
    for v, c in terms:
        coefs[v] = coefs.get(v, Fraction(0)) + c
    return {v: c for v, c in coefs.items() if c}, (Fraction(rhs[0]), Fraction(rhs[1]))


def subtract(row: Row, k: Fraction, other: Row) -> Row:
    """row - k * other, dropping any location whose coefficient becomes 0."""
    coefs, (rx, ry) = row
    ocoefs, (ox, oy) = other
    new = dict(coefs)
    for v, c in ocoefs.items():
        nc = new.get(v, 0) - k * c
        if nc:
            new[v] = nc
        else:
            new.pop(v, None)
    return new, (rx - k * ox, ry - k * oy)


def eliminate(rules: list[Rule]) -> dict:
    """Gaussian elimination: go through the equations in order, using what we
    already know. pins[v] says "v = (x, y) minus some still-unknown locations";
    it can be a half-finished answer like C = 7 + D/2."""
    pins: dict[str, Row] = {}

    for rule in rules:
        row = equation(rule)
        # substitute every location that already has a pin
        for v in list(row[0]):
            if v in pins and v in row[0]:
                row = subtract(row, row[0][v], pins[v])

        coefs, (rx, ry) = row
        if not coefs:
            # nothing left over: a repeat line, it just has to say 0 = 0
            assert rx == 0 and ry == 0, f"contradiction at {rule}"
            continue

        # new pin for the first location left, divided so its coefficient is 1
        v, c = next(iter(coefs.items()))
        row = {w: wc / c for w, wc in coefs.items()}, (rx / c, ry / c)

        # tidy-up: plug the new pin into every older pin that mentions v
        for u, urow in pins.items():
            if v in urow[0]:
                pins[u] = subtract(urow, urow[0][v], row)
        pins[v] = row

    # fully known = the pin mentions nothing but the location itself
    return {v: rhs for v, (coefs, rhs) in pins.items() if list(coefs) == [v]}


def show(pos) -> str:
    x, y = pos
    return f"{x},{y}"


def part1(rules: list[Rule]):
    return show(eliminate(rules)["SHOVEL"])


def part2(rules: list[Rule]):
    known = eliminate(rules)
    if "X" not in known:
        return None  # the example has no X
    return show(known["X"])
