import datetime
from functools import cache
import sys

sys.setrecursionlimit(10000)

possibleanswers = set()
possibleanswers.add(0)

def parseinput(thestring):
    commands = thestring.split()
    print("original commands:", commands)
    count = 0
    for command in commands:
        command = command[1:-1]
        if command == 'bksp':
            commanddict[count] = [0,True]
        elif command == 'oct':
            commanddict[count] = [1,True]
        elif len(command)==1:
            commanddict[count] = [2,int(command)]
        elif len(command)==4 and command[1] == '-':
            commanddict[count] = [3,""+command[0]+command[3]]
        elif len(command)==2:
            if command[0] == '*':
                commanddict[count] = [4,int(command[1])]
            elif command[0] == '/':
                commanddict[count] = [5,int(command[1])]
        count+=1
    print("command dict", commanddict)
            
def process(microwavescreen, command, value):
    if command == 0:
        return microwavescreen//10
    if command == 1:
        temp = oct(microwavescreen)[2:]
        if len(temp) > 4:
            return microwavescreen
        else:
            return int(temp)
    if command == 2:
        if microwavescreen == 0:
            return value
        elif len(str(microwavescreen)) == 4:
            return microwavescreen
        else:
            return int(str(microwavescreen)+str(value))
    if command == 3:
        return int(str(microwavescreen).replace(value[0],value[1]))
    if command == 4:
        temp = microwavescreen*value
        if len(str(temp)) > 4:
            return microwavescreen
        else:
            return temp
    if command == 5:
        return microwavescreen//value

@cache
def pressbutton(microwavescreen,depth):
    # print("pressing button", depth, "of", MAXDEPTH)
    for button in commanddict.keys():
        microwaveupdate = process(microwavescreen,commanddict[button][0],commanddict[button][1])
        if microwaveupdate != microwavescreen and microwaveupdate not in possibleanswers:
            possibleanswers.add(microwaveupdate)
            # if depth < MAXDEPTH:
            pressbutton(microwaveupdate,depth+1)


with open('5.in') as f:
    dataset = f.readlines()
    dataset = [line.rstrip('\n') for line in dataset]
commanddict = {}
parseinput(dataset[0])
# MAXDEPTH = 3

def part1():
    # print("maxdepth now",MAXDEPTH)
    pressbutton(0,1)
    return sum(sorted(possibleanswers))


# def part2():
#     return True

t0 = datetime.datetime.now()
answer = part1()
print("part 1",answer)
t1 = datetime.datetime.now()
# answer = part2()
# print("part 2",answer)
# t2 = datetime.datetime.now()

td1 = t1-t0
# td2 = t2-t1
print("Part 1 time: {} ms".format(td1.microseconds/1000))
# print("Part 2 time: {} ms".format(td2.microseconds/1000))