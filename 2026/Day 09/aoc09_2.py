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

def deduce(q):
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

            if abs(pos[jy][jx][d ^ 1] - pos[iy][ix][d]) == 2:
                return False

            if prv != pos[jy][jx]:
                q.append((jx, jy))

    return True

deduce(q)

def guesses(p):
    r = []
    for k, v in PATTERNS.items():
        if all(a == b or a == 1 for a, b in zip(p, v)):
            r.append(k)
    return r

length = w * h - sum(sum(v == "#" for v in row) for row in g)
def check(s):
    v = set()

    while (todo := s - v):
        x, y = todo.pop()

        q = [(x, y)]
        broken = False
        loop = set()
        while q:
            ix, iy = q.pop()

            if (ix, iy) in loop:
                continue
            loop.add((ix, iy))

            if g[iy][ix] == ".":
                broken = True
            else:
                for d in range(4):
                    if pos[iy][ix][d] == 2:
                        jx = ix - (d == 2) + (d == 3)
                        jy = iy - (d == 0) + (d == 1)
                        q.append((jx, jy))

        if not broken and len(loop) < length:
            return False

        v |= loop

    return True

def search(s):
    rs = []
    if len(s) == 0:
        return [{}]

    g_prv = {(jx, jy): g[jy][jx] for jx, jy in s}
    pos_prv = {(jx, jy): pos[jy][jx][:] for jx, jy in s}

    gs = {(jx, jy): guesses(pos[jy][jx]) for jx, jy in s}
    gx, gy = min(gs.keys(), key=lambda p: len(gs[p]))

    for guess in gs[(gx, gy)]:
        g[gy][gx] = guess
        pos[gy][gx] = PATTERNS[guess][:]

        if deduce([(gx, gy)]):
            if check(s):
                ns = {(jx, jy) for jx, jy in s if g[jy][jx] == "."}
                nrs = search(ns)
                for nr in nrs:
                    r = {**nr}
                    for x, y in s:
                        if g[y][x] != ".":
                            r[(x, y)] = (g[y][x], pos[y][x][:])
                    rs.append(r)

        for x, y in s:
            g[y][x] = g_prv[(x, y)]
            pos[y][x] = pos_prv[(x, y)][:]

    return rs

while True:
    found = {}

    for sy in range(h):
        for sx in range(w):
            if g[sy][sx] == "." and (sx, sy) not in found:
                s = set()
                q = [(sx, sy)]
                while q:
                    ix, iy = q.pop()

                    if (ix, iy) in s:
                        continue
                    s.add((ix, iy))

                    for d in range(4):
                        jx = ix - (d == 2) + (d == 3)
                        jy = iy - (d == 0) + (d == 1)

                        if jx < 0 or jx >= w or jy < 0 or jy >= h:
                            continue

                        if g[jy][jx] == ".":
                            q.append((jx, jy))

                found |= s
                options = search(s)

                if len(options) == 1:
                    option = options[0]
                    for x, y in s:
                        g[y][x] = option[(x, y)][0]
                        pos[y][x] = option[(x, y)][1][:]

    if not found:
        break

r = 0
for iy in range(h):
    for ix in range(w):
        r += COSTS[g[iy][ix]] * (1 + iy + 1000 * ix)

print(r)