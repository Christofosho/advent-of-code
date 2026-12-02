import os
from collections import Counter


def part1(L):
    c = Counter(L)
    top = c.most_common(3)
    values = map(lambda x: int(x[0]), top)
    product = 1
    for value in values:
        product *= value
    return product


def part2(L):
    c = Counter(L)
    top = c.most_common()[: -3 - 1 : -1]
    values = map(lambda x: int(x[0]), top)
    product = 1
    for value in values:
        product *= value
    return product


test_input = list("""57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76""".splitlines())

print("Test 1")
r = part1(test_input)
print(r)
assert r == 186276
print("Test 1 passed")

print("Test 2")
r = part2(test_input)
print(r)
assert r == 193050
print("Test 2 passed")

path = os.path.join(os.path.dirname(__file__), "../input/1")
with open(path, "r") as f:
    F = f.readlines()
    L = [y.strip() for y in F]

    print("Part 1")
    r = part1(L)
    print(r)
    assert r == 122120325
    print("Part 1 passed")

    print("Part 2")
    r = part2(L)
    print(r)
    # 99812796
    assert r == 134809948
    print("Part 2 passed")
