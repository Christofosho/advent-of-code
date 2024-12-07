import os

def part1(L):
  L = [list(row) for row in L]
  xP = 0
  yP = 0
  for y, row in enumerate(L):
    for x, c in enumerate(row):
      if c == "^":
        xP = x
        yP = y

  dir = 0 # 0 = up, 1 = right, 2 = left, 3 = down
  total = 0
  side = len(L[0])
  bottom = len(L)

  while True:
    if L[yP][xP] != "X":
      total += 1
      L[yP][xP] = "X"

    if dir == 0:
      yP -= 1
      if yP == -1:
         break

      if L[yP][xP] == "#":
        yP += 1
        dir = (dir + 1) % 4

    elif dir == 1:
      xP += 1
      if xP == bottom:
         break

      if L[yP][xP] == "#":
        xP -= 1
        dir = (dir + 1) % 4

    elif dir == 2:
      yP += 1
      if yP == side:
         break

      if L[yP][xP] == "#":
        yP -= 1
        dir = (dir + 1) % 4

    elif dir == 3:
      xP -= 1
      if xP == -1:
         break

      if L[yP][xP] == "#":
        xP += 1
        dir = (dir + 1) % 4

  return total

def part2(L):
  L = [list(row) for row in L]
  xP = 0
  yP = 0
  for y, row in enumerate(L):
    for x, c in enumerate(row):
      if c == "^":
        xP = x
        yP = y

  dir = 0 # 0 = up, 1 = right, 2 = left, 3 = down
  total = 0
  side = len(L[0])
  bottom = len(L)
  tags = {1, 2, 3, 4}

  while True:
    if L[yP][xP] not in tags:
      L[yP][xP] = dir

    else:
      if (dir + 1) % 4 == L[yP][xP]:
        total += 1

    if dir == 0:
      yP -= 1
      if yP == -1:
         break

      if L[yP][xP] == "#":
        yP += 1
        dir = (dir + 1) % 4

    elif dir == 1:
      xP += 1
      if xP == bottom:
         break

      if L[yP][xP] == "#":
        xP -= 1
        dir = (dir + 1) % 4

    elif dir == 2:
      yP += 1
      if yP == side:
         break

      if L[yP][xP] == "#":
        yP -= 1
        dir = (dir + 1) % 4

    elif dir == 3:
      xP -= 1
      if xP == -1:
         break

      if L[yP][xP] == "#":
        xP += 1
        dir = (dir + 1) % 4

  return total

print("Test 1")
r = part1([
  "....#.....",
  ".........#",
  "..........",
  "..#.......",
  ".......#..",
  "..........",
  ".#..^.....",
  "........#.",
  "#.........",
  "......#...",
])
print(r)
assert r == 41
print("Test 1 passed")

print("Test 2")
r = part2([
  "....#.....",
  ".........#",
  "..........",
  "..#.......",
  ".......#..",
  "..........",
  ".#..^.....",
  "........#.",
  "#.........",
  "......#...",
])
print(r)
assert r == 6
print("Test 2 passed")

path = os.path.join(os.path.dirname(__file__), "../input/6.txt")
with open(path, "r") as f:
  F = f.readlines()
  L = [y.strip() for y in F]

  print("Part 1")
  r = part1(L)
  print(r)
  assert r == 5305
  print("Part 1 passed")

  print("Part 2")
  r = part2(L)
  print(r)
  # 99812796
  assert r == 1854
  print("Part 2 passed")