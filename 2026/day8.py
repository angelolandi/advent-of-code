import re

with open("input") as f:
    a = f.read()
    b = dict(re.findall(r"(Seed|Password start|Password length):\s*(.+)", a))

    seed, start, length = b["Seed"], int(b["Password start"]), int(b["Password length"])

    l = len(seed)

    from math import isqrt
    def get(k):
        if k<=len(seed):
            return seed[k-1]
        else:
            n = (isqrt(1 + 8*(k-1-l))+1)//2
            i = k-(n*(n-1)//2+l)
            return get(n + n-i)

    r1 = "".join((get(i) for i in range(start, start+length)))

    print(f"part1: {r1}")

    start += 100000000000000

    r2 = "".join((get(i) for i in range(start, start+length)))
    
    print(f"part2: {r2}")
    