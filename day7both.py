# Advent of Code 2026 - Day 7: Lava Flows - Parts 1 and 2 (basic Python)
# Paste the whole puzzle input, then press Enter on a blank line.
#
# Idea: every instruction is an equation that must equal 0.
#   A is at x,y         ->  A - x = 0
#   Y is dx,dy from X   ->  Y - X - d = 0
#   Z is between X, Y   ->  2Z - X - Y = 0
# We solve them one at a time. For each new equation we plug in everything
# we have already solved, then solve it for one of its unknown locations.
# A finished answer is a location that ends up with only a number left.
#
# An expression is text like ";A:1.0;B:-0.5;#x:30.0;#y:-4.0;"
#   A:1.0   means 1.0 times location A
#   #x:30.0 means the number 30.0 added to the x coordinate
#   #y:-4.0 means the number -4.0 added to the y coordinate

print("Paste the puzzle input. Finish with a blank line.")

# loop and a half: read lines until the user enters a blank line
jobs = ""
while True:
    line = input()
    if line == "":
        break
    jobs = jobs + line + "|"

# After the instructions, ask for the two answers (lines starting with ?)
jobs = jobs + "?SHOVEL|?X|"

# solved holds one line for every location we solved:  "\nNAME@expression\n"
solved = "\n"

pos = 0
while pos < len(jobs):
    end = jobs.find("|", pos)
    line = jobs[pos:end]
    pos = end + 1

    # ---- turn the line into pending terms ----
    asking = False
    if line[0] == "?":
        asking = True
        target = line[1:]
        pending = target + ":1;"
    else:
        cut = line.find(" is ")
        name = line[:cut]
        rest = line[cut + 4:]
        if rest[:3] == "at ":
            comma = rest.find(",")
            pending = name + ":1;#x:" + str(-float(rest[3:comma])) + ";#y:" + str(-float(rest[comma + 1:])) + ";"
        elif rest[:8] == "between ":
            mid = rest.find(" and ")
            pending = name + ":2;" + rest[8:mid] + ":-1;" + rest[mid + 5:] + ":-1;"
        else:
            cut2 = rest.find(" from ")
            offset = rest[:cut2]
            origin = rest[cut2 + 6:]
            comma = offset.find(",")
            pending = name + ":1;" + origin + ":-1;#x:" + str(-float(offset[:comma])) + ";#y:" + str(-float(offset[comma + 1:])) + ";"

    # ---- add up the pending terms, plugging in solved locations ----
    e = ";"
    while pending != "":
        semi = pending.find(";")
        term = pending[:semi]
        pending = pending[semi + 1:]
        colon = term.find(":")
        var = term[:colon]
        coef = float(term[colon + 1:])

        spot = -1
        if var[0] != "#":
            spot = solved.find("\n" + var + "@")

        if spot != -1:
            # this location is already solved: swap it for its expression
            start = spot + len(var) + 2
            stop = solved.find("\n", start)
            body = solved[start:stop]
            q = 0
            while q < len(body):
                semi2 = body.find(";", q)
                term2 = body[q:semi2]
                colon2 = term2.find(":")
                pending = pending + term2[:colon2] + ":" + str(float(term2[colon2 + 1:]) * coef) + ";"
                q = semi2 + 1
        else:
            # not solved yet: add it to the running total e
            tag = ";" + var + ":"
            where = e.find(tag)
            total = coef
            if where != -1:
                s = where + len(tag)
                t = e.find(";", s)
                total = total + float(e[s:t])
                e = e[:where + 1] + e[t + 1:]
            if total > 0.000000001 or total < -0.000000001:
                e = e + var + ":" + str(total) + ";"

    if asking:
        # ---- report an answer ----
        # e should hold only #x and #y if the location was fully solved
        known = True
        answer_x = 0.0
        answer_y = 0.0
        q = 1
        while q < len(e):
            semi = e.find(";", q)
            term = e[q:semi]
            colon = term.find(":")
            if term[:2] == "#x":
                answer_x = float(term[colon + 1:])
            elif term[:2] == "#y":
                answer_y = float(term[colon + 1:])
            else:
                known = False
            q = semi + 1
        if target == "SHOVEL":
            label = "Part 1 - SHOVEL"
        else:
            label = "Part 2 - " + target
        if known:
            print(label + " is at " + str(round(answer_x)) + "," + str(round(answer_y)))
        else:
            print(label + " could not be worked out from the instructions")
    else:
        # ---- solve the equation for its last unknown location ----
        pivot = ""
        pcoef = 0.0
        q = 1
        while q < len(e):
            semi = e.find(";", q)
            term = e[q:semi]
            colon = term.find(":")
            if term[0] != "#":
                pivot = term[:colon]
                pcoef = float(term[colon + 1:])
            q = semi + 1

        if pivot != "":
            body = ""
            q = 1
            while q < len(e):
                semi = e.find(";", q)
                term = e[q:semi]
                colon = term.find(":")
                if term[:colon] != pivot:
                    body = body + term[:colon] + ":" + str(-float(term[colon + 1:]) / pcoef) + ";"
                q = semi + 1
            solved = solved + pivot + "@" + body + "\n"