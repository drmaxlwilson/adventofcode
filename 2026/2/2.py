import datetime

waypoints = "roygbv"

with open('2.in') as f:
    dataset = f.readlines()
    dataset = [line.rstrip('\n') for line in dataset]

def part1():
    for row in dataset:
        total = 0
        last = "r"
        for wp in range(0,len(row)):
            distance = getdist(last,row[wp])
            total += distance
            last = row[wp]
        print(total)
    return total

def part2():
    for row in dataset:
        chars = list(row)
        chardict = dict((k,chars.count(k)) for k in set(chars))
        print(chardict)
        total = 0
        idealpath = "rvbgyo"
        last = "r"
        if "r" in chardict.keys():
            total = total + (6*chardict["r"])
        for c in range(1,len(idealpath)):
            if idealpath[c] in chardict.keys():
                distance = getdist(last,idealpath[c])
                total+=distance
                total = total + (6*(chardict[idealpath[c]]-1))
                last = idealpath[c]
        print(total)
    return total

def getdist(a,b):
    stepfrom = waypoints.index(a)
    stepto = waypoints.index(b)
    distance = stepto - stepfrom
    if distance <= 0:
        distance += 6
    print(stepfrom,stepto,distance)
    return distance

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