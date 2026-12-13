import sys

dirs = [[0,1], [1, 0], [-1, 0], [0, -1]]

def pprint(grid):
    print("============")
    for r in grid:
        for c in r:
            print(c, end="")
        print()
    print("============") 
            
def parseMaps(input):
    rooms = input.split("Room")[1:]
    maps = {}
    for r in rooms:
        _r = r.strip().split("\n\n")
        maps[_r[0][1]] = (_r[1].split("\n"), _r[2].split("\n"))
    
    return maps
    
def pt1(room_dic, recurions = 8):
    mp = room_dic 
    return

def pt2(input):
    return

if len(sys.argv) < 2:
    print("Usage: python main.py <filename>")
    sys.exit(1)

filename = sys.argv[1]

with open(filename, "r") as file:
    input = file.read()

room_dic = parseMaps(input)
print(room_dic)

print("pt1: ", pt1(input))
print("pt2: ", pt2(input))



# Impossible to brute force search even for the first one
# for i in range( 19472200 * 100 ):
#     b = 3+ 2
    