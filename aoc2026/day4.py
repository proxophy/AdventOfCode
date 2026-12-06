from utils import time_it  # pyright: ignore[reportImplicitRelativeImport]

cmap = {
    "?": 0,
    "r": 1 << 0,
    "o": 1 << 1,
    "y": 1 << 2,
    "g": 1 << 3,
    "b": 1 << 4,
    "v": 1 << 5,
}


def get_instructions(barcode: list[int]):
    for n in range(1, len(barcode)):
        cand = True
        reqs = [0 for _ in range(n)]
        i = 0
        while i < len(barcode) and cand:
            for j in range(n):
                if i >= len(barcode):
                    break
                reqs[j] |= barcode[i]
                if reqs[j].bit_count() > 1:
                    cand = False
                    break

                i += 1
        if cand:
            return n
    return len(barcode)


@time_it
def part1(content: str):

    barcodes = content.split("\n")
    barcodes = [[cmap.get(x, -1) for x in b] for b in barcodes]
    res = 0
    for barcode in barcodes:
        res += get_instructions(barcode)
        # print(barcode, get_instructions(barcode))
        # break
    return res


@time_it
def part2(content: str):
    barcode: list[int] = [cmap.get(x, -1) for x in content.replace("\n", "")]
    return get_instructions(barcode)


if __name__ == "__main__":
    test = 0
    day = 4

    fn = f"inputs/{"example" if test else "day"}{day}.txt"
    with open(fn) as f:
        content = f.read()

    print(part1(content))
    print(part2(content))
