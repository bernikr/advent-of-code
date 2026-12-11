import re
from typing import Literal
lazy from collections.abc import Iterable

from tqdm import tqdm

from aoc_utils import portion_integer as P  # ruff: ignore[lowercase-imported-as-non-lowercase]
from aocd_runner import aocd_run_solver


def solve(inp: str) -> Iterable[tuple[Literal[1, 2], int | str]]:  # ruff: ignore[complex-structure, too-many-branches]
    inp: list[tuple[str, ...]] = [
        re.match(r"^acc = (acc|-?\d+) ([+-]) (acc|-?\d+)(?: if acc ([<>]) (-?\d+))?$", l).groups()  # ty: ignore[missing-union-attribute]
        for l in inp.splitlines()
    ]

    acc = 2026
    for ins in inp:
        match ins:
            case (_, _, _, ">", val) if acc <= int(val):
                continue
            case (_, _, _, "<", val) if acc >= int(val):
                continue
            case (_, "+", val, _, _):
                acc += int(val)
            case (val, "-", _, _, _):
                acc = int(val) - acc
            case _:
                raise NotImplementedError
    yield 1, acc

    values = P.singleton(2026)
    for ins in tqdm(inp[::-1], miniters=1):
        match ins:
            case (_, "+", val, _, _):
                new = values.apply(lambda x: (x.left, x.lower - int(val), x.upper - int(val), x.right))
            case (val, "-", _, _, _):
                new = values.apply(lambda x: (x.right, int(val) - x.upper, int(val) - x.lower, x.left))
            case _:
                raise NotImplementedError
        match ins:
            case (_, _, _, None, None):
                values = new
            case (_, _, _, ">", split):
                values = (values & P.closed(-P.inf, int(split))) | (new & P.open(int(split), P.inf))
            case (_, _, _, "<", split):
                values = (values & P.closed(int(split), P.inf)) | (new & P.open(-P.inf, int(split)))
            case _:
                raise NotImplementedError
    yield 2, sum(v.upper - v.lower + 1 for v in values)


if __name__ == "__main__":
    aocd_run_solver(solve)
