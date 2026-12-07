import re
from typing import TYPE_CHECKING, Literal

from sympy import linsolve, symbols

from aocd_runner import aocd_run_solver

if TYPE_CHECKING:
    from collections.abc import Iterable


def solve(inp: str) -> Iterable[tuple[Literal[1, 2], int | str]]:  # ruff: ignore[too-many-locals]
    rules: list[tuple[str | None]] = [
        tuple(
            re.match(
                r"^([A-Z]+) is (?:(?:at )?\+?(\-?\d+),\+?(\-?\d+)(?: from ([A-Z]+))?|between ([A-Z]+) and ([A-Z]+))$",
                l,
            ).groups(),  # ty: ignore[missing-union-attribute]
        )
        for l in inp.splitlines()
    ]  # ty: ignore[invalid-assignment]

    eqs = []
    for r in rules:
        match r:
            case (a, x, y, None, None, None):
                a_x, a_y = symbols(f"{a}_x {a}_y")
                eqs += [
                    a_x - int(x),
                    a_y - int(y),
                ]
            case (a, x, y, b, None, None):
                a_x, a_y, b_x, b_y = symbols(f"{a}_x {a}_y {b}_x {b}_y")
                eqs += [
                    b_x + int(x) - a_x,
                    b_y + int(y) - a_y,
                ]
            case (a, None, None, None, b, c):
                a_x, a_y, b_x, b_y, c_x, c_y = symbols(f"{a}_x {a}_y {b}_x {b}_y {c}_x {c}_y")
                eqs += [
                    b_x + c_x - 2 * a_x,
                    b_y + c_y - 2 * a_y,
                ]
            case _:
                raise NotImplementedError

    syms = list(set().union(*(e.free_symbols for e in eqs)))
    sol_tuple = next(iter(linsolve(eqs, syms)))
    sol = dict(zip((s.name for s in syms), sol_tuple))
    yield 1, f"{sol['SHOVEL_x']},{sol['SHOVEL_y']}"
    if "X_x" in sol:
        yield 2, f"{sol['X_x']},{sol['X_y']}"


if __name__ == "__main__":
    aocd_run_solver(solve)
