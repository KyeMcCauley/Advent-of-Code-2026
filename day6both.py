# Advent of Code 2026 - Day 6: Obscured Airfield (Part 1 + Part 2)
# Run:  python3 day6both.py      (needs input.txt in the same folder)

# ---------- read the instruction manual ----------
links = {}   # light id -> list of connected light ids
for line in open("input.txt"):
    line = line.strip()
    if line == "":
        continue
    parts = line.split("-")
    a = int(parts[0])
    if a not in links:
        links[a] = []
    for text in parts[1].split(","):
        b = int(text)
        if b not in links:
            links[b] = []
        if b not in links[a]:
            links[a].append(b)
        if a not in links[b]:
            links[b].append(a)

ids = list(links.keys())
size = int(len(ids) ** 0.5 + 0.5)   # grid is size x size (41 x 41)
half = size // 2


def common(x, y):
    # lights connected to both x and y
    result = []
    for n in links[x]:
        if n in links[y]:
            result.append(n)
    return result


def cells_next_to(cell):
    r = cell[0]
    c = cell[1]
    return [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]


# ---------- unfold the tangle into a grid ----------
# Start with a light that has 4 wires and whose neighbors all have 4 wires.
start = 0
for n in ids:
    if len(links[n]) == 4:
        all_four = True
        for m in links[n]:
            if len(links[m]) != 4:
                all_four = False
        if all_four:
            start = n
            break

near = links[start]
pair_a = 0
pair_b = 0
for i in range(4):
    for j in range(i + 1, 4):
        # opposite neighbors share only the start light
        if len(common(near[i], near[j])) == 1 and pair_a == 0:
            pair_a = near[i]
            pair_b = near[j]
others = []
for n in near:
    if n != pair_a and n != pair_b:
        others.append(n)

pos = {}      # light id -> (row, col)
taken = {}    # (row, col) -> light id
pos[start] = (0, 0)
pos[pair_a] = (0, 1)
pos[pair_b] = (0, -1)
pos[others[0]] = (1, 0)
pos[others[1]] = (-1, 0)
for n in pos:
    taken[pos[n]] = n

changed = True
while changed:
    changed = False
    for x in ids:
        if x in pos:
            continue
        placed = []
        for y in links[x]:
            if y in pos:
                placed.append(y)
        if len(placed) == 0:
            continue

        if len(placed) >= 2:
            # the new cell must touch every placed neighbor
            options = []
            for cell in cells_next_to(pos[placed[0]]):
                touches_all = True
                for y in placed:
                    if cell not in cells_next_to(pos[y]):
                        touches_all = False
                if touches_all and cell not in taken:
                    options.append(cell)
            if len(options) == 1:
                pos[x] = options[0]
                taken[options[0]] = x
                changed = True
        else:
            # one placed neighbor: use the square corners to pick the direction
            px = placed[0]
            p = pos[px]
            good = []
            for cell in cells_next_to(p):
                if cell in taken:
                    continue
                bad = 0
                refs = 0
                for q in links[px]:
                    if q in pos and q != x:
                        refs = refs + 1
                        dr = (cell[0] - p[0]) * (pos[q][0] - p[0])
                        dc = (cell[1] - p[1]) * (pos[q][1] - p[1])
                        perpendicular = (dr + dc == 0)
                        corner = False
                        for z in common(x, q):
                            if z != px:
                                corner = True
                        if perpendicular != corner:
                            bad = bad + 1
                if bad == 0 and refs >= 2:
                    good.append(cell)
            if len(good) == 1:
                pos[x] = good[0]
                taken[good[0]] = x
                changed = True

# shift so the grid runs 0..size-1 in both directions
min_r = 999999
min_c = 999999
for n in pos:
    if pos[n][0] < min_r:
        min_r = pos[n][0]
    if pos[n][1] < min_c:
        min_c = pos[n][1]
grid = {}
for n in pos:
    grid[n] = (pos[n][0] - min_r, pos[n][1] - min_c)

# ---------- Part 1: light in the exact middle ----------
for n in grid:
    if grid[n] == (half, half):
        part1 = n
print("Part 1:", part1)

# ---------- Part 2: orient the grid, then find light 2026 ----------
want1 = (47, 30)
want2 = (29, 59)
want3 = (56, 35)


def turn(cell, swap, flip_a, flip_b):
    a = cell[0]
    b = cell[1]
    if swap == 1:
        t = a
        a = b
        b = t
    return (a * flip_a, b * flip_b)


part2 = ""
for swap in [0, 1]:
    for flip_a in [1, -1]:
        for flip_b in [1, -1]:
            t1 = turn(grid[1], swap, flip_a, flip_b)
            t2 = turn(grid[2], swap, flip_a, flip_b)
            t3 = turn(grid[3], swap, flip_a, flip_b)
            off_a = want1[0] - t1[0]
            off_b = want1[1] - t1[1]
            ok2 = (t2[0] + off_a == want2[0] and t2[1] + off_b == want2[1])
            ok3 = (t3[0] + off_a == want3[0] and t3[1] + off_b == want3[1])
            if ok2 and ok3:
                t = turn(grid[2026], swap, flip_a, flip_b)
                part2 = str(t[0] + off_a) + "," + str(t[1] + off_b)
print("Part 2:", part2)