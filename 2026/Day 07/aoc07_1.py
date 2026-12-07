file = open("aoc07_input.txt")
l = file.read().split("\n")
file.close()

instrs = {}
for w in l:
    k, *v = w.split()
    instrs[k] = v[1:]

def parse(w):
    return tuple(int(j) for j in w.split(","))

mem = {}
def f(k):
    instr = instrs[k]
    if k not in mem:
        if instr[0] == "at":
            mem[k] = parse(instr[1])
        if instr[1] == "from":
            a = parse(instr[0])
            b = f(instr[2])
            mem[k] = (a[0] + b[0], a[1] + b[1])
        if instr[0] == "between":
            a = f(instr[1])
            b = f(instr[3])
            mem[k] = ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)
    return mem[k]

x, y = f("SHOVEL")
print(f"{x},{y}")