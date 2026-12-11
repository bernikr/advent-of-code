from collections import Counter
from collections.abc import Iterable
from functools import reduce
from operator import itemgetter
from typing import Any

from aoc_utils import ocr
from aocd_runner import NO_EXTRA, aocd_run_solver


def split_by_length(s, l):
    return (s[y - l : y] for y in range(l, len(s) + l, l))


def part1(a):
    m = min((Counter(i) for i in a), key=itemgetter("0"))
    return m["1"] * m["2"]


def overlay_img(x, y):
    return "".join(overlay_px(a, b) for a, b in zip(x, y))


def overlay_px(x, y):
    if y == "2":
        return x
    else:
        return y


def part2(a, w):
    res = reduce(overlay_img, reversed(a))
    return ocr({(x, y) for y, l in enumerate(split_by_length(res, w)) for x, c in enumerate(l) if c == "1"})


def solve(inp: str, extra: dict[str, Any] = NO_EXTRA) -> Iterable[tuple[int, int | str]]:
    w, h = extra.get("image_width", 25), extra.get("image_height", 6)
    inp = list(split_by_length(inp, w * h))
    yield 1, part1(inp)
    yield 2, part2(inp, w)


if __name__ == "__main__":
    aocd_run_solver(solve)
