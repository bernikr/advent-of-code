from functools import reduce
from itertools import chain, cycle, repeat
from typing import Any, Literal
lazy from collections.abc import Iterable

from tqdm import tqdm

from aocd_runner import NO_EXTRA, aocd_run_solver

base_pattern = [0, 1, 0, -1]


def get_pattern(index):
    return list(chain.from_iterable(repeat(e, index + 1) for e in base_pattern))[1:] + [base_pattern[0]]


def apply_pattern(inp, pattern):
    return abs(sum(a * b for a, b in zip(inp, cycle(pattern)))) % 10


def phase(inp):
    return [apply_pattern(inp, get_pattern(i)) for i in range(len(inp))]


def part1(inp, its):
    return "".join(map(str, reduce(lambda x, _: phase(x), range(its), inp)[:8]))


def part2(inp, its):
    start = int("".join(map(str, inp[:7])))
    a = inp * 10000
    assert start >= len(a) / 2, "This method only works for special cases"
    a = a[start:]
    for _ in tqdm(range(its)):
        out = []
        s = sum(a)
        for n in a:
            out.append(s % 10)
            s -= n
        a = out
    return "".join(map(str, a[:8]))


def solve(inp: str, extra: dict[str, Any] = NO_EXTRA) -> Iterable[tuple[Literal[1, 2], int | str]]:
    iterations = extra.get("iterations", 100)
    inp: list[int] = list(map(int, inp))
    yield 1, part1(inp, iterations)
    yield 2, part2(inp, iterations)


if __name__ == "__main__":
    aocd_run_solver(solve)
