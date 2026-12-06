file = open("aoc04_input.txt")
l = file.read().split("\n")
file.close()

l = ["".join(l)]

r = 0
for w in l:
    d = 1
    while True:
        cs = [set() for _ in range(d)]
        for i, c in enumerate(w):
            if c == "?":
                continue
            cs[i % d].add(c)

        if all(len(s) <= 1 for s in cs):
            break

        d += 1

    r += d

print(r)