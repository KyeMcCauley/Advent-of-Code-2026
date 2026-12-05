# Advent of Code 2026, Day 5: Rhythmic Factory
BUTTONS = "1->9 oct *9 3 0->9 bksp /2 *8 7".split()
EXAMPLE = "9 *9 /2 1->9 oct bksp".split()


def press(v, b):
    if b == "oct":
        return int(format(v, "o"))
    if b == "bksp":
        return v // 10
    if "->" in b:
        old, new = b.split("->")
        return int(str(v).replace(old, new))
    if b[0] == "*":
        return v * int(b[1:])
    if b[0] == "/":
        return v // int(b[1:])
    return int(str(v) + b)  # int() drops a leading 0


def part1(buttons):
    seen = current = {0}
    for _ in range(3):
        current = {press(v, b) for v in current for b in buttons}
        seen = seen | current
    return sum(seen)


def part2(buttons):
    seen = {0}
    todo = [0]
    while todo:
        v = todo.pop()
        for b in buttons:
            n = press(v, b)
            # over four digits: the button does nothing
            if n <= 9999 and n not in seen:
                seen.add(n)
                todo.append(n)
    return sum(seen)


assert part1(EXAMPLE) == 4268
assert part2(EXAMPLE) == 35332647
print("Part 1:", part1(BUTTONS))
print("Part 2:", part2(BUTTONS))