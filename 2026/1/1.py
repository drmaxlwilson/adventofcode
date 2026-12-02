import datetime

with open('1.in') as f:
    dataset = f.readlines()
    dataset = [line.rstrip('\n') for line in dataset]

def part1():
    nums = sorted(list(map(int,dataset)),reverse=True)
    numslist = dict((k,nums.count(k)) for k in set(nums))
    print(numslist)
    nums_sorted_by_values = dict(sorted(numslist.items(), key=lambda item: item[1],reverse=True))
    theirkeys = list(nums_sorted_by_values.keys())
    return theirkeys[0]*theirkeys[1]*theirkeys[2]

def part2():
    nums = sorted(list(map(int,dataset)),reverse=True)
    numslist = dict((k,nums.count(k)) for k in set(nums))
    print(numslist)
    nums_sorted_by_values = dict(sorted(numslist.items(), key=lambda item: item[1]))
    theirkeys = list(nums_sorted_by_values.keys())
    return theirkeys[0]*theirkeys[1]*theirkeys[2]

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