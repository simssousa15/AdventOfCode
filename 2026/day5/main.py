import sys

def applyOp(val, op):
    if '/' in op:
        # print(op, "div")
        a = int(op[1:])
        val = val // a
        
    elif '*' in op:
        # print(op, "mult")
        a = int(op[1:])
        val = val * a
        
    elif "->" in op:
        # print(op, "replace")
        a, b = op.split("->")
        val = int( str(val).replace(a, b) )
        
    elif "bksp" == op:
        # print(op, "remove rightmost")
        val = int( "0" + str(val)[:-1] )
        
    elif "oct" == op:
        # print(op, "oct")
        val = int( oct(val)[2:] )
        
    else:
        # print(op, "append")
        val = int( str(val) + op )
    
    return val
    
def pt1(ops):
    uniques = set()
    q = [[0,0]]
    
    while q:
        # print(q)
        # print(uniques)
        v, cnt = q[0]
        q.pop(0)
        
        if v in uniques:
            continue
        uniques.add(v)
        
        if cnt >= 3:
            continue
        
        for op in ops:
            # print(v, op, applyOp(v, op))
            q.append([applyOp(v, op), cnt+1])
             
    # print(uniques)
    return sum(uniques)
    
def pt2(input):
    uniques = set()
    q = [0]
    
    while q:
        # print(q)
        # print(uniques)
        v = q[0]
        q.pop(0)
        
        if v in uniques or len(str(v)) > 4:
            continue
        uniques.add(v)
        
        for op in ops:
            # print(v, op, applyOp(v, op))
            q.append(applyOp(v, op))
                
    # print(uniques)
    return sum(uniques)
    

if len(sys.argv) < 2:
    print("Usage: python main.py <filename>")
    sys.exit(1)

filename = sys.argv[1]


with open(filename, "r") as file:
    input = file.read()

ops = input.strip().replace("[", "").replace(" ", "").split("]")[:-1]

print(len(ops))
print(ops)

print("pt1: ", pt1(ops))
print("pt2: ", pt2(ops))
