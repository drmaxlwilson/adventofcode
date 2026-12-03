import datetime

with open('3.in') as f:
    dataset = f.readlines()
    dataset = [line.rstrip('\n') for line in dataset]

def part1():
    w = len(dataset[0])
    h = len(dataset)
    foundsquares = set()
    for y in range(0,h-1):
        for x in range(0,w-1):
            if dataset[y][x] == '#':
                # print("found",(y,x))
                for n in range(1,min(h-y,w-x)):
                    # print("trying",y+n,x+n)
                    if dataset[y+n][x] == '#' and dataset[y+n][x+n] == '#' and dataset[y][x+n] == '#':
                        foundsquares.add((y,x,y+n,x+n))
                        # print((y,x,y+n,x+n))
    return len(foundsquares)


def part2():
    w = len(dataset[0])
    h = len(dataset)
    foundsquares = set()
    for y in range(0,h-1):
        for x in range(0,w-1):
            if dataset[y][x] == '#':
                # print("found",(y,x))
                for b in range(0,h-y):
                    for a in range(1,w-x):
                        # print("trying",y+b,x+a)
                        if dataset[y+b][x+a] == '#':
                            # print("found a #",(y+b,x+a))
                            if y+b+a < h and x+a-b >= 0 and dataset[y+b+a][x+a-b] == '#':
                                if y+b+a-b >= 0 and x+a-b-a >= 0 and dataset[y+b+a-b][x+a-b-a] == '#':
                                    foundsquares.add((y,x,y+b,x+a))
                                    # print((y,x,y+b,x+a))
    return len(foundsquares)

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