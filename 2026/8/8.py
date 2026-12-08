import datetime

with open('8.in') as f:
    dataset = f.readlines()
    dataset = [line.rstrip('\n') for line in dataset]

def expandpw(seed,minlength):
    n = 1
    while len(seed) < minlength:
        newbit = seed[n-1:n-1+n]
        seed = seed + newbit[::-1]
        n+=1
    return (seed)


def part1():
    _,seed = dataset[0].split(" ")
    _,_,pws = dataset[1].split(" ")
    _,_,pwl = dataset[2].split(" ")
    pws = int(pws)
    pwl = int(pwl)

    pw = expandpw(seed,pws+pwl)
    print("password is",pw)
    return pw[pws-1:pws-1+pwl]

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