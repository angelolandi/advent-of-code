from itertools import pairwise

with open("input") as f:
    d = dict(((c, i) for i, c in enumerate("oygbvr")))
    a = [d['r'], *map(d.get, f.read().strip())]

    r1 = sum([(b-a-1) % 6 + 1 for a, b in pairwise(a)])

    print(f"part1: {r1}")

    r2 = (len(a)-1)*6 - 5 + min(a)

    print(f"part2: {r2}")
