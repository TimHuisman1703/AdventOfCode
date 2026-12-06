file = open("aoc06_input.txt")
l = file.read().split()
file.close()

POS = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}

neigh = {}
for w in l:
    a, bs = w.split("-")
    a = int(a)
    if a not in neigh:
        neigh[a] = set()

    for b in bs.split(","):
        b = int(b)

        if b not in neigh:
            neigh[b] = set()
        
        neigh[a].add(b)
        neigh[b].add(a)

for k, v in neigh.items():
    if len(v) == 2:
        s = k

n = 0
while n * n < len(neigh.keys()):
    n += 1

g = [[0] * n for _ in range(n)]
g[0][0] = s

for it, v in enumerate(neigh[s]):
    dx, dy = it == 0, it == 1
    x = y = 0

    prv = s
    cur = v
    for _ in range(n - 1):
        x += dx
        y += dy
        g[y][x] = cur

        prv, cur = cur, [nex for nex in neigh[cur] if len(neigh[nex]) < 4 and nex != prv][0]

for iy in range(1, n):
    for ix in range(1, n):
        g[iy][ix] = (neigh[g[iy - 1][ix]] & neigh[g[iy][ix - 1]] - set([g[iy - 1][ix - 1]])).pop()

for it in range(8):
    if it == 4:
        g = [row[::-1] for row in g]
    g = [[g[n - jx - 1][jy] for jx in range(n)] for jy in range(n)]

    pos = {}
    for iy in range(n):
        for ix in range(n):
            k = g[iy][ix]
            if k in {1, 2, 2026}:
                pos[k] = (ix, iy)

    x1, y1 = pos[1]
    x2, y2 = pos[2]
    if x2 - x1 == POS[2][0] - POS[1][0] and y2 - y1 == POS[2][1] - POS[1][1]:
        xr, yr = pos[2026]
        break

print(f"{xr + (POS[1][0] - x1)},{yr + (POS[1][1] - y1)}")