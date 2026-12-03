from collections.abc import Iterable

from aocd_runner import aocd_run_solver


def solve(inp: str) -> Iterable[tuple[int, int | str]]:
    won = [len(a & b) for a, b in ((set(x.split()) for x in l.split(":")[1].split("|")) for l in inp.splitlines())]
    yield 1, sum(int(2 ** (i - 1)) for i in won)
    cards = [1] * len(won)
    for i in range(len(won)):
        for j in range(won[i]):
            cards[i + j + 1] += cards[i]
    yield 2, sum(cards)


if __name__ == "__main__":
    aocd_run_solver(solve)
