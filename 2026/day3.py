with open("input") as f:
    a = f.read().strip().split('\n')
    n = len(a)
    m = len(a[0])

    r1 = 0
    r2 = 0
    for i in range(n):
        for j in range(m):
            for h in range(1, min(n-i, m-j)):
                r1 += (
                    a[i + 0][j + 0] == '#'
                and a[i + h][j + 0] == '#'
                and a[i + 0][j + h] == '#'
                and a[i + h][j + h] == '#'
                )
                for k in range(h):
                    r2 += (
                        a[i + 0 + 0][j + 0 + k] == '#'
                    and a[i + h - k][j + 0 + 0] == '#'
                    and a[i + 0 + k][j + h + 0] == '#'
                    and a[i + h + 0][j + h - k] == '#'
                    )

    print(f"part1: {r1}")
    print(f"part2: {r2}")
    
