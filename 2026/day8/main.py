import sys

dirs = [[0,1], [1, 0], [-1, 0], [0, -1]]

def rev(str):
    return str[::-1]

def pt1(seed, start, length):
    end = start + length
    large_str = seed
    
    for i in range(end):
        j = i + i + 1
        assert(j < len(large_str))
        large_str += rev(large_str[i:j])
        if len(large_str) > end:
            break
            
            
    return large_str[start:end]

def pt2(seed, start, length):
    
    if start < 1000:
        return pt1(seed, start, length)
    
    end = start+length
    
    print("memory: ", end*2 // 1024 // 1024, " megabytes")
    
    iter = 0
    str_size = len(seed)
    while(str_size < end):
        iter += 1
        str_size += iter
    print("Iterations needed: ", iter)
    new_start = iter + (str_size-end)
    
    return rev(pt2(seed, new_start, length))
    

if len(sys.argv) < 2:
    print("Usage: python main.py <filename>")
    sys.exit(1)

filename = sys.argv[1]


with open(filename, "r") as file:
    input = file.read()

lines = input.split('\n')
seed = lines[0].split(':')[1][1:]
start = int(lines[1].split(':')[1][1:])
length = int(lines[2].split(':')[1][1:])

print( seed, start, length )
start += 100000000000000
print("pt2: ", pt2(seed, start, length))