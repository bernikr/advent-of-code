from aocd_runner import NO_EXTRA, aocd_run_solver


def generate_dragon_curve(a):
    while True:
        yield a
        b = a[::-1].replace("0", "t").replace("1", "0").replace("t", "1")
        a = a + "0" + b


def checksum(s):
    if len(s) % 2 == 1:
        return s
    return checksum("".join("1" if a == b else "0" for a, b in zip(s[::2], s[1::2])))


def calculate_checksum_for_disk(inp, l):
    return checksum(next(s for s in generate_dragon_curve(inp) if len(s) >= l)[0:l])


def solve(inp: str, extra: dict[str, Any] = NO_EXTRA) -> Iterable[tuple[int, int | str]]:
    yield 1, calculate_checksum_for_disk(inp, extra.get("disk_length", 272))
    yield 2, calculate_checksum_for_disk(inp, extra.get("disk_length", 35651584))


if __name__ == "__main__":
    aocd_run_solver(solve)
