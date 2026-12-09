import datetime

def printgrid():
    for row in dataset:
        print("".join(row))


with open('9.in') as f:
    dataset = f.readlines()
    dataset = [list(line.rstrip('\n')) for line in dataset]
# printgrid()

def canAConnectFromB(ax,ay,bx,by):
    if ax < 0 or ay < 0 or ax >= len(dataset[0]) or ay >= len(dataset):
        return False
    chipbit = dataset[ay][ax]
    if chipbit == ".": return True
    elif chipbit == "#": return False
    elif chipbit == "|":
        if ax == bx and (ay==by-1 or ay == by+1): return True
        else: return False
    elif chipbit == "-":
        if ay == by and (ax==bx+1 or ax == bx-1): return True
        else: return False
    elif chipbit == "F":
        if ay == by-1 and ax == bx: return True
        elif ax == bx-1 and ay == by: return True
        else: return False
    elif chipbit == "7":
        if ay == by-1 and ax == bx: return True
        elif ax == bx+1 and ay == by: return True
        else: return False
    elif chipbit == "J":
        if ay == by+1 and ax == bx: return True
        elif ax == bx+1 and ay == by: return True
        else: return False
    elif chipbit == "L":
        if ay == by+1 and ax == bx: return True
        elif ax == bx-1 and ay == by: return True
        else: return False

def getPossConnections(x,y):
    availableDirections = [0,0,0,0] #up, right, down, left, or NESW
    if canAConnectFromB(x,y-1,x,y): availableDirections[0]+=1
    if canAConnectFromB(x-1,y,x,y): availableDirections[3]+=1
    if canAConnectFromB(x,y+1,x,y): availableDirections[2]+=1
    if canAConnectFromB(x+1,y,x,y): availableDirections[1]+=1
    return availableDirections

def calculateprice():
    totalprice = 0 
    pricedict = {"|":2, "-":3, "F":5, "7":7, "L":11, "J":13}
    for y in range(len(dataset[0])):
        for x in range(len(dataset)):
            if dataset[y][x] in pricedict.keys():
                totalprice += pricedict[dataset[y][x]]*(1+y+(x*1000))
    return totalprice
            

def part1():
    # print("0,0",getPossConnections(0,0))
    # print("0,1",getPossConnections(0,1))
    # print("2,0",getPossConnections(2,0))

    changes = True
    while changes == True:
        changes = False
        for y in range(len(dataset)):
            for x in range(len(dataset[0])):
                if dataset[y][x] == ".":
                    if getPossConnections(x,y) == [0,1,1,0]: 
                        dataset[y][x] = "F"
                        changes = True
                    if getPossConnections(x,y) == [1,1,0,0]: 
                        dataset[y][x] = "L"
                        changes = True
                    if getPossConnections(x,y) == [0,0,1,1]: 
                        dataset[y][x] = "7"
                        changes = True
                    if getPossConnections(x,y) == [1,0,0,1]: 
                        dataset[y][x] = "J"
                        changes = True
                    if getPossConnections(x,y) == [1,0,1,0]: 
                        dataset[y][x] = "|"
                        changes = True
                    if getPossConnections(x,y) == [0,1,0,1]: 
                        dataset[y][x] = "-"
                        changes = True
                    if getPossConnections(x,y) == [0,1,1,1] and dataset[y][x-1] in ["F","L","-"] and dataset[y][x+1] in ["J","7","-"]:
                        dataset[y][x] = "-"
                        changes = True
                    if x > 0 and x < len(dataset[0])-1 and dataset[y][x-1] in ["F","L","-"] and dataset[y][x+1] in ["J","7","-"]:
                        dataset[y][x] = "-"
                        changes = True
                    if y > 0 and y < len(dataset)-1 and dataset[y-1][x] in ["F","7","|"] and dataset[y+1][x] in ["L","J","|"]:
                        dataset[y][x] = "|"
                        changes = True
                    if x > 0 and y > 0 and dataset[y-1][x] in ["F","7","|"] and dataset[y][x-1] in ["F","L","-"]:
                        dataset[y][x] = "J"
                        changes = True
                    if x < len(dataset[0])-1 and y > 0 and dataset[y-1][x] in ["F","7","|"] and dataset[y][x+1] in ["J","7","-"]:
                        dataset[y][x] = "L"
                        changes = True
                    if y < len(dataset)-1 and x > 0 and dataset[y+1][x] in ["L","J","|"] and dataset[y][x-1] in ["F","L","-"]:
                        dataset[y][x] = "7"
                        changes = True
                    if y < len(dataset)-1 and x < len(dataset[0])-1 and dataset[y+1][x] in ["L","J","|"] and dataset[y][x+1] in ["J","7","-"]:
                        dataset[y][x] = "F"
                        changes = True
    # printgrid()
    return calculateprice()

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