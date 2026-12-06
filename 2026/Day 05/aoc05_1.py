file = open("aoc05_input.txt")
bs = [w[1:-1] for w in file.read().split()]
file.close()

def f(n, x):
    r = set([x])
    if n == 0:
        return r

    for b in bs:
        if b.isdigit():
            y = int(b)
            r |= f(n - 1, 10 * x + y)
        elif b.startswith("*"):
            y = int(b[1:])
            r |= f(n - 1, x * y)
        elif b.startswith("/"):
            y = int(b[1:])
            r |= f(n - 1, x // y)
        elif "->" in b:
            y, z = b.split("->")
            r |= f(n - 1, int(str(x).replace(y, z)))
        elif b == "oct":
            y = x
            z = 0
            p = 1
            while y:
                z += p * (y % 8)
                y //= 8
                p *= 10
            r |= f(n - 1, z)
        elif b == "bksp":
            r |= f(n - 1, x // 10)
    
    return r

r = f(3, 0)
print(sum(r))