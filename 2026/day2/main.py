import sys

# roygbv
path = "roygbv"

def pt1(line):
    pos = 0
    
    total_dist = 0
    for c in line:
        n_pos = path.index(c)
        dist = n_pos - pos
        if( dist <= 0 ):
            dist += len(path)
        total_dist += dist
        pos = n_pos
    
    return total_dist

def pt2(line):

    cnt = {}
    for c in line:
        cnt[c] = cnt.get(c, 0) + 1
    
    total = 0
    order = "rvbgyo"
    pos = "r"
    for i, c in enumerate(order):
        if c in cnt:
            # print(c, cnt[c], total)
            total += cnt[c]*6
            dist = order.index(c) - order.index(pos)
            total -= dist
            pos = c
    return total

if len(sys.argv) < 2:
    print("Usage: python main.py <filename>")
    sys.exit(1)

filename = sys.argv[1]


with open(filename, "r") as file:
    input = file.read()

lines = input.strip().split("\n")

mp = {}

for line in lines:
    print(line)
    print(pt2(line))