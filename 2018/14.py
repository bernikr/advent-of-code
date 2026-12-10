from typing import Literal
lazy from collections.abc import Iterable

from aocd_runner import aocd_run_solver


def solve(inp: str) -> Iterable[tuple[Literal[1, 2], int | str]]:
    inpn = int(inp)
    inpl = len(inp)
    board = "37"
    elves = [0, 1]
    part1 = inpl > 7  # only do part 1 for short enough inputs
    part2 = False
    while True:
        board += str(int(board[elves[0]]) + int(board[elves[1]]))
        elves = [(e + 1 + int(board[e])) % len(board) for e in elves]
        if not part1 and len(board) > inpn + 10:
            yield 1, board[inpn : inpn + 10]
            part1 = True
        if not part2 and (inp == board[-inpl:] or inp == board[-inpl - 1 : -1]):
            yield 2, board.find(inp)
            part2 = True
        if part1 and part2:
            return


if __name__ == "__main__":
    aocd_run_solver(solve)
