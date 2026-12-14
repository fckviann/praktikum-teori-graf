import turtle
import random

size = 8
movex = [2, 1, -1, -2, -2, -1, 1, 2]
movey = [1, 2, 2, 1, -1, -2, -2, -1]
cols = "abcdefgh"

# Membaca input kotak awal dari terminal
while True:
    rawinput = input("Enter start square: ").strip().lower()
    if len(rawinput) == 2 and rawinput[0] in cols and rawinput[1] in "12345678":
        startcol = cols.index(rawinput[0])
        startrow = size - int(rawinput[1])
        break
    print("Invalid input.")

# Papan dan algoritma Warnsdorff's Rule untuk Closed Tour
maxattempts = 500
success = False
board = []
path = []
logs = []

for attempt in range(maxattempts):
    board = [[-1 for col in range(size)] for row in range(size)]
    path = []
    logs = []
    row = startrow
    col = startcol
    validtour = True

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
                # Menghitung derajat (jumlah langkah lanjutan yang tersedia)
                degree = 0
                for subindex in range(8):
                    checkrow = nextrow + movey[subindex]
                    checkcol = nextcol + movex[subindex]
                    if 0 <= checkrow < size and 0 <= checkcol < size and board[checkrow][checkcol] == -1:
                        degree += 1

                # Tie-breaker menggunakan jarak dari pusat papan
                distance = (nextrow - 3.5) ** 2 + (nextcol - 3.5) ** 2
                # Tambahkan sedikit acakan pada percobaan ulang jika belum ketemu closed tour
                noise = 0 if attempt == 0 else random.uniform(-0.5, 0.5)
                candidates.append((degree, -distance + noise, nextrow, nextcol))

        if not candidates:
            validtour = False
            break

        candidates.sort()
        chosen = candidates[0]
        logs.append(f"Step {step:2d}: {square} (min degree: {chosen[0]})")
        row = chosen[2]
        col = chosen[3]

    # Cek apakah kotak terakhir merupakan attacking square dari kotak awal
    if validtour:
        dx = abs(row - startrow)
        dy = abs(col - startcol)
        if (dx == 2 and dy == 1) or (dx == 1 and dy == 2):
            logs.append(f"Step 64: {path[-1][2]} -> attacks {path[0][2]} (Closed Tour)")
            success = True
            break

# Menampilkan penjelasan, jejak langkah, dan matriks papan di terminal
if success:
    startlabel = path[0][2]
    endlabel = path[-1][2]

    print(f"Start Point: {startlabel}")
    print(f"End Point  : {endlabel} (Attacking Square of {startlabel})")
    print(f"Total Nodes: {len(path)}\n")

    print("Step by Step Decision")
    for entry in logs:
        print(entry)

    print("\n    a  b  c  d  e  f  g  h")
    print("  +------------------------")
    for row in range(size):
        rowtext = f"{size - row} | "
        for col in range(size):
            rowtext += f"{board[row][col]:2d} "
        print(rowtext)

    # Menggambar papan catur, label koordinat, dan visualisasi rute
    screen = turtle.Screen()
    screen.title(f"The Knight's Tour - Closed Tour ({startlabel} to {endlabel})")
    screen.setup(680, 680)

    pen = turtle.Turtle()
    pen.speed(0)
    pen.hideturtle()

    cellsize = 64
    offset = (size * cellsize) / 2

    # Menggambar petak papan catur 8x8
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

    # Menulis label huruf (a-h) dan angka (1-8) di tepi papan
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

    # Menggambar jalur pergerakan kuda langkah demi langkah
    pen.speed(6)
    pen.pensize(2)

    startx = path[0][1] * cellsize - offset + cellsize / 2
    starty = offset - path[0][0] * cellsize - cellsize / 2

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

                # Menggambar garis penutup dari kotak 64 kembali ke kotak 1
                pen.color("#dc2626")
                pen.pensize(2.5)
                pen.goto(startx, starty)
            else:
                pen.dot(18, "#2563eb")
                pen.color("#ffffff")
                pen.goto(centerx, centery - 5)
                pen.write(str(index + 1), align="center", font=("Arial", 8, "bold"))
                pen.goto(centerx, centery)

    turtle.done()
else:
    print("No closed tour solution found.")
