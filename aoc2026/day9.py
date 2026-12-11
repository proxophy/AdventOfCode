def part1(content: str):# pyright: ignore[reportUnusedParameter]
    raise NotImplementedError()


def part2(content: str):# pyright: ignore[reportUnusedParameter]
    raise NotImplementedError()


if __name__ == "__main__":
    test = True
    day = 9
    fn = f"inputs/{"example" if test else "day"}{day}.txt"
    with open(fn) as f:
        content = f.read()

    print(part1(content))
    print(part2(content))
