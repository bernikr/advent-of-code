# Adapted from https://www.reddit.com/r/adventofcode/comments/rf7onx/2021_day_13_solutions/hocy115/
from itertools import pairwise
lazy from collections.abc import Set as AbstractSet

lazy from .vectors import Vec

LETTERS = {
    0: "",  # empty, might be space in the future?
    # 6 high letters for most days
    8276255: "A",
    5937791: "B",
    4855902: "C",
    8821375: "E",
    8555071: "F",
    6183006: "G",
    16548415: "H",
    238743: "I",
    8910912: "I",  # prepended with 1 empty col
    16388162: "J",
    8741439: "K",
    266367: "L",
    8001630: "O",
    6441279: "P",
    6711615: "R",
    9066841: "S",
    16257150: "U",
    807432752: "Y",
    13015395: "Z",
    # 10 high letters for 2018/10
    287404110897234175: "A",
    538779975069239295: "B",
    291046776798447102: "C",
    578186471808731135: "E",
    323716582974424574: "G",
    1151830823465419775: "H",
    577585004017615878: "J",
    577870468019700735: "K",
    1127000493262847: "L",
    868293180137878275: "X",
    1010567220391585287: "Z",
    # 8 high letters for 2018/10 example input
    1095486148863: "H",
    8519553: "I",
    # Test pattern for 2019/08 example input
    1: ".",
    3: "⟋",  # ruff: ignore[ambiguous-unicode-character-string]
    # Test pattern for 2021/13 example input
    33080895: "□",
    # Test pattern for 2022/10 example input
    63320713879129326104053678202066923476473723469502281877929730290614271: "CRT",
}


def ocr(m: AbstractSet[tuple[int, int] | Vec[int]], width: int | None = None) -> str:
    mx = max(x for x, _ in m)
    my = max(y for _, y in m)
    s = ""
    if width is None:
        splits = [x for x in range(-1, mx + 2) if x not in {p[0] for p in m}]
    else:
        splits = list(range(-1, mx + 2, width))
    for a, b in pairwise(splits):
        # binary: column wise, left bottom is lsb, this order ignores trailing empty columns
        binary = "".join("1" if (x, y) in m else "0" for x in range(b, a, -1) for y in range(my + 1))
        if not binary:
            continue
        v = int(binary, base=2)
        try:
            s += LETTERS[v]
        except KeyError:
            letter = "\n".join("".join("▓" if (x, y) in m else " " for x in range(a + 1, b + 1)) for y in range(my + 1))
            print(f"Unknown Letter with id {v}:\n\n{letter}\n")
    return s
