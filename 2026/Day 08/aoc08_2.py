file = open("aoc08_input.txt")
l = file.read().split("\n")
file.close()

w = l[0].split()[-1]
s = int(l[1].split()[-1]) + 100000000000000
n = int(l[2].split()[-1])

wn = len(w)

def start(y):
    return wn * (y > 0) + (y - 1) * y // 2

def height(n):
    a = 0
    b = n

    while a != b:
        m = (a + b + 1) // 2
        mn = start(m)

        if mn > n:
            b = m - 1
        else:
            a = m

    return a

r = []
for v in range(s - 1, s - 1 + n):
    while v >= wn:
        y = height(v)
        x = v - start(y)
        v = 2 * (y - 1) - x

    r.append(w[v])

print("".join(r))