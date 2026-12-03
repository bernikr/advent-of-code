from collections.abc import Iterable
from itertools import combinations
from operator import itemgetter
from typing import Any

from aoc_utils import Vec
from aocd_runner.helper import NO_EXTRA, aocd_run_solver


def solve_part(inp: str, expansion: int) -> int:
    stars = {Vec(x, y) for y, l in enumerate(inp.splitlines()) for x, c in enumerate(l) if c == "#"}
    for i in reversed(range(max(map(itemgetter(0), stars)))):
        if not any(s[0] == i for s in stars):
            stars = {s + Vec(expansion - 1, 0) if s[0] > i else s for s in stars}
    for i in reversed(range(max(map(itemgetter(1), stars)))):
        if not any(s[1] == i for s in stars):
            stars = {s + Vec(0, expansion - 1) if s[1] > i else s for s in stars}
    return sum((a - b).manhatten() for a, b in combinations(stars, 2))


def solve(inp: str, extra: dict[str, Any] = NO_EXTRA) -> Iterable[tuple[int, int | str]]:
    yield 1, solve_part(inp, 2)
    yield 2, solve_part(inp, extra.get("expansion_factor", 1000000))


if __name__ == "__main__":
    aocd_run_solver(solve)
