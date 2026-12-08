file = open("aoc08_input.txt")
l = file.read().split("\n")
file.close()

w = l[0].split()[-1]
s = int(l[1].split()[-1])
n = int(l[2].split()[-1])

idx = 0
while len(w) < s + n:
    w += w[idx:2 * idx + 1][::-1]
    idx += 1

print(w[s - 1:s - 1+n])