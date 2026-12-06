import operator
import re
from collections.abc import Iterable, Iterator
from functools import reduce
from typing import Any

from aocd_runner import NO_EXTRA, aocd_run_solver


def rotate_once(data: list[str]) -> list[str]:
    return ["".join(r) for r in zip(*data[::-1])]


def rotate(data: list[str], rotation: int) -> list[str]:
    if rotation >= 4:
        data = [r[::-1] for r in data]
        rotation -= 4
    while rotation > 0:
        rotation -= 1
        data = rotate_once(data)
    return data


class Tile:
    def __init__(self, idd: int, data: list[str]) -> None:
        self.id = idd
        self.data = data

    def __repr__(self) -> str:
        return f"<Tile: {self.id}>"

    @staticmethod
    def parse_input(s: str) -> "Tile":
        s: list[str] = s.splitlines()
        idd = int(re.findall(r"\d+", s[0])[0])
        data = s[1:]
        return Tile(idd, data)

    def get_edges(self) -> Iterator[str]:
        yield self.data[0]
        yield self.data[-1]
        yield "".join(r[0] for r in self.data)
        yield "".join(r[-1] for r in self.data)
        yield self.data[0][::-1]
        yield self.data[-1][::-1]
        yield "".join(r[0] for r in self.data)[::-1]
        yield "".join(r[-1] for r in self.data)[::-1]

    def get_data(self, rotation: int) -> list[str]:
        data = self.data.copy()
        return rotate(data, rotation)

    def get_edge(self, rotation: int, edge: str) -> str:
        data = self.get_data(rotation)
        if edge == "t":
            return data[0]
        if edge == "b":
            return data[-1]
        if edge == "l":
            return "".join(r[0] for r in data)
        if edge == "r":
            return "".join(r[-1] for r in data)
        raise NotImplementedError


def part1(a: list[Tile]) -> int:
    return reduce(
        operator.mul,
        (
            t.id
            for t in a
            if sum(any(e == e2 for t2 in a for e2 in t2.get_edges() if t2.id != t.id) for e in t.get_edges()) == 4
        ),
    )


def part2(a: list[Tile], grid_size: int) -> int:  # ruff: ignore[complex-structure]
    tiles = {t.id: t for t in a}

    # Create the grid with the ids
    neighbors = {
        t.id: {t2.id for t2 in a for e2 in t2.get_edges() for e in t.get_edges() if t2.id != t.id and e == e2}
        for t in a
    }
    grid = [[None for _ in range(grid_size)] for _ in range(grid_size)]
    # first corner
    grid[0][0] = next(k for k, v in neighbors.items() if len(v) == 2)
    # first edge piece
    grid[0][1] = neighbors[grid[0][0]].pop()
    neighbors[grid[0][1]].remove(grid[0][0])
    # first row
    for i in range(2, grid_size):
        grid[0][i] = next(n for n in neighbors[grid[0][i - 1]] if len(neighbors[n]) <= 3)  # ty: ignore[invalid-argument-type]
        neighbors[grid[0][i - 1]].remove(grid[0][i])  # ty: ignore[invalid-argument-type]
        neighbors[grid[0][i]].remove(grid[0][i - 1])  # ty: ignore[invalid-argument-type]
    # rest of the grid
    for r in range(1, grid_size):
        for c in range(grid_size):
            grid[r][c] = neighbors[grid[r - 1][c]].pop()  # ty: ignore[invalid-argument-type]
            neighbors[grid[r][c]].remove(grid[r - 1][c])  # ty: ignore[invalid-argument-type]
            if c != 0:
                neighbors[grid[r][c - 1]].remove(grid[r][c])  # ty: ignore[invalid-argument-type]
                neighbors[grid[r][c]].remove(grid[r][c - 1])  # ty: ignore[invalid-argument-type]

    # Rotate and flip the tiles
    # first corner
    rotations = {
        grid[0][0]: next(
            r
            for r in range(8)
            if tiles[grid[0][0]].get_edge(r, "r") in tiles[grid[0][1]].get_edges()
            and tiles[grid[0][0]].get_edge(r, "b") in tiles[grid[1][0]].get_edges()  # ty: ignore[invalid-argument-type]
        ),
    }
    # first row
    for i in range(1, grid_size):
        rotations[grid[0][i]] = next(
            r
            for r in range(8)
            if tiles[grid[0][i]].get_edge(r, "l") == tiles[grid[0][i - 1]].get_edge(rotations[grid[0][i - 1]], "r")  # ty: ignore[invalid-argument-type]
        )
    # rest of the grid
    for x in range(1, grid_size):
        for y in range(grid_size):
            rotations[grid[x][y]] = next(
                r
                for r in range(8)
                if tiles[grid[x][y]].get_edge(r, "t") == tiles[grid[x - 1][y]].get_edge(rotations[grid[x - 1][y]], "b")  # ty: ignore[invalid-argument-type]
            )
    # assemble picture
    tile_data = [[tiles[t].get_data(rotations[t]) for t in row] for row in grid]  # ty: ignore[invalid-argument-type]
    picture = [
        "".join(tile_data[row // 8][column // 8][row % 8 + 1][column % 8 + 1] for column in range(grid_size * 8))
        for row in range(grid_size * 8)
    ]
    # count sea monsters
    sea_monster = ["                  # ", "#    ##    ##    ###", " #  #  #  #  #  #   "]

    def count_sea_monsters(picture: list[str]) -> int:
        count = 0
        for r in range(len(picture) - len(sea_monster) + 1):
            for c in range(len(picture[0]) - len(sea_monster[0]) + 1):
                if all(
                    sea_monster[i][j] == " " or picture[r + i][c + j] == "#"
                    for i in range(len(sea_monster))
                    for j in range(len(sea_monster[0]))
                ):
                    count += 1
        return count

    sea_monsters = max(count_sea_monsters(rotate(picture, r)) for r in range(8))
    return sum(r.count("#") for r in picture) - sea_monsters * sum(r.count("#") for r in sea_monster)


def solve(inp: str, extra: dict[str, Any] = NO_EXTRA) -> Iterable[tuple[int, int | str]]:
    grid_size = extra.get("grid_size", 12)

    inp: list[Tile] = [Tile.parse_input(s) for s in inp.split("\n\n")]
    yield 1, part1(inp)
    yield 2, part2(inp, grid_size)


if __name__ == "__main__":
    aocd_run_solver(solve)
