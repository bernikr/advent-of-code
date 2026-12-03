from collections.abc import Iterable

from aoc_utils import ocr
from aocd_runner import aocd_run_solver


def run(prog):
    x = 1
    for ins in prog:
        match ins:
            case ("noop",):
                yield x
            case ("addx", i):
                yield x
                yield x
                x += int(i)


def solve1(inp):
    outputs = list(run(inp))
    return sum(i * outputs[i - 1] for i in [20, 60, 100, 140, 180, 220])


def solve2(inp):
    outputs = list(run(inp))
    disp = set()
    for i, x in enumerate(outputs):
        if i % 40 in [x - 1, x, x + 1]:
            disp.add((i % 40, i // 40))
    return ocr(disp)


def solve(inp: str) -> Iterable[tuple[int, int | str]]:
    inp = [tuple(l.split(" ")) for l in inp.splitlines()]
    yield 1, solve1(inp)
    yield 2, solve2(inp).replace("t1t2t3t4t5t6t7t8", "CRT")


if __name__ == "__main__":
    aocd_run_solver(solve)
