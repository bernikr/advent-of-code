from itertools import chain
from typing import TYPE_CHECKING, Literal

from sympy.polys.galoistools import linear_congruence

from aocd_runner import aocd_run_solver

if TYPE_CHECKING:
    from collections.abc import Iterable

Action = Literal["inc", "cut", "new"]


def parse_line(l: str) -> tuple[Action, int]:
    if l.startswith("deal with increment "):
        return "inc", int(l[20:])
    if l.startswith("cut "):
        return "cut", int(l[4:])
    if l == "deal into new stack":
        return "new", 0
    raise NotImplementedError


def deal_new(cards: list[int]) -> list[int]:
    return list(reversed(cards))


def cut(cards: list[int], n: int) -> list[int]:
    return cards[n:] + cards[:n]


def deal_inc(cards: list[int], n: int) -> list[int]:
    res = [-1 for _ in cards]
    for i, c in enumerate(cards):
        res[(i * n) % len(cards)] = c
    return res


def part1(inp: list[tuple[Action, int]]) -> int:
    deck: list[int] = list(range(10007))
    for op, n in inp:
        if op == "cut":
            deck = cut(deck, n)
        if op == "inc":
            deck = deal_inc(deck, n)
        if op == "new":
            deck = deal_new(deck)
    return deck.index(2019)


def simplify(ops: Iterable[tuple[Action, int]], N: int = 10007) -> list[tuple[Action, int]]:  # ruff: ignore[invalid-argument-name]
    nops: list[tuple[Action, int]] = []
    for op, n in ops:
        if op != "new":
            nops.append((op, n))
        else:
            nops.extend((("inc", N - 1), ("cut", 1)))
    ops = nops
    while len(ops) > 2:
        nops = []
        i = 0
        while i < len(ops):
            if i == len(ops) - 1:
                nops.append(ops[i])
                i += 1
            else:
                a, an = ops[i]
                b, bn = ops[i + 1]
                if a == b == "cut":
                    nops.append(("cut", (an + bn) % N))
                    i += 2
                elif a == b == "inc":
                    nops.append(("inc", (an * bn) % N))
                    i += 2
                elif a == "cut" and b == "inc":
                    nops.append(("inc", bn))
                    nops.append(("cut", (an * bn) % N))
                    i += 2
                else:
                    nops.append((a, an))
                    i += 1
        ops = nops
    return ops


def create_multi_shuffle(ops: list[tuple[Action, int]], n: int, N: int = 10007) -> list[tuple[Action, int]]:  # ruff: ignore[invalid-argument-name]
    n_bin = format(n, "b")
    ops = simplify(ops, N=N)
    shuffle_powers = [[] for _ in n_bin]
    shuffle_powers[0] = ops
    for i in range(1, len(shuffle_powers)):
        shuffle_powers[i] = simplify(shuffle_powers[i - 1] * 2, N=N)
    return simplify(chain.from_iterable(shuffle_powers[i] for i, b in enumerate(reversed(n_bin)) if b == "1"), N=N)


def part2(inp: list[tuple[Action, int]]) -> int:
    shuffles = 101741582076661
    deck_size = 119315717514047
    ops: list[tuple[Action, int]] = inp.copy()
    ops = create_multi_shuffle(ops, shuffles, deck_size)
    assert len(ops) == 2
    return int(linear_congruence(ops[0][1], 2020 + ops[1][1], deck_size)[0])


def solve(inp: str) -> Iterable[tuple[Literal[1, 2], int | str]]:
    inp: list[tuple[Action, int]] = [parse_line(l) for l in inp.splitlines()]
    yield 1, part1(inp)
    yield 2, part2(inp)


if __name__ == "__main__":
    aocd_run_solver(solve)
