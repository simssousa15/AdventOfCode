import sys

def pt1(input):
    total = 0
    for line in input:
        # split into chunks
        # each pos in the chunk must be unique or ?
        found = False
        min_size = 0
        while not found:
            found = True
            min_size += 1
            uniques = [set() for i in range(min_size)]
            for i in range(len(line)):
                if(line[i] == "?"):
                    continue
                uniques[i%min_size].add(line[i])
                if( len(uniques[i%min_size]) > 1 ):
                    found = False
                    break
        
        # print(line, " -> ", min_size)
        total += min_size  
    return total
    
def pt2(input):
    input = [''.join(input)]
    #print(input)
    return pt1(input)
    

if len(sys.argv) < 2:
    print("Usage: python main.py <filename>")
    sys.exit(1)

filename = sys.argv[1]


with open(filename, "r") as file:
    input = file.read()

lines = input.strip().split("\n")

print(len(lines), len(lines[0]))

# print("pt1: ", pt1(lines))
print("pt2: ", pt2(lines))
