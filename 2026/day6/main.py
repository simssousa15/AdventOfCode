import sys
import random
import numpy as np

dirs = [[0,1], [1, 0], [-1, 0], [0, -1]]

def pprint(grid, size = 4):
    print("============")
    for r in grid:
        for c in r:
            out = str(c)
            out += " " * (size-len(out))
            assert(len(out) == size)
            print(out, end=" ")
        print()
    print("============") 

def parse_input(input, shuffle = False):
    lines = input.split('\n')
    
    if shuffle:
        random.shuffle(lines)
        
    mp_graph = {}
    for line in lines:
        l, r = line.split('-')
        r_vec = r.split(',')
        
        if l not in mp_graph:
            mp_graph[l] = []
        
        for r in r_vec:
            if r not in mp_graph:
                mp_graph[r] = []
            mp_graph[r].append(l)
            mp_graph[l].append(r)
            
    
    return mp_graph

def allEqual( g1, g2 ):
    M = len(g1[0])
    N = len(g1)
    M1 = len(g2[0])
    N2 = len(g2)
    
    equalSizing = M==M1 and N==N2
    
    for i in range(N):
        for j in range(M):
            if g1[i][j] != g2[i][j]:
                return False
            
    return True                

def pt1(graph):
    # setup a map with all the connections
    # remove points with < 4 connections iteratively
    # until only one left, the middle one
    
    if len(graph) == 1:
        return list(graph.keys())[0]
    
    to_remove = []
    for k, v in graph.items():
        if( len(v) < 4 ):
            to_remove.append(k)
    
    print("Removing: ", len(to_remove), " / ", len(graph))
    
    for rem in to_remove:
        for v in graph[rem]:
            graph[v].remove(rem)
        del graph[rem]
            
    return pt1(graph)

def buildGrid(graph):
        
    edges = {2: [], 3: []}
    for k, v in graph.items():
        if len(v) in edges:
            edges[len(v)].append(k)
    
    side = len(edges[3])//4 + 2
    grid = [[-1 for i in range(side)] for j in range(side)]
    
    coord = {}
    grid[0][0] = edges[2][0]
    coord[grid[0][0]] = [0,0]
    
    grid[0][1] = graph[grid[0][0]][0]
    coord[grid[0][1]] = [0,1]
    graph[grid[0][0]].remove(grid[0][1])
    graph[grid[0][1]].remove(grid[0][0])

    print("side=", side)
    
    done = False
    while not done:
        #print(grid)
        done = True
        for  i in range(side):
            for j in range(side):
                if grid[i][j] != -1:
                    continue
                
                done = False
                if i == 0:
                    if grid[i][j-1] != -1 and len(graph[grid[i][j-1]]) == 1:
                        c = grid[i][j-1]
                        e = graph[grid[i][j-1]][0]
                        grid[i][j] =  e
                        graph[c].remove(e)
                        graph[e].remove(c)
                        #print(i, j)
                        break
                elif j == 0:
                    if grid[i-1][j] != -1 and len(graph[grid[i-1][j]]) == 1:
                        c = grid[i-1][j]
                        e = graph[grid[i-1][j]][0]
                        grid[i][j] =  e
                        graph[c].remove(e)
                        graph[e].remove(c)
                        # print(i, j)
                        break
                elif grid[i-1][j] != -1 and grid[i-1][j] != -1:
                    opA = graph[grid[i-1][j]]
                    opB = graph[grid[i][j-1]]
                    
                    e = []
                    for a in opA:
                        if a in opB:
                            e.append(a)
                            
                    if len(e) != 1:
                        continue
                    
                    e = e[0]
                    c1 = grid[i-1][j]
                    c2 = grid[i][j-1]
                    
                    grid[i][j] =  e
                    graph[c1].remove(e)
                    graph[e].remove(c1)
                    graph[c2].remove(e)
                    graph[e].remove(c2)
                    #print(i, j)
                    break
                    
                # missing -= 1
                    
        # print(grid)

        # cause = -1
        # effect = -1
        
        # for k, v in graph.items():
        #     if( len(v) == 1 ):
        #         cause = k
        #         effect = v[0]
        # assert( cause != -1 and effect != -1 )

        # e_pos = None
        # c_pos = coord[cause]
        
        # for dx, dy in dirs:
        #     n_pos = [c_pos[0]+dx, c_pos[1]+dy]
        #     if n_pos[0] < 0 or n_pos[1] < 0:
        #         continue
            
        #     if grid[n_pos[0]][n_pos[1]] == -1:
        #         assert(e_pos is None)
        #         e_pos = n_pos
        
        # assert(e_pos is not None)
        
        # grid[e_pos[0]][e_pos[1]] = effect
        
        # graph[effect].remove(cause)
        # graph[cause].remove(effect)
        # missing -= 1          
    
    return grid

def pt2(graph, file):
    # build the grid
    grid = buildGrid(graph)
    
    # uniques = set()
    og = [[], [], []]
    tgt = []
    for i in range(len(grid)):
        #print(grid[i])
        for j in range(len(grid[0])):
            #uniques.add(grid[i][j])
            if grid[i][j] in ['1', '2', '3']:
                og[int(grid[i][j])-1] = [i, j]
            if grid[i][j] == '2026':
                tgt = [i, j]
    
    pprint(grid)
    
    # make the math on the rotation / translation
    cord = [[11,20],[10,22],[12,20]] # coord for example
    if "input" in file:
        cord = [[47,30],[29,59],[56,35]] # coord for input
    print("cord: ", cord)
    print("og: ", og)
    print("tgt: ", tgt)

    # Solve A M = B  ->  M = A^-1 B
    # A: grid coords of the 3 points, with a column of 1s (3x3)
    # B: their coords in the other system (3x2)
    A = np.array([[p[0], p[1], 1] for p in og], dtype=float)
    B = np.array(cord, dtype=float)

    print("det A: ", np.linalg.det(A))   # 0 => points are collinear, no solution

    A_inv = np.linalg.inv(A)
    M = A_inv @ B                         # 3x2 transform matrix
    print("M:\n", M)

    # apply to the 4th point: [x y 1] @ M
    p4 = np.array([tgt[0], tgt[1], 1], dtype=float)
    result = p4 @ M
    print("result: ", result)

    # sanity check: M should map the 3 known points exactly onto cord
    print("check: ", A @ M)               # should equal cord

    return result
    
    return
    

if len(sys.argv) < 2:
    print("Usage: python main.py <filename>")
    sys.exit(1)

filename = sys.argv[1]


with open(filename, "r") as file:
    input = file.read()


mp_graph = parse_input(input)
# print(mp_graph)

# print("pt1: ", pt1(mp_graph))
print("pt2: ", pt2(mp_graph, filename))

# grid = buildGrid(parse_input(input))
# for i in range(5):
#     g = buildGrid(parse_input(input))
#     print(allEqual(grid, g))
    
