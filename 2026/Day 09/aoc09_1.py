file = open("aoc09_input.txt")
g = [[*row] for row in file.read().split("\n")]
file.close()

PATTERNS = {
    "|": [2, 2, 0, 0],
    "-": [0, 0, 2, 2],
    "F": [0, 2, 0, 2],
    "7": [0, 2, 2, 0],
    "L": [2, 0, 0, 2],
    "J": [2, 0, 2, 0],
}
COSTS = {
    ".": 0,
    "#": 0,
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

w, h = len(g[0]), len(g)
pos = [[[1] * 4 for _ in range(w)] for _ in range(h)]

# ^V<>

q = []
for iy in range(h):
    for ix in range(w):
        prv = pos[iy][ix][:]

        if iy == 0:
            pos[iy][ix][0] = 0
        if iy == h - 1:
            pos[iy][ix][1] = 0
        if ix == 0:
            pos[iy][ix][2] = 0
        if ix == w - 1:
            pos[iy][ix][3] = 0

        for k, v in PATTERNS.items():
            if g[iy][ix] == k:
                pos[iy][ix] = v[:]

        if g[iy][ix] == "#":
            pos[iy][ix] = [0, 0, 0, 0]

        if prv != pos[iy][ix]:
            q.append((ix, iy))

while q:
    ix, iy = q.pop()

    if pos[iy][ix].count(2) == 2:
        pos[iy][ix] = [v - (v == 1) for v in pos[iy][ix]]
    if pos[iy][ix].count(0) == 2:
        pos[iy][ix] = [v + (v == 1) for v in pos[iy][ix]]

    if g[iy][ix] == ".":
        for k, v in PATTERNS.items():
            if pos[iy][ix] == v:
                g[iy][ix] = k

    for d in range(4):
        jx = ix - (d == 2) + (d == 3)
        jy = iy - (d == 0) + (d == 1)

        if jx < 0 or jx >= w or jy < 0 or jy >= h:
            continue

        prv = pos[jy][jx][:]
        if pos[jy][jx][d ^ 1] == 1 and pos[iy][ix][d] != 1:
            pos[jy][jx][d ^ 1] = pos[iy][ix][d]

        if prv != pos[jy][jx]:
            q.append((jx, jy))

r = 0
for iy in range(h):
    for ix in range(w):
        r += COSTS[g[iy][ix]] * (1 + iy + 1000 * ix)

print(r)