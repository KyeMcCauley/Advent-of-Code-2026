# Day 10: Icy Expanse - Part 1 and Part 2
# Uses while loops and lists only (no functions, no for loops)
# Needs your puzzle input saved as input.txt next to this file
f = open("input.txt")
text = f.read().strip()
f.close()
regions = text.split("\n\n")

total1 = 1
total2 = 1
r = 0
while r < len(regions):
    grid = regions[r].split("\n")
    rows = len(grid)
    cols = len(grid[0])

    # find robots and shelters (position = row * cols + col)
    robots = []
    shelters = []
    y = 0
    while y < rows:
        x = 0
        while x < cols:
            if grid[y][x] == "@":
                robots.append(y * cols + x)
            if grid[y][x] == "S":
                shelters.append(y * cols + x)
            x += 1
        y += 1

    # four moves: up, down, left, right
    moves = [-cols, cols, -1, 1]

    # ---------- PART 1 ----------
    # cost[i][j] = steps for robot i to reach shelter j (breadth first search)
    cost = []
    i = 0
    while i < len(robots):
        dist = {}
        dist[robots[i]] = 0
        queue = [robots[i]]
        q = 0
        while q < len(queue):
            cur = queue[q]
            q += 1
            d = 0
            while d < 4:
                nxt = cur + moves[d]
                if grid[nxt // cols][nxt % cols] != "#" and nxt not in dist:
                    dist[nxt] = dist[cur] + 1
                    queue.append(nxt)
                d += 1
        row = []
        j = 0
        while j < len(shelters):
            if shelters[j] in dist:
                row.append(dist[shelters[j]])
            else:
                row.append(10 ** 6)
            j += 1
        cost.append(row)
        i += 1

    # best[mask] = cheapest cost when the shelters in mask are taken
    n = len(robots)
    best = {}
    best[0] = 0
    mask = 0
    while mask < 2 ** len(shelters):
        if mask in best:
            count = 0
            j = 0
            while j < len(shelters):
                if (mask // 2 ** j) % 2 == 1:
                    count += 1
                j += 1
            if count < n:
                j = 0
                while j < len(shelters):
                    if (mask // 2 ** j) % 2 == 0:
                        newmask = mask + 2 ** j
                        c = best[mask] + cost[count][j]
                        if newmask not in best or c < best[newmask]:
                            best[newmask] = c
                    j += 1
        mask += 1

    answer1 = 10 ** 9
    keys = list(best)
    k = 0
    while k < len(keys):
        m = keys[k]
        k += 1
        count = 0
        j = 0
        while j < len(shelters):
            if (m // 2 ** j) % 2 == 1:
                count += 1
            j += 1
        if count == n and best[m] < answer1:
            answer1 = best[m]

    # ---------- PART 2 ----------
    # hdist[p] = steps from tile p to the nearest shelter (ignoring robots)
    hdist = {}
    queue = []
    j = 0
    while j < len(shelters):
        hdist[shelters[j]] = 0
        queue.append(shelters[j])
        j += 1
    q = 0
    while q < len(queue):
        cur = queue[q]
        q += 1
        d = 0
        while d < 4:
            nxt = cur + moves[d]
            if grid[nxt // cols][nxt % cols] != "#" and nxt not in hdist:
                hdist[nxt] = hdist[cur] + 1
                queue.append(nxt)
            d += 1

    # A* search. A state is the sorted list of robot positions.
    # buckets[f] holds states whose (steps so far + estimate) is f
    start = tuple(sorted(robots))
    steps = {}
    steps[start] = 0
    biggest = 0
    i = 0
    while i < n:
        if hdist[start[i]] > biggest:
            biggest = hdist[start[i]]
        i += 1
    buckets = []
    f = 0
    while f < 5000:
        buckets.append([])
        f += 1
    buckets[biggest].append(start)
    answer2 = -1
    f = 0
    while answer2 == -1 and f < 5000:
        b = 0
        while b < len(buckets[f]) and answer2 == -1:
            state = buckets[f][b]
            b += 1
            s = steps[state]

            # skip old entries and check if every robot is in a shelter
            est = 0
            allin = True
            i = 0
            while i < n:
                if hdist[state[i]] > est:
                    est = hdist[state[i]]
                if grid[state[i] // cols][state[i] % cols] != "S":
                    allin = False
                i += 1
            if s + est != f:
                continue
            if allin:
                answer2 = s
                continue

            d = 0
            while d < 4:
                dv = moves[d]
                # robots in front must move first
                order = list(state)
                if dv > 0:
                    order.sort(reverse=True)
                else:
                    order.sort()
                taken = set(state)
                newpos = []
                i = 0
                while i < n:
                    p = order[i]
                    t = p + dv
                    if grid[t // cols][t % cols] != "#" and t not in taken:
                        taken.remove(p)
                        taken.add(t)
                        newpos.append(t)
                    else:
                        newpos.append(p)
                    i += 1
                newpos.sort()
                new = tuple(newpos)
                if new not in steps or steps[new] > s + 1:
                    steps[new] = s + 1
                    e = 0
                    i = 0
                    while i < n:
                        if hdist[new[i]] > e:
                            e = hdist[new[i]]
                        i += 1
                    buckets[s + 1 + e].append(new)
                d += 1
        f += 1

    print("Region", r + 1, ": part 1 =", answer1, " part 2 =", answer2)
    total1 = total1 * answer1
    total2 = total2 * answer2
    r += 1

print("Part 1 answer:", total1)
print("Part 2 answer:", total2)