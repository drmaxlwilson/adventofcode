import datetime
from collections import deque 

DEBUG = False
file = '6.in'

#variables for part 1
gridsize = 0
mygrid = {}
mycorners = {}
candidates = {}

#variables for part 2
mysides = {}
realgrid = []
invrealgrid = {}
checks = [[47,30],[29,59],[56,35]]
if file == '6.test':
    checks = [[11,20],[10,22],[12,20]]
    
with open(file) as f:
    dataset = f.readlines()
    dataset = [line.rstrip('\n') for line in dataset]

def addtogrid(a,b):
    if a not in mygrid.keys():
        mygrid[a] = []
    if b not in mygrid[a]:
        mygrid[a].append(b)
    if b not in mygrid.keys():
        mygrid[b] = []
    if a not in mygrid[b]:
        mygrid[b].append(a)

def bfs(start):
    global gridsize
    visited = []
    queue = deque([start])
    while queue:
        (node,depth) = queue.popleft()
        if node not in visited:
            visited.append(node)
            if DEBUG: print("on",node,"at depth",depth)
            if DEBUG: print("remaining queue",queue)
            if depth==gridsize:
                if DEBUG: print("found candidate",node)
                if node not in candidates.keys():
                    candidates[node] = 0
                candidates[node] += 1
            else:
                if DEBUG: print("visited now:",visited)
                for neighbour in mygrid[node]:
                    if neighbour not in visited:
                        queue.append((neighbour,depth+1))

def part1():
    global gridsize
    global candidates
    for row in dataset:
        part1,part2 = row.split("-")
        for p2s in part2.split(","):
            addtogrid(int(part1),int(p2s))
    gridsize = len(mygrid.keys())
    print("gridsize",gridsize)
    gridsize = int(gridsize**0.5)-1
    print("dist to middle", gridsize)
    
    for k in mygrid.keys():
        if len(mygrid[k]) == 2:
            mycorners[k] = mygrid[k]
        if len(mygrid[k]) == 3:
            mysides[k] = mygrid[k]

    for corner in mycorners.keys():
        if DEBUG: print("starting at",corner)
        bfs((corner,0))
        if DEBUG: print(candidates)
        if DEBUG: x = input()

    candidates = {key: value for key, value in sorted(candidates.items(), key=lambda item: item[1], reverse=True)}
    if DEBUG: print("sorted answer",candidates)
    return(list(candidates.keys())[0])


def getloweestneighbour(node):
    global invrealgrid
    global mygrid
    neighbourdict = {}
    for neighbour in mygrid[node]:
        if neighbour not in invrealgrid.keys():
            neighbours = set(mygrid[neighbour])
            neighbours -= set(invrealgrid.keys())
            neighbourdict[len(neighbours)] = neighbour
    return neighbourdict[min(neighbourdict.keys())]

def printrealgrid():
    global realgrid
    for row in realgrid:
        print(row)

def buildrealgrid():
    global gridsize
    global realgrid
    global invrealgrid
    for row in range(gridsize+1):
        row = [0]*(gridsize+1)
        realgrid.append(row.copy())
    realgrid[0][0] = list(mycorners.keys())[0] #actual rotation for example = 1
    invrealgrid[realgrid[0][0]] = [0,0]
    realgrid[0][1] = mygrid[realgrid[0][0]][0] #actual rotation for example 1
    invrealgrid[realgrid[0][1]] = [0,1]
    if DEBUG: print(realgrid)
    for x in range(2,gridsize+1):
        realgrid[0][x] = getloweestneighbour(realgrid[0][x-1])
        invrealgrid[realgrid[0][x]] = [0,x]
    if DEBUG: print(realgrid)
    for y in range(1,gridsize+1):
        for x in range(0,gridsize+1):
            realgrid[y][x] = getloweestneighbour(realgrid[y-1][x])
            invrealgrid[realgrid[y][x]] = [y,x]
    if DEBUG: printrealgrid()
    if DEBUG: print(invrealgrid)
    
def dochecks():
    global invrealgrid
    global checks
    if DEBUG: print(invrealgrid)
    c1x,c1y = checks[1][1]-checks[0][1],checks[1][0]-checks[0][0]
    if DEBUG: print("first check", c1x,c1y)
    a1x,a1y = invrealgrid[2][1]-invrealgrid[1][1],invrealgrid[2][0]-invrealgrid[1][0]
    if DEBUG: print("first actual", a1x,a1y)
    c2x,c2y = checks[2][1]-checks[1][1],checks[2][0]-checks[1][0]
    if DEBUG: print("second check", c2x,c2y)
    a2x,a2y = invrealgrid[3][1]-invrealgrid[2][1],invrealgrid[3][0]-invrealgrid[2][0]
    if DEBUG: print("second actual", a2x,a2y)
    c3x,c3y = checks[2][1]-checks[0][1],checks[2][0]-checks[0][0]
    if DEBUG: print("third check", c3x,c3y)
    a3x,a3y = invrealgrid[3][1]-invrealgrid[1][1],invrealgrid[3][0]-invrealgrid[1][0]
    if DEBUG: print("third actual", a3x,a3y)
    
    return (a1x,a1y,a2x,a2y,a3x,a3y) == (c1x,c1y,c2x,c2y,c3x,c3y)

def recreateinvgrid():
    global realgrid
    global invrealgrid
    for y in range(len(realgrid)):
        for x in range(len(realgrid)):
            invrealgrid[realgrid[y][x]] = [y,x]

def rotategrid():
    global realgrid
    realgrid = list(zip(*realgrid[::-1]))
    for row in range(len(realgrid)):
        realgrid[row] = list(realgrid[row])
    recreateinvgrid()

def flipgrid():
    global realgrid
    realgrid = realgrid[::-1]
    if DEBUG: printrealgrid()
    recreateinvgrid()

def calcoffsetanswer():
    global checks
    global invrealgrid
    global file
    target = 2026
    if file == '6.test':
        target = 7
    yoffset = checks[0][0]-invrealgrid[1][0]
    xoffset = checks[0][1]-invrealgrid[1][1]
    return [invrealgrid[target][0]+yoffset,invrealgrid[target][1]+xoffset]

def part2():
    
    buildrealgrid()

    for _ in range(2):
        for _ in range(4):
            rotategrid()
            if DEBUG: printrealgrid()
            if DEBUG: x = input()
            if dochecks():
                return calcoffsetanswer()
        flipgrid()


t0 = datetime.datetime.now()
answer = part1()
print("part 1",answer)
t1 = datetime.datetime.now()
if DEBUG: x = input()
answer = part2()
print("part 2",answer)
t2 = datetime.datetime.now()

td1 = t1-t0
td2 = t2-t1
print("Part 1 time: {} ms".format(td1.microseconds/1000))
print("Part 2 time: {} ms".format(td2.microseconds/1000))