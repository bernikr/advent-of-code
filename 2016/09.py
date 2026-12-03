import re
from collections.abc import Iterable
from typing import Any

from aocd_runner import NO_EXTRA, aocd_run_solver


def decode(s: str) -> str:
    decoded = ""
    encoded = s
    while len(encoded) > 0:
        m = re.search(r"\((\d+)x(\d+)\)", encoded)
        if m is None:
            decoded += encoded
            break
        l, t = tuple(map(int, m.groups()))
        decoded += encoded[: m.start()]
        decoded += encoded[m.end() : m.end() + l] * t
        encoded = encoded[m.end() + l :]
    return decoded


def calculate_length(s: str) -> int:
    m = re.search(r"\((\d+)x(\d+)\)", s)
    if m is None:
        return len(s)
    l, t = tuple(map(int, m.groups()))
    return m.start() + t * calculate_length(s[m.end() : m.end() + l]) + calculate_length(s[m.end() + l :])


def solve(inp: str, extra: dict[str, Any] = NO_EXTRA) -> Iterable[tuple[int, int | str]]:
    yield 1, len(decode(inp))
    yield 2, calculate_length(inp)


if __name__ == "__main__":
    aocd_run_solver(solve)
