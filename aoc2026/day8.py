import math
import time

# from utils import time_it


def part1(content: str):
    seed, startstr, lengthstr = content.split("\n")
    seed = seed.replace("Seed:", "").strip()
    startstr = startstr.replace("Password start:", "")
    lengthstr = lengthstr.replace("Password length:", "")
    start = int(startstr) - 1
    length = int(lengthstr)
    print(f"'{seed}', {start}, {length}")

    currl = len(seed)
    i = 0
    while currl < start + 1 + length:
        seed = seed + seed[i : (i + (i + 1))][::-1]
        # print(seed[i : (i + (i + 1))])
        currl += i + 1
        # print(seed)
        i += 1
    return seed[start : (start + length)]


def get_password(seed: str, start: int, length: int):
    currl = len(seed)
    i = 0
    while currl < start + 1 + length:
        seed = seed + seed[i : (i + (i + 1))][::-1]
        # print(seed[i : (i + (i + 1))])
        currl += i + 1
        # print(seed)
        i += 1
    return seed[start : (start + length)]

def part2(content: str):
    def get_position(pos: int) -> str:
        """positions start at 1"""
        if pos in cache:
            return cache[pos]
        if pos <= len(seed):
            return seed[pos - 1]
        n = len(seed)
        i = math.ceil(-1 / 2 + math.sqrt(1 / 4 + 2 * (pos - n)))
        u = i * (i + 1) // 2
        d = u + n - pos
        rec = get_position(i + d)
        cache[pos] = rec
        return rec

    seed, startstr, lengthstr = content.split("\n")
    seed = seed.replace("Seed:", "").strip()
    startstr = startstr.replace("Password start:", "")
    lengthstr = lengthstr.replace("Password length:", "")
    start = int(startstr)
    length = int(lengthstr)
    n = 10_000_000_000_000  # 14

    # 10**5: eaccdeac 0.000016s (with test)
    # 10**6: ccedceac 0.00082s
    # 10**7: accaedcb 0.00599s
    # 10**10: aecdebcc  3.73282s
    cache: dict[int, str] = {}

    print(
        len("abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd"),
        "abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd"[59],
    )
    # password1 = get_password(seed, start + 10**10 - 1, length)
    start += 10**14
    password = "".join([get_position(k) for k in range(start, start + length)])
    print( password)
    return password


if __name__ == "__main__":
    test = False
    day = 8
    fn = f"inputs/{"example" if test else "day"}{day}.txt"
    with open(fn) as f:
        content = f.read()

    # print(part1(content))
    print(part2(content))
