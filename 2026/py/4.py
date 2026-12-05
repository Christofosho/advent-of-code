import os


def part1(L):
    # pointer one points to the candidate template
    p1 = 0
    # pointer two points to the current target match
    p2 = 0
    # if a match is found, continue to the next index and try another match
    # looping through the candidate, which only grows in length and never shifts its base
    # this means the first item in the barcode is always the first, so we only need to start target
    # matches from the same identifier.
    # dividing the string in two might miss the end if the end was cut off. So, pointer two
    # can point to the final member of the line, and matching can be done.. backward?
    # which means, the first full match must reset pointer one back to the template "end", and
    # that template "end" might not actually be the end. So pointer two needs to continue backward
    # until the next time it hits its initial value.

    # example:

    # rgbrgbrgbr
    # 1        2  first target match, length 1, value r
    # 1       2
    # 1      2
    # 1     2     target candidate completed, length 3, value rgb
    #  1    2
    #   1   2
    #    1  2     rgb matched, hit next candidate, continue
    #     1 2
    #      12
    #       B     met in the middle, so it's a match, len(rgb)

    # example 2:

    # o??v???y
    # 1      2  no match, move back, length + 1
    # 1     2   possible match, length 2, value ?y, - store this index for returning later if match fails
    # 1    2
    # 1   2     match still possible of length 2, continue
    # 1  2      failed match, reset to stored - 1
    # 1    2    possible match, length 3, value ??y, - store this index
    # 1   2
    # 1  2      possible match continues, ?vy
    # 1 2
    # 12
    # B         match fails, reset
    # 1   2     possible match, length 4, value ???y - store this index
    # 1  2      match fails, reset (and then move back because we don't retry the same twice)
    # 1  2      bad match, move back
    # 1 2       possible match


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
???""".split("\n"),
    )
)

print("Test 1")
r = part1(test_input)
print(r)
assert r == 16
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
    assert r == 7074
    print("Part 1 passed")

    print("Part 2")
    r = part2(L)
    print(r)
    # 99812796
    assert r == 1854
    print("Part 2 passed")
