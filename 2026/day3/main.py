import sys

# roygbv
path = "roygbv"

def pt1(input):
    # assuming input is square shaped
    assert(len(input) == len(input[0]))
    
    N = len(input)
    
    total = 0
    for i in range(N):
        for j in range(N):
            for k in range(1, min(N-j, N-i)):
                if( input[i][j] == '#' and input[i][j+k] == "#" and input[i+k][j] == '#' and input[i+k][j+k] == "#" ):
                    total += 1      
    return total
    
def pt2(input):
    uniques = set()
    N = len(input)
    trees = []
    for i in range(N):
        for j in range(N):
            if( input[i][j] == "#" ):
                trees.append([i, j])
    
    M = len(trees)
    for i in range(M):
        for j in range(i+1, M):
            a = trees[i]
            b = trees[j]
            
            def testAndAdd(vec):
                c = [a[0] + vec[0], a[1] + vec[1]]
                if( c[0] < 0 or c[0] >= N or c[1] < 0 or c[1] >= N ):
                    return
                d = [b[0] + vec[0], b[1] + vec[1]]
                if( d[0] < 0 or d[0] >= N or d[1] < 0 or d[1] >= N ):
                    return
                if input[c[0]][c[1]] == "#" and input[d[0]][d[1]] == "#" :
                    square = [a, b , c, d]
                    square.sort()
                    uniques.add(str(square))

            # up
            up = [-b[1] + a[1], b[0] - a[0]]
            testAndAdd(up)
                
            # down
            down = [-up[0], -up[1]]
            testAndAdd(down)
            
    return len(uniques)
    

if len(sys.argv) < 2:
    print("Usage: python main.py <filename>")
    sys.exit(1)

filename = sys.argv[1]


with open(filename, "r") as file:
    input = file.read()

lines = input.strip().split("\n")

print(len(lines), len(lines[0]))

print("pt1: ", pt1(lines))
print("pt2: ", pt2(lines))
