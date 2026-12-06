from typing import TYPE_CHECKING, Literal

from aocd_runner import aocd_run_solver

if TYPE_CHECKING:
    from collections.abc import Iterable


class InvalidCode(BaseException):
    pass


def merge_letter(a: str, b: str) -> str:
    match (a, b):
        case (x, y) if x == y:
            return x
        case ("?", x):
            return x
        case (x, "?"):
            return x
    raise InvalidCode


def merge_pattern(a: str, b: str) -> str:
    return "".join(map(merge_letter, a, b, strict=False))


def is_valid(code: str, pattern_len: int) -> bool:
    pattern: str = code[:pattern_len]
    for i in range(pattern_len, len(code), pattern_len):
        try:
            pattern = merge_pattern(pattern, code[i : i + pattern_len])
        except InvalidCode:
            return False
    return True


def cost(code: str) -> int:
    for i in range(1, len(code)):
        if is_valid(code, i):
            return i
    return len(code)


def solve(inp: str) -> Iterable[tuple[Literal[1, 2], int]]:
    yield 1, sum(cost(c) for c in inp.splitlines())
    yield 2, cost(inp.replace("\n", ""))


if __name__ == "__main__":
    aocd_run_solver(solve)
