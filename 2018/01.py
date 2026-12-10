import itertools
from typing import Literal
lazy from collections.abc import Iterable

from aoc_utils import sign
from aocd_runner import aocd_run_solver


def solve(inp: str) -> Iterable[tuple[Literal[1, 2], int | str]]:
    inp: list[int] = [int(x) for l in inp.splitlines() for x in l.split(", ")]
    yield 1, sum(inp)

    # not the most robust detection of non-repeating sequences, but it works
    if all(sign(i) == 1 for i in inp) or all(sign(i) == -1 for i in inp):
        return

    seen = set()
    f = 0
    for i in itertools.cycle(inp):
        if f in seen:
            yield 2, f
            break
        seen.add(f)
        f += i


if __name__ == "__main__":
    aocd_run_solver(solve)
