import sys

if len(sys.argv) < 2:
    print("Usage: python main.py <filename>")
    sys.exit(1)

filename = sys.argv[1]


with open(filename, "r") as file:
    input = file.read()

lines = input.strip().split("\n")

mp = {}

for line in lines:
    mp[line] = mp.get(line, 0) + 1

print(mp)
lst = []
for key, value in mp.items():
    lst.append((value, int(key)))

lst.sort()

print(lst)

sol = 1
for i in range(3):
    sol *= lst[i][1]

print(sol)