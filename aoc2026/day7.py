import numpy as np

Instruction = tuple[(str, list[str], np.ndarray)]


def parse_location_instruction(loc: str) -> Instruction:
    if "at" in loc:
        x, y = map(int, loc[2:].split(","))
        return ("at", [], np.array([x, y]))
    elif "from" in loc:
        pos, dep = loc.split("from")
        x, y = map(int, pos.split(","))
        return ("from", [dep.strip()], np.array([x, y]))
    else:
        loc = loc.replace("between ", "")
        deps = [x.strip() for x in loc.split(" and ")]
        return ("between", deps, np.array([0, 0]))


def get_location(x: str) -> np.ndarray:
    if x in cache:
        return cache[x]
    t, dep, pos = locs[x]
    if t == "at":
        cache[x] = pos
    elif t == "from":
        cache[x] = pos + get_location(dep[0])
    else:
        cache[x] = (get_location(dep[0]) + get_location(dep[1])) // 2
    # print(x, cache[x])
    return cache[x]


def part1():
    return get_location("SHOVEL")


def part2():
    points = set[str]()
    instructions = [(x, parse_location_instruction(l)) for x, l in lines]
    for x, l in lines:
        loc = parse_location_instruction(l)
        points.add(x)
        points.update(loc[1])

    l = len(instructions)
    spoints = sorted(points)
    print(spoints)
    n = len(spoints)
    A = np.zeros((2 * l, 2 * n))
    b = np.zeros((2 * l, 1))

    for i, (x, (t, dep, pos)) in enumerate(instructions):
        xi = spoints.index(x)
        if t == "at":
            A[2 * i, 2 * xi] = 1
            A[2 * i + 1, 2 * xi + 1] = 1
            print(b[2 * i : 2 * i + 2].shape)
            b[2 * i] = pos[0]
            b[2 * i + 1] = pos[1]

        elif t == "from":
            yi = spoints.index(dep[0])
            A[2 * i, 2 * xi] = 1
            A[2 * i + 1, 2 * xi + 1] = 1
            A[2 * i, 2 * yi] = -1
            A[2 * i + 1, 2 * yi + 1] = -1
            b[2 * i] = pos[0]
            b[2 * i + 1] = pos[1]
        elif t == "between":
            yi = spoints.index(dep[0])
            zi = spoints.index(dep[1])
            A[2 * i, 2 * xi] = -2
            A[2 * i + 1, 2 * xi + 1] = -2
            A[2 * i, 2 * yi] = 1
            A[2 * i + 1, 2 * yi + 1] = 1
            A[2 * i, 2 * zi] = 1
            A[2 * i + 1, 2 * zi + 1] = 1
    print(A.shape, b.shape)
    x = np.linalg.lstsq(A, b)[0]
    res = [round(e) for e in x.squeeze().tolist()]
    ti = spoints.index("X")
    return res[2 * ti : 2 * ti + 2]


if __name__ == "__main__":
    test = False
    day = 7
    fn = f"inputs/{"example" if test else "day"}{day}.txt"
    with open(fn) as f:
        content = f.read()

    cache: dict[str, np.ndarray] = {}
    lines = [l.split(" is ") for l in content.splitlines()]
    locs = {x: parse_location_instruction(l) for x, l in lines}

    print(part1())
    print(part2())
