import os
import re


def parseButtons(L):
    return re.findall(r"\[(.*?)\]", L)


def calculateButtonPress(screen, press):
    if press[0] == "*":
        return str(int(screen) * int(press[1]))

    elif press[0] == "/":
        return str(int(screen) // int(press[1]))

    elif len(press) == 4 and press[1] == "-":
        return screen.replace(press[0], press[3])

    elif press[0] == "o":
        return oct(int(screen))[2:]

    elif press[0] == "b":
        if len(screen) == 1:
            return "0"

        return screen[:-1]

    elif screen == "0":
        return press

    return "".join([screen, press])


def part1(L):
    buttons = parseButtons(L)
    values = set()
    for a, first in enumerate(buttons):
        screen = calculateButtonPress("0", first)
        values.add(screen)
        for b, second in enumerate(buttons):
            screen2 = calculateButtonPress(screen, second)
            values.add(screen2)
            for c, third in enumerate(buttons):
                screen3 = calculateButtonPress(screen2, third)
                values.add(screen3)

    return sum(list(map(int, values)))


def part2(L):
    pass


test_input = "[9] [*9] [/2] [1->9] [oct] [bksp]"

print("Test 1")
r = part1(test_input)
print(r)
assert r == 4268
print("Test 1 passed")

print("Test 2")
r = part2(test_input)
print(r)
assert r == 35332647
print("Test 2 passed")

path = os.path.join(os.path.dirname(__file__), "../input/5")
with open(path, "r") as f:
    L = f.readlines()[0].strip()

    print("Part 1")
    r = part1(L)
    print(r)
    assert r == 7074
    print("Part 1 passed")

    print("Part 2")
    r = part2(L)
    print(r)
    # 99812796
    assert r == 1854
    print("Part 2 passed")
