from collections.abc import Iterable
from itertools import pairwise, starmap

from aocd_runner import aocd_run_solver


def solve(inp: str) -> Iterable[tuple[int, int | str]]:
    yield 1, sum(starmap(distance, pairwise("r" + inp)))


def distance(a: str, b: str) -> int:
    order = "roygbv"
    d = order.index(b) - order.index(a)
    if d <= 0:
        d += len(order)
    return d


if __name__ == "__main__":
    aocd_run_solver(solve, skip_examples=True)
