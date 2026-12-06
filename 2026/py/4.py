import os
from collections import Counter


def checkPrefix(barcode, prefix):
    end = len(prefix)
    i = len(prefix)
    m = len(barcode)

    while i < m:
        chunk = barcode[i : i + end]

        for index, instruction in enumerate(chunk):
            curr = prefix[index]

            if instruction == "?" or curr == "?":
                if instruction != "?":
                    prefix[index] = instruction
                elif curr != "?":
                    prefix[index] = curr
                continue

            if instruction != curr:
                return False

        # move on to the next chunk
        i += end

    return True


def solveBarcode(j, barcode):
    count = Counter(barcode)
    count.pop("?", None)

    if len(count) <= 1:
        # print("single", j)
        return 1

    if len(count) == len(barcode):
        # print("match", j, barcode)
        return len(count)

    for n in range(len(count), len(barcode)):
        if checkPrefix(barcode, list(barcode[0:n])):
            # print("prefix", j, barcode, barcode[0:n])
            return n

    # print("barcode", j, barcode)
    return len(barcode)


def part1(L):
    total = 0

    for j, barcode in enumerate(L):
        total += solveBarcode(j, barcode)

    return total


def part2(L):
    pass


test_input = list(
    map(
        list,
        """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
??rv
r???????????
?????r
rrrrrrrrrrrrrrrrrrrrrr
rgrgo
?grgo
v?vgr""".split("\n"),
    )
)

print("Test 1")
r = part1(test_input)
print(r)
assert r == 35
print("Test 1 passed")

# print("Test 2")
# r = part2()
# print(r)
# assert r == 123
# print("Test 2 passed")

path = os.path.join(os.path.dirname(__file__), "../input/4")
with open(path, "r") as f:
    F = f.readlines()
    L = [y.strip() for y in F]

    print("Part 1")
    r = part1(L)
    print(r)
    assert r == 7074  # 7892
    print("Part 1 passed")

    print("Part 2")
    r = part2(L)
    print(r)
    # 99812796
    assert r == 1854
    print("Part 2 passed")
