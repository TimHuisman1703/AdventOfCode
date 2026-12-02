file = open("aoc01_input.txt")
l = file.read().strip().split("\n")
file.close()

d = {}
for x in l:
    x = int(x)
    d[x] = d.get(x, 0) + 1

a, b, c, *_ = [x[0] for x in sorted(d.items(), key=lambda x: -x[1])]

print(a * b * c)
