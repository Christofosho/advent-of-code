import os
# from functools import cache
from collections import deque

def part1(L):
  parts = [row.split(": ") for row in L]
  total = 0
  for final, nums in parts:
    final = int(final)
    nums = deque(map(int, nums.split()))
    attempts = set([nums.popleft()])
    while nums:
      n = nums.popleft()
      curr = set([])
      for a in attempts:
        curr.add(a + n)
        curr.add(a * n)
      attempts = curr

    if final in attempts:
      total += final

  return total

def part2(L):
  parts = [row.split(": ") for row in L]
  total = 0
  for final, nums in parts:
    final = int(final)
    nums = deque(map(int, nums.split()))
    attempts = set([nums.popleft()])
    while nums:
      n = nums.popleft()
      curr = set([])
      for a in attempts:
        curr.add(a + n)
        curr.add(a * n)
        curr.add(int(f"{str(a)}{str(n)}"))
      attempts = curr

    if final in attempts:
      total += final

  return total

print("Test 1")
r = part1([
  "190: 10 19",
  "3267: 81 40 27",
  "83: 17 5",
  "156: 15 6",
  "7290: 6 8 6 15",
  "161011: 16 10 13",
  "192: 17 8 14",
  "21037: 9 7 18 13",
  "292: 11 6 16 20",
])
print(r)
assert r == 3749
print("Test 1 passed")

# print("Test 2")
# r = part2()
# print(r)
# assert r == 123
# print("Test 2 passed")

path = os.path.join(os.path.dirname(__file__), "../input/7.txt")
with open(path, "r") as f:
  F = f.readlines()
  L = [y.strip() for y in F]

  print("Part 1")
  r = part1(L)
  print(r)
  assert r == 882304362421
  print("Part 1 passed")

  print("Part 2")
  r = part2(L)
  print(r)
  # 99812796
  assert r == 145149066755184
  print("Part 2 passed")