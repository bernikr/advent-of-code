from collections.abc import Iterable
from itertools import combinations, permutations

from aoc_utils import create_map
from aocd_runner import aocd_run_solver


def solve(inp: str) -> Iterable[tuple[int, int | str]]:
    mapp = {v for v, c in create_map(inp).items() if c == "#"}
    count = 0
    for x in {p[0] for p in mapp}:
        for (_, a), (_, b) in combinations(sorted(p for p in mapp if p[0] == x), 2):
            if (x + b - a, a) in mapp and (x + b - a, b) in mapp:
                count += 1
    yield 1, count
    count = 0
    for a, b in permutations(mapp, 2):
        if (a + (b - a).turn_left()) in mapp and (b + (b - a).turn_left()) in mapp:
            count += 1
    yield 2, count // 4


if __name__ == "__main__":
    aocd_run_solver(solve)
