file = open("aoc05_input.txt")
bs = [w[1:-1] for w in file.read().split()]
file.close()

v = set()
q = [0]

while q:
    x = q.pop()

    if x > 9999:
        continue

    if x in v:
        continue
    v.add(x)

    for b in bs:
        if b.isdigit():
            y = int(b)
            q.append(10 * x + y)
        elif b.startswith("*"):
            y = int(b[1:])
            q.append(x * y)
        elif b.startswith("/"):
            y = int(b[1:])
            q.append(x // y)
        elif "->" in b:
            y, z = b.split("->")
            q.append(int(str(x).replace(y, z)))
        elif b == "oct":
            y = x
            z = 0
            p = 1
            while y:
                z += p * (y % 8)
                y //= 8
                p *= 10
            q.append(z)
        elif b == "bksp":
            q.append(x // 10)

print(sum(v))