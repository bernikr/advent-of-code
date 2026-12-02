from collections.abc import Iterable
from itertools import chain, pairwise, starmap

from aocd_runner import aocd_run_solver


def solve(inp: str) -> Iterable[tuple[int, int | str]]:
    yield 1, distance(inp)
    yield 2, distance(sorted(inp, key="rvbgyo".index))


def distance(inp: Iterable[str]) -> int:
    return sum(starmap(pair_distance, pairwise(chain("r", inp))))


def pair_distance(a: str, b: str) -> int:
    order = "roygbv"
    d = order.index(b) - order.index(a)
    return d if d > 0 else d + len(order)


if __name__ == "__main__":
    aocd_run_solver(solve)
