colors = "roygbv"


def distance(current, target):
    d = (target - current) % 6
    if d == 0:
        d = 6
    return d


def part1(program):
    current = 0
    total = 0
    for letter in program:
        target = colors.index(letter)
        total = total + distance(current, target)
        current = target
    return total


def part2(program):
    # count how many of each color we have left
    counts = [0, 0, 0, 0, 0, 0]
    for letter in program:
        counts[colors.index(letter)] += 1

    current = 0
    total = 0
    for step in range(len(program)):
        best_distance = 0
        best_target = 0
        for target in range(6):
            if counts[target] > 0:
                d = distance(current, target)
                if d > best_distance:
                    best_distance = d
                    best_target = target
        counts[best_target] -= 1
        total = total + best_distance
        current = best_target
    return total


# quick checks against the puzzle examples
assert part1("obbvb") == 16
assert part1("roygbv") == 11
assert part1("vbgyor") == 30
assert part1("vvvvvv") == 35
assert part2("rybryb") == 32
assert part2("vrvbvg") == 33
assert part2("groovyyoyo") == 55
assert part2("roygbvroygbvroygbv") == 103

text = open("input.txt").read()
program = ""
for ch in text:
    if ch in colors:
        program = program + ch

print("Part 1:", part1(program))
print("Part 2:", part2(program))