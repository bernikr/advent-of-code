from typing import TYPE_CHECKING, Any, Literal

from aocd_runner import NO_EXTRA, aocd_run_solver

if TYPE_CHECKING:
    from collections.abc import Iterable


def solve(inp: str, extra: dict[str, Any] = NO_EXTRA) -> Iterable[tuple[Literal[1, 2], int | str]]:
    inp: list[str] = inp.splitlines()
    print(inp)
    yield 1, ""


if __name__ == "__main__":
    aocd_run_solver(solve)
