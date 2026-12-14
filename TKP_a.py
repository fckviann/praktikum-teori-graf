import turtle

size = 8
movex = [2, 1, -1, -2, -2, -1, 1, 2]
movey = [1, 2, 2, 1, -1, -2, -2, -1]
cols = "abcdefgh"

#Read input from terminal
while True:
    rawinput = input("Enter start square: ").strip().lower()
    if len(rawinput) == 2 and rawinput[0] in cols and rawinput[1] in "12345678":
        startcol = cols.index(rawinput[0])
        startrow = size - int(rawinput[1])
        break
    print("Invalid input.")

#Board and Warnsdorff's Rule
board = [[-1 for col in range(size)] for row in range(size)]
path = []
logs = []
row = startrow
col = startcol
success = True

for step in range(1, size * size + 1):
    board[row][col] = step
    square = f"{cols[col]}{size - row}"
    path.append((row, col, square))

    if step == size * size:
        break

    candidates = []
    for index in range(8):
        nextrow = row + movey[index]
        nextcol = col + movex[index]
        if 0 <= nextrow < size and 0 <= nextcol < size and board[nextrow][nextcol] == -1:
            degree = 0
            for subindex in range(8):
                checkrow = nextrow + movey[subindex]
                checkcol = nextcol + movex[subindex]
                if 0 <= checkrow < size and 0 <= checkcol < size and board[checkrow][checkcol] == -1:
                    degree += 1
            distance = (nextrow - 3.5) ** 2 + (nextcol - 3.5) ** 2
            candidates.append((degree, -distance, nextrow, nextcol))

    if not candidates:
        success = False
        break

    candidates.sort()
    chosen = candidates[0]
    nextsquare = f"{cols[chosen[3]]}{size - chosen[2]}"
    logs.append(f"Step {step:2d}: {square} (min degree: {chosen[0]})")
    row = chosen[2]
    col = chosen[3]

#Print explanation, trace, board matrix
if success:
    startlabel = path[0][2]
    endlabel = path[-1][2]

    print(f"Start Point: {startlabel}")
    print(f"End Point  : {endlabel}")
    print(f"Total Nodes: {len(path)}\n")

    print("Step by Step Decision")
    for entry in logs:
        print(entry)

    print("    a  b  c  d  e  f  g  h")
    print("  +------------------------")
    for row in range(size):
        rowtext = f"{size - row} | "
        for col in range(size):
            rowtext += f"{board[row][col]:2d} "
        print(rowtext)

    #Draw chessboard, labels, path visual
    screen = turtle.Screen()
    screen.title(f"The Knight's Tour - Open Tour ({startlabel} to {endlabel})")
    screen.setup(680, 680)

    pen = turtle.Turtle()
    pen.speed(0)
    pen.hideturtle()

    cellsize = 64
    offset = (size * cellsize) / 2

    for row in range(size):
        for col in range(size):
            x = col * cellsize - offset
            y = offset - (row + 1) * cellsize
            pen.penup()
            pen.goto(x, y)
            pen.pendown()
            if (row + col) % 2 == 0:
                pen.fillcolor("#f0d9b5")
            else:
                pen.fillcolor("#b58863")
            pen.begin_fill()
            for side in range(4):
                pen.forward(cellsize)
                pen.left(90)
            pen.end_fill()

    pen.color("#1f2937")
    for index in range(size):
        labelx = index * cellsize - offset + cellsize / 2
        pen.penup()
        pen.goto(labelx, -offset - 24)
        pen.write(cols[index], align="center", font=("Arial", 12, "bold"))
        pen.goto(labelx, offset + 8)
        pen.write(cols[index], align="center", font=("Arial", 12, "bold"))

        labely = offset - index * cellsize - cellsize / 2 - 7
        pen.goto(-offset - 20, labely)
        pen.write(str(size - index), align="center", font=("Arial", 12, "bold"))
        pen.goto(offset + 20, labely)
        pen.write(str(size - index), align="center", font=("Arial", 12, "bold"))

    pen.speed(6)
    pen.pensize(2)

    for index, node in enumerate(path):
        centerx = node[1] * cellsize - offset + cellsize / 2
        centery = offset - node[0] * cellsize - cellsize / 2

        if index == 0:
            pen.penup()
            pen.goto(centerx, centery)
            pen.dot(22, "#16a34a")
            pen.color("#ffffff")
            pen.goto(centerx, centery - 5)
            pen.write("1", align="center", font=("Arial", 9, "bold"))
            pen.goto(centerx, centery + 13)
            pen.color("#15803d")
            pen.write("START", align="center", font=("Arial", 8, "bold"))
            pen.goto(centerx, centery)
            pen.color("#111827")
            pen.pendown()
        else:
            pen.color("#111827")
            pen.goto(centerx, centery)
            if index == len(path) - 1:
                pen.dot(22, "#dc2626")
                pen.color("#ffffff")
                pen.goto(centerx, centery - 5)
                pen.write("64", align="center", font=("Arial", 9, "bold"))
                pen.goto(centerx, centery + 13)
                pen.color("#b91c1c")
                pen.write("END", align="center", font=("Arial", 8, "bold"))
                pen.goto(centerx, centery)
            else:
                pen.dot(18, "#2563eb")
                pen.color("#ffffff")
                pen.goto(centerx, centery - 5)
                pen.write(str(index + 1), align="center", font=("Arial", 8, "bold"))
                pen.goto(centerx, centery)

    turtle.done()
else:
    print("No solution found.")