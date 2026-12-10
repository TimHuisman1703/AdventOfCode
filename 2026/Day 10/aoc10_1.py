file = open("aoc10_input.txt")
l = file.read().split("\n\n")
file.close()

from collections import deque

r = 1
for c in l:
    c = c.split("\n")

    w, h = len(c[0]), len(c)
    g = [[0] * w for _ in range(h)]

    ps = []
    ts = set()
    for iy in range(h):
        for ix in range(w):
            if c[iy][ix] == "@":
                ps.append((ix, iy))
            if c[iy][ix] == "S":
                ts.add((ix, iy))
            if c[iy][ix] == "#":
                g[iy][ix] = 1

    s = 0
    for p in ps:
        q = deque([(0, p)])
        visited = set()

        while q:
            cost, cur = q.popleft()

            if cur in ts:
                s += cost
                break

            if cur in visited:
                continue
            visited.add(cur)

            cx, cy = cur
            for d in range(4):
                nx = cx - (d == 0) + (d == 1)
                ny = cy - (d == 2) + (d == 3)

                if nx < 0 or nx >= w or ny < 0 or ny >= h:
                    continue
                if g[ny][nx] == 1:
                    continue

                q.append((cost + 1, (nx, ny)))

    r *= s

print(r)