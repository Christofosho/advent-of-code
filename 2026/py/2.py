import os
from collections import Counter

r = "roygbv"

m = {
    "r": {
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
        "r": 6
    },
    "o": {
        "y": 1,
        "g": 2,
        "b": 3,
        "v": 4,
        "r": 5,
        "o": 6
    },
    "y": {
        "g": 1,
        "b": 2,
        "v": 3,
        "r": 4,
        "o": 5,
        "y": 6,
    },
    "g": {
        "b": 1,
        "v": 2,
        "r": 3,
        "o": 4,
        "y": 5,
        "g": 6,
    },
    "b": {
        "v": 1,
        "r": 2,
        "o": 3,
        "y": 4,
        "g": 5,
        "b": 6,
    },
    "v": {
        "r": 1,
        "o": 2,
        "y": 3,
        "g": 4,
        "b": 5,
        "v": 6,
    }
}

def part1(L):
    t = 0
    l = r[0]
    for x in L:
        t += m[l][x]
    return t


def part2(L):
    
    return


test_input = list("obbvb")

print("Test 1")
r = part1(test_input)
print(r)
assert r == 16
print("Test 1 passed")

print("Test 2")
r = part2(test_input)
print(r)
#assert r == 193050
print("Test 2 passed")

path = os.path.join(os.path.dirname(__file__), "../input/2")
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
