file = open("aoc11_input.txt")
l = file.read().split("\n")
file.close()

rs = [(2026, 2026)]
for w in l[::-1]:
    if "if" not in w:
        w += " if acc > -1000000000000000000"

    ass, con = w.split(" if ")

    if " + " in ass:
        p = int(ass.split()[-1])
        rev = lambda a, b: (a - p, b - p)
    else:
        p = int(ass.split()[2])
        rev = lambda a, b: (p - b, p - a)
    _, op, q = con.split()
    q = int(q)

    prs = []
    for a, b in rs:
        if op == "<":
            prs.append((max(a, q), b))
            c, d = rev(a, b)
            prs.append((c, min(d, q - 1)))
        if op == ">":
            prs.append((a, min(b, q)))
            c, d = rev(a, b)
            prs.append((max(c, q + 1), d))

    rs = []
    for a, b in sorted(prs):
        if a > b:
            continue
        while rs and rs[-1][1] == a - 1:
            a = rs.pop()[0]
        rs.append((a, b))

print(sum(b - a + 1 for a, b in rs))