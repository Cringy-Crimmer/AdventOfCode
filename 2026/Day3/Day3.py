with open("input.txt") as f:
    inp=f.read().split("\n")

side=len(inp[0])

squareCount=0

def rotateInp(inp):
    

for y in range(side-1):
    for x in range(side-1):
        if(inp[y][x]!='#'):
            continue
        for s in range(1,side-max(x,y)):
            if(inp[y+s][x+s]=='#' and inp[y+s][x]=='#' and inp[y][x+s]=='#'):
                squareCount+=1
print(squareCount)