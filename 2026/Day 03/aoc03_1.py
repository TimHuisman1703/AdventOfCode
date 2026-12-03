file = open("aoc03_input.txt")
g = file.read().split("\n")[:-1]
file.close()

g = [[v == "#" for v in row] for row in g]

r = 0
for iy in range(len(g)):
    for jy in range(iy + 1, len(g)):
        for ix in range(len(g[0])):
            jx = ix + (jy - iy)
            if jx >= len(g[0]):
                continue

            if g[iy][ix] and g[iy][jx] and g[jy][ix] and g[jy][jx]:
                r += 1

print(r)