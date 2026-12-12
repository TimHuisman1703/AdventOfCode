file = open("aoc12_input.txt")
l = file.read().split("\n\n\n")
file.close()

import heapq

N = 8

MAX = 10 ** 100
REC = {}
MAZ = {}

# ^V<>

tras = {
    ".": {(f, t): 1 for f in range(4) for t in range(4)},
    "#": {(f, t): MAX for f in range(4) for t in range(4)},
}
maz = l[0].split("\n\n")[-1].split("\n")
w, h = len(maz[0]), len(maz)
entrances = [(0, h // 2), (w - 1, h // 2), (w // 2, 0), (w // 2, h - 1)]
exits = [(-1, h // 2), (w, h // 2), (w // 2, -1), (w // 2, h)]

names = []
for b in l:
    name, rec, maz = b.split("\n\n")

    name = name[6]
    names.append(name)
    REC[name] = [list(row) for row in rec.split()]
    MAZ[name] = [list(row) for row in maz.split()]

for it in range(N + 2):
    print(f"> {it} / {N + 2}")
    ntras = {}

    for name in names:
        rec = REC[name] if it else MAZ[name]

        ntra = {}
        for si, (sx, sy) in enumerate(entrances):
            q = [(0, sx, sy, si)]
            dists = {}
            while q and any(s not in dists for s in exits):
                cost, cx, cy, fr = heapq.heappop(q)

                if (cx, cy) in dists:
                    continue
                dists[(cx, cy)] = cost

                if (cx, cy) in exits:
                    continue

                for d in range(4):
                    nx = cx - (d == 0) + (d == 1)
                    ny = cy - (d == 2) + (d == 3)

                    if (nx < 0 or nx >= w or ny < 0 or ny >= h) and (nx, ny) not in exits:
                        continue

                    heapq.heappush(q, (cost + tras[rec[cy][cx]][(fr, d)], nx, ny, d ^ 1))

            for oi, (ox, oy) in enumerate(exits):
                ntra[(si, oi)] = dists.get((ox, oy), MAX)

        ntras[name] = ntra

    tras = ntras

print(tras["T"][(0, 1)] - 1)