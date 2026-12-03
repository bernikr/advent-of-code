from collections.abc import Iterable
from itertools import combinations
from typing import Any

from aocd_runner import NO_EXTRA, aocd_run_solver


# TODO example does not provide preamble as extra
def solve(inp: str, extra: dict[str, Any] = NO_EXTRA) -> Iterable[tuple[int, int | str]]:
    preamble = extra.get("preamble", 25)
    inp = [int(l) for l in inp.splitlines()]
    res = next(
                n
                for i, n in enumerate(inp[preamble:])
                if not any(x + y == n for x, y in combinations(inp[i : preamble + i], 2))
            )
    yield 1, res

    for i in range(len(inp)):
        sum = 0
        for j in range(i, len(inp)):
            sum += inp[j]
            if sum == res:
                yield 2, min(inp[i : j + 1]) + max(inp[i : j + 1])
                return
            elif sum > res:
                break


if __name__ == "__main__":
    aocd_run_solver(solve, skip_examples=True)
