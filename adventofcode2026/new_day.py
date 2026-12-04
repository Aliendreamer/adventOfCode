"""Usage: python new_day.py <day> -- scaffolds dayN/ with a template and empty inputs."""
import sys
from pathlib import Path

TEMPLATE = '''from helpers import read_lines


def parse(day: int, test):
    return read_lines(day, test)


def part1(lines):
    return None


def part2(lines):
    return None
'''

day = int(sys.argv[1])
d = Path(__file__).parent / f"day{day}"
d.mkdir(exist_ok=True)
f = d / f"day{day}.py"
if not f.exists():
    f.write_text(TEMPLATE)
for name in ("input.txt", "test_input.txt"):
    (d / name).touch()
print(f"ready: {d}")
