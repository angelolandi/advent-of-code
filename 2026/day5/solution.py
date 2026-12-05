import re

with open("input") as f:

    a = f.read().strip()

    ops = [
        ("app", r"\[(\d+)\]",        lambda a: lambda n: 10 * n + int(a)),
        ("mul", r"\[\*(\d+)\]",      lambda a: lambda n: n * int(a)),
        ("div", r"\[/(\d+)\]",       lambda a: lambda n: n // int(a)),
        ("rpl", r"\[(\d+)->(\d+)\]", lambda a, b: lambda n: int(str(n).replace(a, b))),
        ("oct", r"\[oct\]",          lambda : lambda n: int(f"{n:o}")),
        ("bks", r"\[bksp\]",         lambda : lambda n: n // 10),
    ]

    prog = re.compile("|".join((fr"(?P<{name}>{pattern})" for name, pattern, _ in ops)))
    bs = {name: function for name, _, function in ops}

    ms = prog.finditer(a)
    ps = ((m.lastgroup, [g for g in m.groups() if g is not None][1:]) for m in ms)
    fs = [bs[f](*p) for f, p in ps]

    def expand(s, fs):
        s.append(set.union(*(set(map(f, s[-1])) for f in fs)))

    s = [{0}]
    for _ in range(3):
        expand(s, fs)
    
    r1 = sum(set.union(*s))

    print(f"part1: {r1}")

    t = [{0}]
    while t:
        expand(t, [(lambda n, f=f: r if (r:=f(n))<10000 else n) for f in fs])
        if t[-1] == t[-2]:
            break

    r2 = sum(set.union(*t))

    print(f"part2: {r2}")
