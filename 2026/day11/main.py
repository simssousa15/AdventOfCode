import sys
from multiprocessing import Pool
import itertools
from typing import overload

dirs = [[0,1], [1, 0], [-1, 0], [0, -1]]

def pprint(grid):
    print("============")
    for r in grid:
        for c in r:
            print(c, end="")
        print()
    print("============") 

def applyOp(op, acc):
    parts = op.strip().split(" ")
    
    if parts[-2] == "-":
        return int(parts[-3]) - acc
    elif parts[-2] == "+":
        return acc + int(parts[-1])
    else:
        print("Op not reco")
        print(parts[-2], " of ", op)
    
    return acc

def isTrue( cond, acc ):
    parts = cond.split(" ")
    b = int(parts[-1])
    
    if parts[-2] == "<":
        return  acc < b
    elif parts[-2] == ">":
        return acc > b
    else:
        print("Comparator not recognized")
        print(parts[-2], " of ", cond)
        
    return False

def pt1(lines, acc = 2026):
    
    for line in lines:
        print(acc)
        # print(line)
        if "if" in line:
            op, cond = line.split("if")
            if not isTrue(cond, acc):
                continue
        else:
            op = line
        
        acc = applyOp(op, acc)
    
    # print(acc)
    return acc

def revOp(op, tgt):
    parts = op.strip().split(" ")
        
    if parts[-2] == "-":
        return int(parts[-3]) - tgt
    elif parts[-2] == "+":
        return tgt - int(parts[-1])
    else:
        print("Op not reco")
        print(parts[-2], " of ", op)
    

def revEng(tuple):
    line, tgt = tuple
    return revEngL(line, tgt)

def revEngL(line, tgt):
    if "if" in line:
        op, cond = line.split("if")
    else:
        op = line
        cond = None
    
    new = revOp(op, tgt)
    
    if cond is None:
        return set([new])
    
    ops = []
    if isTrue(cond, new):
        ops.append(new)
    if not isTrue(cond, tgt):
        ops.append(tgt)
    
    return set(ops)
    
    
def pt2(lines, tgt = 2026):
    lines.reverse()
    tgts = [tgt]
    
    for i, line in enumerate(lines):
        # print(tgts)
        # print(line)
        print(i+1, " / ", len(lines))
        print(line)
        print(len(tgts))
        
        with Pool(5) as p:
            tgts = p.map(revEng, [(line, t) for t in tgts])
        tgts = list(set(itertools.chain.from_iterable(tgts)))

    # print(tgts)
    return len(tgts)

if len(sys.argv) < 2:
    print("Usage: python main.py <filename>")
    sys.exit(1)

filename = sys.argv[1]

with open(filename, "r") as file:
    input = file.read()

lines = input.split("\n")

print("pt1: ", pt1(lines,412))
print("pt2: ", pt2(lines))