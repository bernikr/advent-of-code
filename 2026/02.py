from itertools import chain, pairwise, starmap
from typing import TYPE_CHECKING, Literal

from aocd_runner import aocd_run_solver

if TYPE_CHECKING:
    from collections.abc import Iterable


def pair_distance(a: str, b: str) -> int:
    order = "roygbv"
    d = order.index(b) - order.index(a)
    return d if d > 0 else d + len(order)


def distance(inp: Iterable[str]) -> int:
    return sum(starmap(pair_distance, pairwise(chain("r", inp))))


def solve(inp: str) -> Iterable[tuple[Literal[1, 2], int]]:
    yield 1, distance(inp)
    yield 2, distance(sorted(inp, key="rvbgyo".index))


if __name__ == "__main__":
    aocd_run_solver(solve)
