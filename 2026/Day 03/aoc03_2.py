file = open("aoc03_input.txt")
g = file.read().split("\n")[:-1]
file.close()

l = []
for iy in range(len(g)):
    for ix in range(len(g[0])):
        if g[iy][ix] == "#":
            l.append((ix, iy))

r = 0
s = set(l)
for a in l:
    for b in l:
        if a == b:
            continue

        c = (a[0] - (b[1] - a[1]), a[1] + (b[0] - a[0]))
        d = (b[0] - (b[1] - a[1]), b[1] + (b[0] - a[0]))

        if c in s and d in s:
            r += 1

print(r // 4)