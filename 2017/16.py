import re
from collections.abc import Iterable
from itertools import count
from typing import Any

from aocd_runner import NO_EXTRA, aocd_run_solver


def do_dance(dance: list[tuple[Any, ...]], l: list[str]) -> list[str]:
    for ins in dance:
        match ins:
            case ("s", a, None):
                l = l[-a:] + l[:-a]
            case ("x", a, b):
                l[a], l[b] = l[b], l[a]
            case ("p", a, b):
                l = [a if c == b else b if c == a else c for c in l]
            case x:
                raise NotImplementedError(x)
    return l


def parse_maybe(x: str | None) -> str | int | None:
    if x is None:
        return None
    try:
        return int(x)
    except ValueError:
        return x


def solve(inp: str, extra: dict[str, Any] = NO_EXTRA) -> Iterable[tuple[int, int | str]]:
    n_programs = extra.get("n_programs", 16)
    iterations = extra.get("iterations", 1_000_000_000)
    inp = [tuple(map(parse_maybe, re.match(r"^([sxp])(\w|\d+)(?:/(\w|\d+))?$", l).groups())) for l in inp.split(",")]

    yield 1, "".join(do_dance(inp, [chr(ord("a") + i) for i in range(n_programs)]))

    cyclelen = 0
    l = [chr(ord("a") + i) for i in range(n_programs)]
    start = l.copy()
    for i in count():
        l = do_dance(inp, l)
        if l == start:
            cyclelen = i + 1
            break
    for i in range(iterations % cyclelen):
        l = do_dance(inp, l)
    yield 2, "".join(l)


if __name__ == "__main__":
    aocd_run_solver(solve)
