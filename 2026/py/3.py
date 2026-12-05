import os


def checkSquare(L, p1, p2, p3, p4):
    return (
        L[p1[0]][p1[1]] == "#"
        and L[p2[0]][p2[1]] == "#"
        and L[p3[0]][p3[1]] == "#"
        and L[p4[0]][p4[1]] == "#"
    )


def oob(L, p):
    return p[0] >= len(L) or p[1] >= len(L[0])


def iterSquares(L, p1, p2, p3, p4):
    if oob(L, p1) or oob(L, p2) or oob(L, p3) or oob(L, p4):
        return 0

    total = 0

    if checkSquare(L, p1, p2, p3, p4):
        total = 1

    return total + iterSquares(
        L, p1, (p2[0] + 1, p2[1]), (p3[0], p3[1] + 1), (p4[0] + 1, p4[1] + 1)
    )


def rotateSquare(L, p1, p2, p3, p4):
    diff = (p3[1] - 1) - p1[1]

    if diff < 1:
        return 0

    total = 0

    for z in range(1, diff + 1):
        z1, z2, z3, z4 = (
            (p1[0], p1[1] + z),
            (p2[0] - z, p2[1]),
            (p3[0] + z, p3[1]),
            (p4[0], p4[1] - z),
        )

        if oob(L, z1) or oob(L, z2) or oob(L, z3) or oob(L, z4):
            continue

        if checkSquare(L, z1, z2, z3, z4):
            total += 1

    return total


def iterSquares2(L, p1, p2, p3, p4):
    if oob(L, p1) or oob(L, p2) or oob(L, p3) or oob(L, p4):
        return 0

    total = rotateSquare(L, p1, p2, p3, p4)

    if checkSquare(L, p1, p2, p3, p4):
        total += 1

    return total + iterSquares2(
        L, p1, (p2[0] + 1, p2[1]), (p3[0], p3[1] + 1), (p4[0] + 1, p4[1] + 1)
    )


def part1(L):
    total = 0
    for n in range(len(L)):
        for m in range(len(L[0])):
            total += iterSquares(L, (n, m), (n + 1, m), (n, m + 1), (n + 1, m + 1))
    return total


def part2(L):
    total = 0
    for n in range(len(L)):
        for m in range(len(L[0])):
            total += iterSquares2(L, (n, m), (n + 1, m), (n, m + 1), (n + 1, m + 1))
    return total


test_input = list(
    map(
        list,
        """#####
#####
#####
#####
#####""".split("\n"),
    )
)

print("Test 1")
r = part1(test_input)
print(r)
assert r == 30
print("Test 1 passed")

test_input = list(
    map(
        list,
        """#######
#######
#######
#######
#######
#######
#######""".split("\n"),
    )
)
print("Test 2")
r = part2(test_input)
print(r)
assert r == 196
print("Test 2 passed")

path = os.path.join(os.path.dirname(__file__), "../input/3")
with open(path, "r") as f:
    F = f.readlines()
    L = [list(l.strip()) for l in F]

    print("Part 1")
    r = part1(L)
    print(r)
    assert r == 413  # 7074
    print("Part 1 passed")

    print("Part 2")
    r = part2(L)
    print(r)
    # 99812796
    assert r == 2467
    print("Part 2 passed")
