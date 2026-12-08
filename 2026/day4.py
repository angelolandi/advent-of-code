with open("input") as f:
    a = f.read().strip().split()

    def s(a):
        def c(u):
            return len(set(u)-{'?'}) < 2

        for i in range(1, len(a)+1):
            if all([c(a[k::i]) for k in range(i)]):
                return i

    r1 = sum((s(line) for line in a))
    
    print(f"part1: {r1}")

    r2 = s("".join(a))
    
    print(f"part1: {r2}")
