import sys

dirs = [[0,1], [1, 0], [-1, 0], [0, -1]]

def pprint(grid):
    print("============")
    for r in grid:
        for c in r:
            print(c, end="")
        print()
    print("============") 

def hash(r1val, r2val):
    order = [r1val, r2val]
    order.sort()
    return order[0] + "|" + order[1]
    
def locateVars(lines):
    vars = {}
        
    updated = True
    while(updated):
        updated = False
        print("====")
        toRemove= []
        inBetweens = {}
        for line in lines:
            elements = line.split(" ")
            
            
            if len(elements) == 4:
                # print("AT: ", line)
                lval = elements[0]
                if lval in vars:
                    continue

                x,y = [int(c) for c in elements[-1].split(",")]
                
                vars[lval] = (x, y)
                updated = True
                toRemove.append(line)
                
            elif len(elements) == 5:
                # print("FROM: ", line)
                lval = elements[0]
                rval = elements[-1]
                x,y = [int(c) for c in elements[-3].split(",")]
                
                if rval not in vars and lval in vars:
                    vars[rval] = (vars[lval][0]-x, vars[lval][1]-y)
                    updated = True
                    toRemove.append(line)
                elif lval not in vars and rval in vars:                
                    vars[lval] = (vars[rval][0]+x, vars[rval][1]+y)
                    updated = True
                    toRemove.append(line)
                
            elif len(elements) == 6:
                # print("BETWEEN: ", line)
                lval = elements[0]
                r1val = elements[-1]
                r2val = elements[-3]

                # r1val - lval - r2val
                h = hash(r1val, r2val)
                if r1val in vars and r2val in vars and lval not in vars:
                    vars[lval] = ((vars[r1val][0]+vars[r2val][0])/2, (vars[r1val][1]+vars[r2val][1])/2)
                    updated = True
                    if h not in inBetweens:
                        inBetweens[h] = []
                    inBetweens[h].append(lval)
                    toRemove.append(line)
                elif lval in vars and r2val in vars and r1val not in vars:
                    dx = vars[lval][0] - vars[r2val][0]
                    dy = vars[lval][1] - vars[r2val][1]
                    vars[r1val] = (vars[lval][0]+dx, vars[lval][1]+dy)
                    updated = True
                    if h not in inBetweens:
                        inBetweens[h] = []
                    inBetweens[h].append(r1val)
                    toRemove.append(line)
                elif lval in vars and r1val in vars and r2val not in vars:
                    dx = vars[lval][0] - vars[r1val][0]
                    dy = vars[lval][1] - vars[r1val][1]
                    vars[r2val] = (vars[lval][0]+dx, vars[lval][1]+dy)
                    updated = True
                    if h not in inBetweens:
                        inBetweens[h] = []
                    inBetweens[h].append(r2val)
                    toRemove.append(line)
                elif h in inBetweens and lval not in vars:
                    for v in inBetweens[h]:
                        if v in vars:
                            vars[lval] = vars[v]
                            updated = True
                            break
                elif lval in vars:
                    if h not in inBetweens:
                        inBetweens[h] = []
                    inBetweens[h].append(lval)

                    # WFSQHT is between KJRRTC and QSD
                    # WFSQHT is between KJRRTC and FSB
                    
                

            
            else:
                print("WHAT?: ", line)
        
        for line in toRemove:
            lines.remove(line)

        if "QSD" in vars and "FSB" not in vars:
            vars["FSB"] = vars["QSD"]
        
        
        print("X" in vars)
    
    print("Leftover Lines: ")
    print(lines)
    print("InBetweens: ")
    print(inBetweens)
    return vars

if len(sys.argv) < 2:
    print("Usage: python main.py <filename>")
    sys.exit(1)

filename = sys.argv[1]

with open(filename, "r") as file:
    input = file.read()

lines = input.splitlines()

vars = locateVars(lines)
print("pt1: ", vars["SHOVEL"])

found_vars = list(vars.keys())
found_vars.sort()
print(found_vars)
print("KD" in found_vars)