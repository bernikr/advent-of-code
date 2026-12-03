import re
from collections.abc import Iterable

from aoc_utils import ocr
from aocd_runner import aocd_run_solver


def fold(ins, coords):
    res = set()
    d, line = ins
    for x, y in coords:
        if d == "x" and x > line:
            x = 2 * line - x
        elif d == "y" and y > line:
            y = 2 * line - y
        res.add((x, y))
    return res


def solve(inp: str) -> Iterable[tuple[int, int | str]]:
    coords, ins = inp.split("\n\n")
    coords = [tuple(map(int, l.split(","))) for l in coords.splitlines()]
    ins = [(a, int(b)) for a, b in (re.match(r"^fold along ([xy])=(\d+)$", l).groups() for l in ins.splitlines())]
    inp = (coords, ins)
    yield 1, len(fold(ins[0], coords))
    for i in ins:
        coords = fold(i, coords)
    yield 2, ocr(coords)


if __name__ == "__main__":
    aocd_run_solver(solve)
