import datetime

DEBUG = False

with open('4.in') as f:
    dataset = f.readlines()
    dataset = [line.rstrip('\n') for line in dataset]

def part1():
    answer = 0
    for barcode in dataset:
        chars = set(list(barcode))
        if "?" in chars:
            chars.remove('?')
        if DEBUG: print(barcode)
        if DEBUG: print(chars)
        if len(chars) <= 1:
            if DEBUG: print(1)
            answer += 1
        else:
            for modder in range(len(chars),len(barcode)+1):
                viableanswer = ["?"]*modder
                if DEBUG: print(viableanswer)
                viable = False
                for d in range(len(barcode)):
                    viable = True
                    if (barcode[d]) != "?":
                        if viableanswer[d%modder] == "?" or viableanswer[d%modder] == barcode[d]:
                            viableanswer[d%modder] = barcode[d]
                        else:
                            viable = False
                            break
                if viable == True:
                    if DEBUG: print("viable answer", viableanswer)
                    answer+= modder
                    break
        # x = input()                                   
    return answer

def part2():
    answer = 0 
    barcode = "".join(dataset)
    if DEBUG: print(barcode)
    if DEBUG: x = input()

    chars = set(list(barcode))
    if "?" in chars:
        chars.remove('?')
    if DEBUG: print(barcode)
    if DEBUG: print(chars)
    if len(chars) <= 1:
        if DEBUG: print(1)
        answer += 1
    else:
        for modder in range(len(chars),len(barcode)+1):
            viableanswer = ["?"]*modder
            if DEBUG: print(viableanswer)
            viable = False
            for d in range(len(barcode)):
                viable = True
                if (barcode[d]) != "?":
                    if viableanswer[d%modder] == "?" or viableanswer[d%modder] == barcode[d]:
                        viableanswer[d%modder] = barcode[d]
                    else:
                        viable = False
                        break
            if viable == True:
                if DEBUG: print("viable answer", viableanswer)
                answer+= modder
                break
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