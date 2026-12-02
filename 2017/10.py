import contextlib
from collections.abc import Iterable
from typing import Any

from aoc_utils import CircularList
from aocd_runner import NO_EXTRA, aocd_run_solver


def part1(inp, n):
    inp = [int(x) for x in inp.split(",")]
    l = CircularList(list(range(n)))
    pos, skip = 0, 0
    for length in inp:
        l[pos : pos + length] = l[pos + length - 1 : pos - 1 : -1]
        pos += length + skip
        skip += 1
    return l[0] * l[1]


def part2(inp, n):
    inp = [ord(x) for x in inp] + [17, 31, 73, 47, 23]
    l = CircularList(list(range(n)))
    pos, skip = 0, 0
    for _ in range(64):
        for length in inp:
            l[pos : pos + length] = l[pos + length - 1 : pos - 1 : -1]
            pos += length + skip
            skip += 1
    dense = [0 for _ in range(16)]
    for i in range(16):
        for j in range(16):
            dense[i] ^= l[i * 16 + j]
    return "".join(format(x, "02x") for x in dense)


def solve(inp: str, extra: dict[str, Any] = NO_EXTRA) -> Iterable[tuple[int, int | str]]:
    n = extra.get("n", 256)
    with contextlib.suppress(ValueError):
        yield 1, part1(inp, n)
    yield 2, part2(inp, n)


if __name__ == "__main__":
    aocd_run_solver(solve)
