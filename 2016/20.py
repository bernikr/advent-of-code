from collections.abc import Iterable
from typing import Any

from aocd_runner import NO_EXTRA, aocd_run_solver


def solve(inp: str, extra: dict[str, Any] = NO_EXTRA) -> Iterable[tuple[int, int | str]]:
    max_val = extra.get("max_val", 4294967295)
    inp = [tuple(map(int, l.split("-"))) for l in inp.splitlines()]

    i = 0
    while any(a <= i <= b for a, b in inp):
        for a, b in inp:
            if a <= i <= b:
                i = b + 1
    yield 1, i

    i = 0
    valid = 0
    while i <= max_val:
        while any(a <= i <= b for a, b in inp):
            for a, b in inp:
                if a <= i <= b:
                    i = b + 1
        if i <= max_val:
            valid += 1
            i += 1
    yield 2, valid


if __name__ == "__main__":
    aocd_run_solver(solve)
