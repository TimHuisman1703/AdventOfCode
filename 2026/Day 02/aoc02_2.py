file = open("aoc02_input.txt")
l = file.read().split("\n")[0]
file.close()

l = sorted(l, key=lambda x: "rvbgyo".index(x))

r = 0
p = 0
for x in l:
    x = "roygbv".index(x)
    r += (x - p - 1) % 6 + 1
    p = x

print(r)