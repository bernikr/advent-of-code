from aocd_runner import NO_EXTRA, aocd_run_solver


def look_and_say(s):
    out = ""
    char = s[0]
    count = 1
    for c in s[1:]:
        if c != char:
            out += str(count) + char
            char = c
            count = 1
        else:
            count += 1
    out += str(count) + char
    return out


def solve(inp, part1):
    for _ in range(40 if part1 else 50):
        inp = look_and_say(inp)
    return len(inp)


def solve(inp: str, extra=NO_EXTRA):
    for i in range(50):
        if i == extra.get("iterations", 40):
            yield 1, len(inp)
        inp = look_and_say(inp)
    yield 2, len(inp)


if __name__ == "__main__":
    aocd_run_solver(solve)
