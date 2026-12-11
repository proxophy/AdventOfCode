from math import sqrt

import numpy as np
import numpy.typing as npt


def bfs_dist(edges: list[list[int]], start: int):
    n = len(edges)
    dist = [-1 for _ in range(n)]
    dist[start] = 0
    visited = [False for _ in range(n)]
    queue = [start]
    while queue:
        c = queue.pop(0)
        if visited[c]:
            continue
        visited[c] = True
        for y in edges[c]:
            if visited[y]:
                continue
            dist[y] = dist[c] + 1
            queue.append(y)
    return dist


def parse(content: str) -> tuple[list[int], list[list[int]]]:
    lines = [l.split("-") for l in content.splitlines()]
    d = {int(x): [int(e) for e in y.split(",")] for x, y in lines}
    lights = sorted(set(list(d.keys()) + [e for v in d.values() for e in v]))
    n = len(lights)
    edges: list[list[int]] = [[] for _ in range(n)]
    for k, vs in d.items():
        for v in vs:
            ki, vi = lights.index(k), lights.index(v)
            edges[ki].append(vi)
            edges[vi].append(ki)
    return lights, edges


def part1(content: str):
    lights, edges = parse(content)
    n = len(lights)
    m = int(sqrt(n))

    corners = [i for i, e in enumerate(edges) if len(e) == 2]
    ca = corners[0]
    dist_ca = bfs_dist(edges, ca)
    cb = next(c for c in corners if c != ca and dist_ca[c] == m - 1)
    dist_cb = bfs_dist(edges, cb)
    cands_a = {i for i in range(n) if dist_ca[i] == m - 1}
    cands_b = {i for i in range(n) if dist_cb[i] == m - 1}
    return next(iter(cands_a & cands_b)) + 1


def part2(content: str, test: bool):
    def get_coords(q: int):
        if q == ca:
            return np.array((0, 0))
        elif q in xaxis:
            return np.array((xaxis.index(q), 0))
        elif q in yaxis:
            return np.array((0, yaxis.index(q)))
        d = dist_ca[q]
        for i in range(1, d + 1):
            xc: int = xaxis[i]
            if d - i >= m:
                continue
            yc = yaxis[d - i]
            if dist_cache[xc][q] + dist_cache[yc][q] == d:
                return np.array((i, d - i))

        return np.array((-1, -1))

    def sign(num: int) -> int:
        return -1 if num < 0 else 1

    def get_diff_transform(d1: npt.NDArray[np.int_], d2: npt.NDArray[np.int_]):
        if abs(d1[0]) != abs(d2[0]):
            return np.array(
                [[0, sign(d1[1]) * sign(d2[0])], [sign(d1[0]) * sign(d2[1]), 0]]
            )
        else:
            return np.array(
                [[sign(d1[0]) * sign(d2[0]), 0], [0, sign(d1[1]) * sign(d2[1])]]
            )

    lights, edges = parse(content)
    n = len(lights)
    m = int(sqrt(n))
    coords = (
        {1: np.array((11, 20)), 2: np.array((10, 22)), 3: np.array((12, 20))}
        if test
        else {1: np.array((47, 30)), 2: np.array((29, 59)), 3: np.array((56, 35))}
    )

    corners = [i for i, e in enumerate(edges) if len(e) == 2]
    ca = corners[0]
    dist_ca = bfs_dist(edges, ca)
    cb, cc = (c for c in corners if c != ca and dist_ca[c] == m - 1)
    dist_cb = bfs_dist(edges, cb)
    dist_cc = bfs_dist(edges, cc)
    es = [i for i, e in enumerate(edges) if len(e) == 3]

    xaxis = [-1 for _ in range(m)]
    xaxis[0], xaxis[-1] = ca, cb
    yaxis = [-1 for _ in range(m)]
    yaxis[0], yaxis[-1] = ca, cc
    for e in es:
        if dist_ca[e] + dist_cb[e] == m - 1:
            xaxis[dist_ca[e]] = e
        elif dist_ca[e] + dist_cc[e] == m - 1:
            yaxis[dist_ca[e]] = e

    dist_cache: dict[int, list[int]] = {}
    for x in xaxis:
        dist_cache[x] = bfs_dist(edges, x)
    for x in yaxis:
        dist_cache[x] = bfs_dist(edges, x)

    c1 = get_coords(lights.index(1))
    c2 = get_coords(lights.index(2))
    transform = get_diff_transform(c1 - c2, coords[1] - coords[2])

    target = 2026
    ct = coords[1] + transform @ (get_coords(lights.index(target)) - c1)
    return ct


if __name__ == "__main__":
    test = False
    day = 6
    fn = f"inputs/{"example" if test else "day"}{day}.txt"
    with open(fn) as f:
        content = f.read()

    # print(part1(content))
    print(part2(content, test))
