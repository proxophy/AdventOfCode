# from utils import time_it


def part1(content: str):
    def get_corners(a: tuple[int, int], b: tuple[int, int]):
        minx, maxx = min(a[0], b[0]), max(a[0], b[0])
        miny, maxy = min(a[1], b[1]), max(a[1], b[1])
        corners = {(minx, miny), (minx, maxy), (maxx, miny), (maxx, maxy)}
        return corners - {a, b}

    field = [[x for x in l] for l in content.split("\n")]
    trees = [(i, j) for i, l in enumerate(field) for j, x in enumerate(l) if x == "#"]
    squares: set[tuple[tuple[int, int], ...]] = set()
    for i in range(len(trees)):
        a = trees[i]
        for j in range(i + 1, len(trees)):
            b = trees[j]
            if a[0] == b[0] or a[1] == b[1]:
                continue
            if abs(a[0] - b[0]) != abs(a[1] - b[1]):
                continue
            corners = get_corners(a, b)
            if any(c not in trees for c in corners):
                continue
            squares.add(tuple(sorted({a, b} | corners)))
    return len(squares)


def part2(content: str):
    def get_corners(a: tuple[int, int], b: tuple[int, int]):
        dx = b[0] - a[0]
        dy = b[1] - a[1]
        dist = [(dy, -dx), (-dx, -dy), (-dy, dx)]
        curr = b
        for d in dist:
            nx, ny = (curr[0] + d[0], curr[1] + d[1])
            if not (0 <= nx <= m - 1 and 0 <= ny <= n - 1) or not field[nx][ny]:
                return False
            curr = (nx, ny)
        return True

    field = [[x == "#" for x in l] for l in content.split("\n")]
    m, n = len(field), len(field[0])
    trees = [(i, j) for i, l in enumerate(field) for j, x in enumerate(l) if x]
    sol = 0

    for i in range(len(trees)):
        a = trees[i]
        for j in range(i + 1, len(trees)):
            b = trees[j]
            if not (a[0] <= b[0] and a[1] < b[1]):
                continue

            if get_corners(a, b):
                # squares.add(corners)
                sol += 1
    return sol


if __name__ == "__main__":
    test = False
    day = 3
    fn = f"inputs/{"example" if test else "day"}{day}.txt"
    with open(fn) as f:
        content = f.read()

    if test:
        maps = content.split("\n\n")
        for i, map in enumerate(maps):
            print(i, part2(map))
            # break
    else:
        print(part2(content))
    # print(part2(content))
