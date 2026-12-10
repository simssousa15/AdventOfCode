import sys

dirs = [[0,1], [1, 0], [-1, 0], [0, -1]]

def pprint(grid):
    print("============")
    for r in grid:
        for c in r:
            print(c, end="")
        print()
    print("============") 

def minMoves(region):
    M = len(region)
    N = len(region[0])
    
    robo_to_shelter = []
    
    def findShelters(pos):
        visited = [[False for _i in range(N)] for _j in range(M)]
        q = [[pos[0], pos[1], 0]]
        shelters =[]
        
        while len(q) > 0:
            i, j, steps = q[0]
            q.pop(0)
               
            if visited[i][j]:
                continue
        
            visited[i][j] = True
            
            if region[i][j] == "S":
                shelters.append(steps)
                continue
            
            for d in dirs:
                ni = i + d[0]
                nj = j + d[1]
                
                if region[ni][nj] != "#":
                    q.append([ni, nj, steps+1])
        
        shelters.sort()
        assert(len(shelters) == 1)
        return shelters[0]
                
    for i in range(M):
        for j in range(N):
            if region[i][j] == "@":
                robo_to_shelter.append(findShelters((i, j)))
    
    print("robo_to_shelter: ", robo_to_shelter)
    return sum(robo_to_shelter)
            
def pt1(regions):
    total = 1
    for region in regions:
        total *= minMoves(region) 
    return total

def pt2(grid):
    return
    

if len(sys.argv) < 2:
    print("Usage: python main.py <filename>")
    sys.exit(1)

filename = sys.argv[1]


with open(filename, "r") as file:
    input = file.read()

grid = input.split('\n')
regions = []
tmp = []
for r in grid:
    
    if( len(r) == 0 ):
        regions.append(tmp)
        tmp = []
    else:
        tmp.append(r)
regions.append(tmp)
    
print("pt1: ", pt1(regions))
print("pt2: ", pt2(grid))