file = open("aoc07_input.txt")
l = file.read().split("\n")
file.close()

import sympy as sym

def parse(w):
    return tuple(int(j) for j in w.split(","))

keys = set()
for w in l:
    for x in w.split():
        if x.isupper():
            keys.add(x)
keys = sorted(keys)

r = []
for it in range(2):
    vars = {k: v for k, v in zip(keys, sym.symbols(" ".join(keys)))}

    equations = []
    for w in l:
        ws = w.split()

        if ws[2] == "at":
            a = ws[0]
            p = parse(ws[3])

            equations.append(
                sym.Eq(vars[a], p[it])
            )
        if ws[3] == "from":
            a = ws[0]
            p = parse(ws[2])
            b = ws[4]

            equations.append(
                sym.Eq(vars[a], vars[b] + p[it])
            )
        if ws[2] == "between":
            a = ws[0]
            b = ws[3]
            c = ws[5]

            equations.append(
                sym.Eq(2 * vars[a], vars[b] + vars[c])
            )

    print(f"Solving {'xy'[it]}...")
    result = sym.solve(equations, [*vars.values()])
    r.append(result[vars["X"]])

print(f"{r[0]},{r[1]}")