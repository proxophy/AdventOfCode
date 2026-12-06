PATTERN = "roygbv"


def part1(content: str):
    program = content

    currentpos = 0
    distance = 0
    for c in program:
        if c in PATTERN[currentpos + 1 :]:
            newpos = PATTERN.index(c)
            distance += newpos - currentpos
            assert newpos - currentpos > 0
            # print(c,  newpos - currentpos)
        else:
            newpos = 0
            distance += len(PATTERN) - currentpos
            newpos = PATTERN.index(c)
            distance += newpos
            # print(c, len(PATTERN) - currentpos + newpos)
        currentpos = newpos

    return distance


def part2(content: str):
    indexmap = {c: i for i, c in enumerate(PATTERN)}
    distmap: dict[tuple[str, str], int] = {}
    n = len(PATTERN)
    for a in PATTERN:
        for b in PATTERN:
            if a == b:
                distmap[(a, b)] = n
            elif indexmap[a] < indexmap[b]:
                distmap[(a, b)] = indexmap[b] - indexmap[a]
            else:
                distmap[(a, b)] = (n - indexmap[a]) + indexmap[b]

    pattern = content
    candidates = [p for p in pattern]
    current = "r"
    rearranged = ""
    distance = 0
    while len(candidates) > 0:
        next = max(candidates, key=lambda b: distmap[(current, b)])
        rearranged += next
        distance += distmap[(current, next)]
        _ = candidates.pop(candidates.index(next))
        current = next
    return rearranged, distance


if __name__ == "__main__":
    test = 0
    day = 2
    fn = f"inputs/{"example" if test else "day"}{day}.txt"
    with open(fn) as f:
        content = f.read()

    # for t in ["obbvb", "roygbv", "vbgyor", "vvvvvv"]:
    #     print(t, part1(t))
    print(part1(content))
    # for t in ["rybryb", "vrvbvg", "groovyyoyo", "roygbvroygbvroygbv"]:
    #     print(t, part2(t))
    print(part2(content))
