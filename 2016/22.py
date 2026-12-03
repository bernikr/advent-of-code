import re
from collections.abc import Iterable
from itertools import count, product

from aoc_utils import Vec, dirs4
from aocd_runner import aocd_run_solver


def part2(inp: dict[Vec, tuple[int, int]]) -> int:
    mapp = inp.copy()
    hole, holecap = next((c, a) for c, (u, a) in mapp.items() if u == 0)
    boundary = {(hole, Vec(max(x for x, y in mapp if y == 0), 0))}
    visited = boundary.copy()
    for i in count(1):
        nb = set()
        for h, t in boundary:
            for d in dirs4:
                if h == (0, 0) and t == h + d:
                    return i
                if mapp.get(h + d, (holecap + 1, 0))[0] <= holecap:
                    ns = (h + d, h) if h + d == t else (h + d, t)
                    if ns not in visited:
                        nb.add(ns)
                        visited.add(ns)
        boundary = nb
    return -1


def solve(inp: str) -> Iterable[tuple[int, int | str]]:
    inp = {
        Vec(x, y): (u, a)
        for x, y, u, a in (
            tuple(map(int, re.match(r"^/dev/grid/node-x(\d+)-y(\d+)\s+\d+T\s+(\d+)T\s+(\d+)T\s+\d+%$", l).groups()))
            for l in inp.split("Use%\n")[1].splitlines()
        )
    }
    yield 1, sum(c1 != c2 and u1 != 0 and u1 <= a2 for (c1, (u1, a1)), (c2, (u2, a2)) in product(inp.items(), repeat=2))
    yield 2, part2(inp)


if __name__ == "__main__":
    aocd_run_solver(solve)
