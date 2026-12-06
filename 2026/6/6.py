import datetime
from collections import deque 

gridsize = 0
mygrid = {}
mycorners = {}
mysides = {}
candidates = {}

with open('6.in') as f:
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
            print("on",node,"at depth",depth)
            print("remaining queue",queue)
            if depth==gridsize:
                print("found candidate",node)
                if node not in candidates.keys():
                    candidates[node] = 0
                candidates[node] += 1
            else:
                print("visited now:",visited)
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
        print("starting at",corner)
        bfs((corner,0))
        print(candidates)
        # x = input()

    candidates = {key: value for key, value in sorted(candidates.items(), key=lambda item: item[1], reverse=True)}
    print("sorted answer",candidates)
    return(list(candidates.keys())[0])


def part2():
    return True


t0 = datetime.datetime.now()
answer = part1()
print("part 1",answer)
t1 = datetime.datetime.now()
answer = part2()
print("part 2",answer)
t2 = datetime.datetime.now()

td1 = t1-t0
td2 = t2-t1
print("Part 1 time: {} ms".format(td1.microseconds/1000))
print("Part 2 time: {} ms".format(td2.microseconds/1000))