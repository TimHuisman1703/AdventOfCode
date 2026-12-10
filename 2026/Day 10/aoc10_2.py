file = open("aoc10_input.txt")
l = file.read().split("\n\n")
file.close()

import heapq

r = 1
for c in l:
    c = c.split("\n")

    w, h = len(c[0]), len(c)
    g = [[0] * w for _ in range(h)]
    heur = [[10 ** 10] * w for _ in range(h)]

    ps = []
    ts = []
    for iy in range(h):
        for ix in range(w):
            if c[iy][ix] == "@":
                ps.append((ix, iy))
            if c[iy][ix] == "S":
                ts.append((ix, iy))
            if c[iy][ix] == "#":
                g[iy][ix] = 1
    ps = tuple(ps)
    ts = tuple(ts)

    q = [(0, t) for t in ts]
    while q:
        cost, (cx, cy) = heapq.heappop(q)

        if heur[cy][cx] < 10 ** 10:
            continue
        heur[cy][cx] = cost

        for d in range(4):
            nx = cx - (d == 0) + (d == 1)
            ny = cy - (d == 2) + (d == 3)

            if nx < 0 or nx >= w or ny < 0 or ny >= h or g[ny][nx] == 1:
                continue

            heapq.heappush(q, (cost + 1, (nx, ny)))

    s = 0
    q = [(0, 0, ps)]
    visited = set()
    while q:
        _, cost, curs = heapq.heappop(q)

        if curs == ts:
            s += cost
            break

        if curs in visited:
            continue
        visited.add(curs)

        for d in range(4):
            nexs = []
            hr = 0
            for cx, cy in curs:
                nx = cx - (d == 0) + (d == 1)
                ny = cy - (d == 2) + (d == 3)

                if nx < 0 or nx >= w or ny < 0 or ny >= h or g[ny][nx] == 1:
                    nx, ny = cx, cy

                nexs.append((nx, ny))
                hr = max(hr, heur[ny][nx])

            heapq.heappush(q, (cost + 1 + hr, cost + 1, tuple(nexs)))

    print(f"> {s}")
    r *= s

print(r)