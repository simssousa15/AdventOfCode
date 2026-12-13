import sys

dirs = [[0,1], [1, 0], [-1, 0], [0, -1]]

def pprint(grid):
    print("============")
    for r in grid:
        for c in r:
            print(c, end="")
        print()
    print("============") 
            
def pt1(input):
    return

def pt2(input):
    return

if len(sys.argv) < 2:
    print("Usage: python main.py <filename>")
    sys.exit(1)

filename = sys.argv[1]

with open(filename, "r") as file:
    input = file.read()

print("pt1: ", pt1(input))
print("pt2: ", pt2(input))