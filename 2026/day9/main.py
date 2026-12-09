import sys

dirs = [[0,1], [1, 0], [-1, 0], [0, -1]]

def pprint(grid):
    print("============")
    for r in grid:
        for c in r:
            print(c, end="")
        print()
    print("============") 

def price(grid):
    cst = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
    total = 0
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            c = grid[i][j]
            
            if( c in ['.', '#'] ):
                continue
            
            assert(c in cst)
            total = total + cst[c] * (1 + i + j*1000)
    return total
            
    
def pt1(grid):
    # iterate until nothing can be filled
    
    changed = True
    while changed:
        changed = False  
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                
                if grid[i][j] != '.':
                    continue
                
                up = [i-1, j]
                down = [i+1, j]
                left = [i, j-1]
                right = [i, j+1]
                
                opt = []
                backup = []
                
                if up[0] >= 0:
                    if grid[up[0]][up[1]] in ['F', '7', '|']:
                        opt.append('U')
                    if grid[up[0]][up[1]] == '.':
                        backup.append('U')
                if down[0] < len(grid):
                    if grid[down[0]][down[1]] in ['L', 'J', '|']:
                        opt.append('D')
                    if grid[down[0]][down[1]] == '.':
                        backup.append('D')
                if left[1] >= 0:
                    if grid[left[0]][left[1]] in ['F', 'L', '-']:
                        opt.append('L')
                    if grid[left[0]][left[1]] == '.':
                        backup.append('L')
                if right[1] < len(grid):
                    if grid[right[0]][right[1]] in ['7', 'J','-']:
                        opt.append('R')
                    if grid[right[0]][right[1]] == '.':
                        backup.append('R')
                
                if len(opt) + len(backup) == 2:
                    opt.extend(backup)
                
                opt.sort()
                if len(opt) == 2:
                    changed = True
                    
                    if opt == ['D', 'U']:
                        grid[i][j] = '|'
                    elif opt == ['L', 'U']:
                        grid[i][j] = 'J'
                    elif opt == ['R', 'U']:
                        grid[i][j] = 'L'
                    elif opt == ['D', 'L']:
                        grid[i][j] = '7'
                    elif opt == ['D', 'R']:
                        grid[i][j] = 'F'
                    elif opt == ['L', 'R']:
                        grid[i][j] = '-'
                    else:
                        print("Ganda merda: ", opt)
                                        
    pprint(grid)
    return price(grid)

def pt2(grid):    
    return
    

if len(sys.argv) < 2:
    print("Usage: python main.py <filename>")
    sys.exit(1)

filename = sys.argv[1]


with open(filename, "r") as file:
    input = file.read()

grid = input.split('\n')
grid = [[c for c in row] for row in grid]

pprint(grid)
    
print("pt1: ", pt1(grid))
print("pt2: ", pt2(grid))