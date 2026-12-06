import re
from collections.abc import Iterable
from math import sqrt
from typing import Any, Literal

import networkx as nx
import numpy as np

from aoc_utils import Vec
from aocd_runner import NO_EXTRA, aocd_run_solver


def solve(inp: str, extra: dict[str, Any] = NO_EXTRA) -> Iterable[tuple[Literal[1, 2], int | str]]:
    inp: list[tuple[int, ...]] = [tuple(map(int, re.findall(r"\d+", l))) for l in inp.splitlines()]
    g: nx.Graph[int] = nx.Graph()
    for a, *b in inp:
        g.add_edges_from((a, c) for c in b)

    size = sqrt(len(g))
    # pick two adjacent corners
    corners = {v for v in g if g.degree(v) == 2}
    a = next(iter(corners))  # define as (0, 0)
    b = next(v for v in corners if nx.shortest_path_length(g, a, v) == size - 1)  # define as (size-1, 0)

    lena = nx.shortest_path_length(g, a)
    lenb = nx.shortest_path_length(g, b)

    grid: dict[int, Vec] = {}
    for v in g:
        row = int((lena[v] + lenb[v] - size + 1) // 2)
        col = int(lena[v] - row)
        grid[v] = Vec(col, row)

    yield 1, next(v for v in g if grid[v] == Vec(size // 2, size // 2))

    params = {"x1": 47, "y1": 30, "x2": 29, "y2": 59, "x3": 56, "y3": 35, "pk": 2026}
    params.update(extra)
    transform = np.linalg.solve(
        np.array(
            [
                [*grid[1], 1],
                [*grid[2], 1],
                [*grid[3], 1],
            ],
        ),
        np.array(
            [
                [params["x1"], params["y1"], 1],
                [params["x2"], params["y2"], 1],
                [params["x3"], params["y3"], 1],
            ],
        ),
    )
    res = np.matmul(np.array([*grid[params["pk"]], 1]), transform)
    yield 2, f"{int(res[0])},{int(res[1])}"


if __name__ == "__main__":
    aocd_run_solver(solve)
