with open('Day9/input.txt') as file:
    mainboard = [list(line.strip()) for line in file]

# mainboard = [['.', '.', '.', '#', '.', '.'],
#              ['.', '.', '.', '.', '.', '.'],
#              ['F', '.', '.', '.', 'F', '.'],
#              ['L', '.', '.', '7', '.', '.'],
#              ['.', '.', '.', '.', '.', '.'],
#              ['.', '.', '.', '#', '.', '.']]

directions = [(-1, 0), (0, -1), (1, 0), (0, 1)]
rows = len(mainboard)
cols = len(mainboard[0])
incoming = [[-1 for _ in range(cols)] for _ in range(rows)]
possible = [[-1 for _ in range(cols)] for _ in range(rows)]

def checkKnowable(row, col):
    incMap = {12: "J", 10: "|", 9: "L", 6: "7", 5: "-", 3: "F"}
    points = 0 #Top, Left, Bottom, Right Binary

    if incoming[row][col] == 2:
        if row > 0 and mainboard[row - 1][col] in "7|F":
            points += 8

        if col > 0 and mainboard[row][col - 1] in "-LF":
            points += 4

        if row + 1 < rows and mainboard[row + 1][col] in "J|L":
            points += 2

        if col + 1 < cols and mainboard[row][col + 1] in "-7J":
            points += 1
        
    elif possible[row][col] == 2:         
        if row > 0 and mainboard[row - 1][col] in ".F|7":
            points += 8

        if col > 0 and mainboard[row][col - 1] in ".-LF":
            points += 4

        if row + 1 < rows and mainboard[row + 1][col] in ".|JL":
            points += 2

        if col + 1 < cols and mainboard[row][col + 1] in ".-J7":
            points += 1

    
    if points != 0:
        # if points == 1:
        #     print(mainboard)
        #     print(row, col)
        mainboard[row][col] = incMap[points]
        if row > 0 and mainboard[row - 1][col] == ".":
            checkAdjacent(row - 1, col)
            checkKnowable(row - 1, col)

        if col > 0 and mainboard[row][col - 1] == ".":
            checkAdjacent(row, col - 1)
            checkKnowable(row, col - 1)

        if row + 1 < rows and mainboard[row + 1][col] == ".":
            checkAdjacent(row + 1, col)
            checkKnowable(row + 1, col)

        if col + 1 < cols and mainboard[row][col + 1] == ".":
            checkAdjacent(row, col + 1)
            checkKnowable(row, col + 1)
        return True

    return False

def checkAdjacent(r, c):
    if mainboard[r][c] != ".":
        return

    possible[r][c] = 0
    incoming[r][c] = 0
    for dr, dc in directions:
        tempr = dr + r
        tempc = dc + c

        if 0 <= tempr < rows and 0 <= tempc < cols:
            if mainboard[tempr][tempc] == ".":
                possible[r][c] += 1

            elif mainboard[tempr][tempc] == "F":
                if dr == -1 or dc == -1:
                    possible[r][c] += 1
                    incoming[r][c] += 1

            elif mainboard[tempr][tempc] == "|":
                if dr == -1 or dr == 1:
                    possible[r][c] += 1
                    incoming[r][c] += 1

            elif mainboard[tempr][tempc] == "L":
                if dc == -1 or dr == 1:
                    possible[r][c] += 1
                    incoming[r][c] += 1

            elif mainboard[tempr][tempc] == "-":
                if dc == -1 or dc == 1:
                    possible[r][c] += 1
                    incoming[r][c] += 1

            elif mainboard[tempr][tempc] == "J":
                if dr == 1 or dc == 1:
                    possible[r][c] += 1
                    incoming[r][c] += 1

            elif mainboard[tempr][tempc] == "7":
                if dr == -1 or dc == 1:
                    possible[r][c] += 1
                    incoming[r][c] += 1


for r in range(rows):
    for c in range(cols):
        checkAdjacent(r, c)
        checkKnowable(r, c)


def checkTime():
    time = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13, ".": 0, "#": 0}
    totalTime = 0

    for r in range(rows):
        for c in range(cols):
            totalTime += (r + c * 1000 + 1) * time[mainboard[r][c]]

    return totalTime

print("Task 1: ", checkTime())
