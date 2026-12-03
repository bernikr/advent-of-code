from collections.abc import Iterable
from functools import cache
from itertools import chain
from operator import itemgetter

from aocd_runner import aocd_run_solver


@cache
def compute_mapping(digits: frozenset[frozenset[str]]) -> dict[set[str], int]:
    m = {
        1: next(d for d in digits if len(d) == 2),
        4: next(d for d in digits if len(d) == 4),
        7: next(d for d in digits if len(d) == 3),
        8: next(d for d in digits if len(d) == 7),
    }
    m[9] = next(d for d in digits if len(d) == 6 and m[4].union(m[7]).issubset(d))
    m[6] = next(d for d in digits if len(d) == 6 and len(d.union(m[1])) == 7)
    m[0] = next(d for d in digits if len(d) == 6 and d not in m.values())
    m[5] = next(d for d in digits if len(d) == 5 and d.union(m[6]) == m[6])
    m[3] = next(d for d in digits if len(d) == 5 and d not in m.values() and d.union(m[9]) == m[9])
    m[2] = next(d for d in digits if d not in m.values())
    return {v: k for k, v in m.items()}


def solve(inp: str) -> Iterable[tuple[int, int | str]]:
    inp = inp.replace("|\n", "| ")  # example normailization
    inp = [tuple(list(map(frozenset, x.split(" "))) for x in l.split(" | ")) for l in inp.splitlines()]
    yield 1, sum(len(d) in {2, 3, 4, 7} for d in chain.from_iterable(map(itemgetter(1), inp)))
    yield (
        2,
        sum(
            int("".join(map(str, map(compute_mapping(frozenset(digits)).__getitem__, output))))
            for digits, output in inp
        ),
    )


if __name__ == "__main__":
    aocd_run_solver(solve)
