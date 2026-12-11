file = open("aoc11_input.txt")
l = file.read().split("\n")
file.close()

acc = 2026
for w in l:
    if "if" not in w:
        w += " if True"

    ass, con = w.split(" if ")

    if eval(con):
        exec(ass)

print(acc)