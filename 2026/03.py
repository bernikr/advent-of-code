from itertools import combinations, permutations
from typing import TYPE_CHECKING, Literal

from aoc_utils import create_map
from aocd_runner import aocd_run_solver

if TYPE_CHECKING:
    from collections.abc import Iterable


def solve(inp: str) -> Iterable[tuple[Literal[1, 2], int]]:
    trees = {v for v, c in create_map(inp).items() if c == "#"}
    count = 0
    for x in {p[0] for p in trees}:
        for (_, a), (_, b) in combinations(sorted(p for p in trees if p[0] == x), 2):
            if (x + b - a, a) in trees and (x + b - a, b) in trees:
                count += 1
    yield 1, count
    count = 0
    for a, b in permutations(trees, 2):
        if (a + (b - a).turn_left()) in trees and (b + (b - a).turn_left()) in trees:
            count += 1
    yield 2, count // 4


if __name__ == "__main__":
    aocd_run_solver(solve)
