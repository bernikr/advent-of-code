import math
from typing import TYPE_CHECKING, Literal

from aocd_runner import aocd_run_solver

if TYPE_CHECKING:
    from collections.abc import Iterable


def letter_at(seed: str, i: int) -> str:
    if i <= len(seed):
        return seed[i - 1]
    needed_steps = math.ceil((math.sqrt(8 * (i - len(seed)) + 1) - 1) / 2)  # reverse triangular number
    pos_in_step = i - len(seed) - needed_steps * (needed_steps - 1) // 2
    return letter_at(seed, 2 * needed_steps - pos_in_step)


def solve(inp: str) -> Iterable[tuple[Literal[1, 2], int | str]]:
    seed, start, length = [l.split(": ")[1] for l in inp.splitlines()]
    start, length = int(start), int(length)
    yield 1, "".join(letter_at(seed, i) for i in range(start, start + length))
    yield 2, "".join(letter_at(seed, i) for i in range(start + 100000000000000, start + 100000000000000 + length))


if __name__ == "__main__":
    aocd_run_solver(solve)
