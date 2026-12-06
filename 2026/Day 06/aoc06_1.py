file = open("aoc06_input.txt")
l = file.read().split()
file.close()

from collections import deque

neigh = {}
for w in l:
    a, bs = w.split("-")
    a = int(a)
    if a not in neigh:
        neigh[a] = []

    for b in bs.split(","):
        b = int(b)

        if b not in neigh:
            neigh[b] = []
        
        neigh[a].append(b)
        neigh[b].append(a)

q = deque()
for k, v in neigh.items():
    if len(v) == 2:
        q.append(k)

v = set()
while len(v) < len(neigh) - 1:
    cur = q.popleft()

    if cur in v:
        continue
    v.add(cur)

    q.extend(neigh[cur])

print(*set(neigh.keys()) - v)