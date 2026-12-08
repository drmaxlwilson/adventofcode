import datetime
from math import isqrt

DEBUG = False

with open('8.in') as f:
    dataset = f.readlines()
    dataset = [line.rstrip('\n') for line in dataset]

_,seed = dataset[0].split(" ")
_,_,pws = dataset[1].split(" ")
_,_,pwl = dataset[2].split(" ")
pws = int(pws)
pwl = int(pwl)

def expandpw(myseed,minlength):
    n = 1
    while len(myseed) < minlength:
        newbit = myseed[n-1:n-1+n]
        myseed = myseed + newbit[::-1]
        n+=1
    return (myseed)


def part1():
    global seed, pws, pwl
    pw = expandpw(seed,pws+pwl)
    print("password is",pw)
    return pw[pws-1:pws-1+pwl]

def reverseTriangluar(target):
    return (isqrt((8*target)+1) -1) // 2

def triangularNum(num):
    return (num * (num+1)) // 2

def part2():
    global seed, pws, pwl
    answer = ""
    addon = 100000000000000
    if DEBUG: addon = 0
    for n in range(pwl): #for each letter
        target = pws+addon+n-1 #(index is one less than actual)
        if DEBUG: print("looking for letter index:",target)
        #until we reach a step back that is in the length of the seed
        while target >= len(seed): 
            offsetTarget = target-len(seed) #the pattern of adding only applies to added letters (in sections)
            if DEBUG: print("  (this is the:",offsetTarget,"th added letter)")
            nthAddOn = reverseTriangluar(offsetTarget) #this tells us the nth addition that it was part of from the quadratic formulat
            if DEBUG: print("  it was part of the",nthAddOn,"th added section")
            nthSecStart = triangularNum(nthAddOn) #this tells us the actual index of that nth section added
            if DEBUG: print("    that section started at:",nthSecStart)
            distFromNthSecStart = offsetTarget-nthSecStart #we need this to know how many letters in to its section the target is
            if DEBUG: print("    it was letter",distFromNthSecStart,"in that section")
            target = (2*nthAddOn) - distFromNthSecStart #this tells us where the letter came from
                #it came from n+n addon, mins (counting backwards) the distance it is in that section
            if DEBUG: print("  it came from position:",target)
            #will repeat the process until the source letter (target) is inside the seed
        answer += seed[target]
        if DEBUG:print("answer is now",answer)
        if DEBUG:x = input()
    return answer
    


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