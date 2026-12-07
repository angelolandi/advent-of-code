with open("input") as f:
    a = f.read().strip().split('\n')

    from collections import defaultdict

    d = defaultdict(set)
    for l in a:
        l, ls = l.split('-')
        n, ns = int(l), map(int, ls.split(','))
        for m in ns:
            d[n].add(m)
            d[m].add(n)

    d1 = d

    while len(d1)>1:
        c = {k for k, v in d1.items() if len(v)<4}
        d1 = {k: v-c for k, v in d1.items() if k not in c}
    
    (r1,) = d1

    print(f"part1: {r1}")

    d2 = d

    c, (nb1, nb2) = next(((k, v) for k, v in d2.items() if len(v)==2))

    coo = {
        c: (0, 0),
        nb1: (1, 0),
        nb2: (0, 1)
    }

    fr, kr = {nb1, nb2}, {c}
    while fr:
        fr, kr = set.union(*(d2[c] for c in fr)) - kr, fr

        for nb in fr:
            cn = d2[nb] & kr
            if len(cn)==2:
                a, b = cn
                xa, ya = coo[a]
                xb, yb = coo[b]
                coo[nb] = (max(xa, xb), max(ya, yb))
            else:
                (a,) = cn
                x, y = coo[a]
                coo[nb] = (x+1, 0) if y==0 else (0, y+1)

    from sympy import Matrix
    p1, p2, p3 = Matrix([47, 30]), Matrix([29, 59]), Matrix([56, 35])
    q1, q2, q3 = Matrix(coo[1]), Matrix(coo[2]), Matrix(coo[3])

    v1, v2 = p2-p1, p3-p1
    w1, w2 = q2-q1, q3-q1

    m = Matrix.hstack(v1, v2) * Matrix.hstack(w1, w2).inv()

    c = Matrix(coo[2026])
    r2 = m*(c-q1) + p1

    print(f"part2: {r2[0]},{r2[1]}")
