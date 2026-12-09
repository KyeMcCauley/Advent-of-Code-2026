# Day 9 Part 1 - basic Python (strings, while loops, if/else only)
width = int(input("Width: "))
height = int(input("Height: "))

# read the board into one long string
grid = ""
row = 0
while row < height:
    grid = grid + input()
    row = row + 1

changed = True
while changed:
    changed = False
    i = 0
    while i < width * height:
        if grid[i] == ".":
            r = i // width
            c = i % width

            # what each side needs: 1 = must connect, 0 = must not, 2 = unknown
            # up
            if r == 0:
                up = 0
            else:
                n = grid[i - width]
                if n == ".":
                    up = 2
                elif n == "|" or n == "7" or n == "F":
                    up = 1
                else:
                    up = 0
            # down
            if r == height - 1:
                down = 0
            else:
                n = grid[i + width]
                if n == ".":
                    down = 2
                elif n == "|" or n == "L" or n == "J":
                    down = 1
                else:
                    down = 0
            # left
            if c == 0:
                left = 0
            else:
                n = grid[i - 1]
                if n == ".":
                    left = 2
                elif n == "-" or n == "L" or n == "F":
                    left = 1
                else:
                    left = 0
            # right
            if c == width - 1:
                right = 0
            else:
                n = grid[i + 1]
                if n == ".":
                    right = 2
                elif n == "-" or n == "7" or n == "J":
                    right = 1
                else:
                    right = 0

            # try each shape: (up, down, left, right) must all be allowed
            count = 0
            found = ""
            if up != 0 and down != 0 and left != 1 and right != 1:
                count = count + 1
                found = "|"
            if up != 1 and down != 1 and left != 0 and right != 0:
                count = count + 1
                found = "-"
            if up != 1 and down != 0 and left != 1 and right != 0:
                count = count + 1
                found = "F"
            if up != 1 and down != 0 and left != 0 and right != 1:
                count = count + 1
                found = "7"
            if up != 0 and down != 1 and left != 1 and right != 0:
                count = count + 1
                found = "L"
            if up != 0 and down != 1 and left != 0 and right != 1:
                count = count + 1
                found = "J"
            if count == 1:
                grid = grid[:i] + found + grid[i + 1:]
                changed = True
        i = i + 1

total = 0
i = 0
while i < width * height:
    ch = grid[i]
    cost = 0
    if ch == "|":
        cost = 2
    if ch == "-":
        cost = 3
    if ch == "F":
        cost = 5
    if ch == "7":
        cost = 7
    if ch == "L":
        cost = 11
    if ch == "J":
        cost = 13
    r = i // width
    c = i % width
    total = total + cost * (1 + r + 1000 * c)
    i = i + 1
print(total)