from collections import Counter

def part1(content: str):  
    nums = [int(x) for x in content.split("\n")]
    counter = Counter(nums)
    items = list(counter.items())
    items.sort(key=lambda x: x[1], reverse=True)
    return items[0][0] * items[1][0] *items[2][0]


def part2(content: str):  
    nums = [int(x) for x in content.split("\n")]
    counter = Counter(nums)
    items = list(counter.items())
    items.sort(key=lambda x: x[1], reverse=False)
    return items[0][0] * items[1][0] *items[2][0]


if __name__ == "__main__":
    test = False
    day = 1
    fn = f"inputs/{"example" if test else "day"}{day}.txt"
    with open(fn) as f:
        content = f.read()

    print(part1(content))
    print(part2(content))
