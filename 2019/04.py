from itertools import groupby, pairwise
from typing import Literal
lazy from collections.abc import Iterable

from aocd_runner import aocd_run_solver


def solve(inp: str) -> Iterable[tuple[Literal[1, 2], int | str]]:
    start, stop = tuple(map(int, inp.split("-")))
    stop += 1
    yield (
        1,
        sum(
            any(a == b for a, b in pairwise(str(i))) and all(a <= b for a, b in pairwise(str(i)))
            for i in range(start, stop)
        ),
    )
    yield (
        2,
        sum(
            any(len(list(a[1])) == 2 for a in groupby(str(i))) and all(a <= b for a, b in pairwise(str(i)))
            for i in range(start, stop)
        ),
    )


if __name__ == "__main__":
    aocd_run_solver(solve)
