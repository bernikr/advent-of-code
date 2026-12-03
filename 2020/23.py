from collections.abc import Iterable

from aocd_runner import aocd_run_solver


def part1(a):
    res = "".join(map(str, play_linked_list(a, 100)))
    return (res + res).split("1")[1]


class Cup:
    class CupIter:
        def __init__(self, cup):
            self.current = cup
            self.first = cup
            self.is_first = True

        def __next__(self):
            if not self.is_first and self.current == self.first:
                raise StopIteration
            self.is_first = False
            c = self.current
            self.current = self.current.next
            return c.n

    def __init__(self, n, next=None):
        self.n = n
        self.next = next

    def __repr__(self):
        return "<Cup: {}>".format(self.n)

    def __iter__(self):
        return Cup.CupIter(self)


# still very slow but manages part 2 in like a few minutes
def play_linked_list(starting_arrangement, rounds):
    max_num = max(starting_arrangement)
    # setup linked list and lookup list
    l = [None] * (len(starting_arrangement) + 1)
    current_cup = None
    prev_cup = None
    for i in starting_arrangement:
        l[i] = Cup(i)
        if current_cup is None:
            current_cup = l[i]
        if prev_cup is not None:
            prev_cup.next = l[i]
        prev_cup = l[i]
    prev_cup.next = current_cup
    for _ in range(rounds):
        first_pickup_node = current_cup.next
        pickup_nums = [first_pickup_node.n, first_pickup_node.next.n, first_pickup_node.next.next.n]
        next_num = next(
            j for j in ((current_cup.n - i + max_num - 2) % max_num + 1 for i in range(4)) if j not in pickup_nums
        )
        next_node = l[next_num]
        # rearange nodes
        current_cup.next = first_pickup_node.next.next.next
        first_pickup_node.next.next.next = next_node.next
        next_node.next = first_pickup_node
        # advance to next node
        current_cup = current_cup.next
    return list(current_cup)


def part2(a):
    max_num = max(a)
    res = play_linked_list(a + [i for i in range(max_num + 1, 1000001)], 10000000)
    res = res + res
    i = res.index(1)
    return res[i + 1] * res[i + 2]


def solve(inp: str) -> Iterable[tuple[int, int | str]]:
    inp = list(map(int, inp))
    yield 1, part1(inp)
    yield 2, part2(inp)


if __name__ == "__main__":
    aocd_run_solver(solve)
