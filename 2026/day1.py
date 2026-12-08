from collections import Counter
from math import prod

with open("input") as f:
    a = map(int, f.read().split())

    r = [k for k, _ in Counter(a).most_common()]

    print(f"part1: {prod(r[:3])}")
    print(f"part2: {prod(r[-3:])}")
