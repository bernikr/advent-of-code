# Adapted from https://www.reddit.com/r/adventofcode/comments/rf7onx/2021_day_13_solutions/hocy115/
from collections.abc import Set as AbstractSet
from itertools import pairwise

from .vectors import Vec

LETTERS = {
    # 6 high letters for most days
    6922137: "A",
    15329694: "B",
    6916246: "C",
    16312463: "E",
    16312456: "F",
    6917015: "G",
    10090905: "H",
    7479847: "I",
    3215766: "J",
    10144425: "K",
    8947855: "L",
    6920598: "O",
    15310472: "P",
    15310505: "R",
    7898654: "S",
    10066326: "U",
    8933922: "Y",
    15803535: "Z",
    # 10 high letters for 2018/10
    221386771471407201: "A",
    1126328852231362686: "B",
    549863600932653150: "C",
    1144057308981102655: "E",
    549863601050360029: "G",
    603911296530126945: "H",
    126672675233474716: "J",
    604206430830086305: "K",
    585610922974906431: "L",
    1126328852214319136: "P",
    1126328852281960545: "R",
    603844239923161185: "X",
    1135193120993052735: "Z",
    # 8 high letters for 2018/10 example input
    602972669489: "H",
    15279255: "I",
    # Test pattern for 2019/08 example input
    1: ".",
    3: "⟋",  # ruff: ignore[ambiguous-unicode-character-string]
    # Test pattern for 2021/13 example input
    33080895: "□",
    # Test pattern for 2022/10 example input
    1413477651822850302603906517149416362267066266746895180464729154962067424: "CRT",
}


def ocr(m: AbstractSet[tuple[int, int] | Vec[int]]) -> str:
    mx = max(x for x, _ in m)
    my = max(y for _, y in m)
    s = ""
    splits = [x for x in range(-1, mx + 2) if x not in {p[0] for p in m}]
    for a, b in pairwise(splits):
        binary = "".join("1" if (x, y) in m else "0" for y in range(my + 1) for x in range(a + 1, b))
        if not binary:
            continue
        v = int(binary, base=2)
        try:
            s += LETTERS[v]
        except KeyError:
            letter = "\n".join("".join("▓" if (x, y) in m else " " for x in range(a + 1, b)) for y in range(my + 1))
            print(f"Unknown Letter with id {v}:\n\n{letter}\n")
    return s
