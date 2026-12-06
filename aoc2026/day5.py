def applybutton(num: int, b: str) -> int:
    if b == "bksp":
        return num // 10
    elif b == "oct":
        return int(oct(num)[2:])
    elif "->" in b:
        x, y = b.split("->")
        return int(str(num).replace(x, y))
    elif b[0] == "/":
        return num // int(b[1:])
    elif b[0] == "*":
        return num * int(b[1:])
    return int(str(num) + b)


def part1(content: str):

    buttons = [b[1:-1] for b in content.split(" ")]
    tests = [
        ("3", 0),
        ("3", 3),
        ("*11", 0),
        ("*11", 123),
        ("/7", 118),
        ("/7", 16),
        ("1->8", 101),
        ("0->8", 0),
        ("oct", 123),
        ("oct", 173),
        ("bksp", 26),
        ("bksp", 2),
        ("bksp", 0),
    ]
    # for b, num in tests:
    #     print(num, b, applybutton(num, b))

    nums = {0}
    for i in range(3):
        newnums = set()
        for b in buttons:
            for n in nums:
                newnums.add(applybutton(n, b))
        nums.update(newnums)

    return sum(nums)


def part2(content: str):
    buttons = [b[1:-1] for b in content.split(" ")]
    N = 10_000
    visited = [False for _ in range(N + 1)]
    queue = [0]
    res = 0
    while queue:
        current = queue.pop()
        if visited[current]:
            continue
        visited[current] = True
        res += current
        for b in buttons:
            new = applybutton(current, b)
            if new >= N or visited[new]:
                continue
            queue.append(new)

    return res


if __name__ == "__main__":
    test = 0
    day = 5
    fn = f"inputs/{"example" if test else "day"}{day}.txt"
    with open(fn) as f:
        content = f.read()

    # print(part1(content))
    print(part2(content))
