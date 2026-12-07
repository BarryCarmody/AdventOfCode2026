instructions = {}

with open('Day7/input.txt') as file:
    for line in file:
        line = line.split()
        instructions[line[0]] = line[1:]

# A lot of unrelated instructions included, so isolate required instructions
preReqs = {} # Count
postReqs = {} # List of locations

identifyPreReqs = ['SHOVEL']
postReqs['SHOVEL'] = set()

def getPreReqs(location: str):
    instruct = instructions[location]

    # Given Location
    if instruct[1] == 'at':
        preReqs[location] = 0
        return

    # Relative to point
    if instruct[1][0] == "+" or instruct[1][0] == "-":
        preReqs[location] = 1
        if instruct[-1] not in postReqs:
            postReqs[instruct[-1]] = set()
            identifyPreReqs.append(instruct[-1])
        postReqs[instruct[-1]].add(location)
        return

    # Between points
    if instruct[1] == "between":
        if instruct[2] not in postReqs:
            postReqs[instruct[2]] = set()
            identifyPreReqs.append(instruct[2])
        
        if instruct[4] not in postReqs:
            postReqs[instruct[4]] = set()
            identifyPreReqs.append(instruct[4])

        preReqs[location] = 2
        postReqs[instruct[2]].add(location)
        postReqs[instruct[4]].add(location)
        return

# Identify all required Locations
while identifyPreReqs:
    location = identifyPreReqs.pop() 
    getPreReqs(location)

locatable = []
known = {}

for l in preReqs:
    if preReqs[l] == 0:
        locatable.append(l)

def locate(location):
    instruct = instructions[location]
    # Given Location
    if instruct[1] == 'at':
        known[location] = (int(instruct[-1].split(',')[0]), int(instruct[-1].split(',')[1]))
    
    elif instruct[1][0] == "+" or instruct[1][0] == "-":
        known[location] = (known[instruct[-1]][0] + int(instruct[1].split(',')[0]), known[instruct[-1]][1] + int(instruct[1].split(',')[1]))

    elif instruct[1] == "between":
        l1, l2 = instruct[2], instruct[4]
        known[location] = ((known[l1][0] + known[l2][0]) // 2, (known[l1][1] + known[l2][1]) // 2)

    
    for step in postReqs[location]:
        preReqs[step] -= 1
        if preReqs[step] == 0:
            locatable.append(step)
    

while locatable:
    locating = locatable.pop()
    locate(locating)


print("Task 1: ", known["SHOVEL"])