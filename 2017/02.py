import contextlib
from collections.abc import Iterable
from itertools import permutations

from aocd_runner import aocd_run_solver


def solve(inp: str) -> Iterable[tuple[int, int | str]]:
    inp = [list(map(int, l.split())) for l in inp.splitlines()]
    yield 1, sum(max(l) - min(l) for l in inp)
    with contextlib.suppress(RuntimeError):
        yield 2, sum(next(a // b for a, b in permutations(l, 2) if a % b == 0) for l in inp)


if __name__ == "__main__":
    aocd_run_solver(solve)
