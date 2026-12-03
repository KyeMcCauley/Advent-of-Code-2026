with open("input.txt") as f:
    grid = f.read().split()

height = len(grid)
width = len(grid[0])


def is_tree(row, col):
    inside = 0 <= row < height and 0 <= col < width
    return inside and grid[row][col] == "#"


part1 = 0
part2 = 0

for row in range(height):
    for col in range(width):
        if not is_tree(row, col):
            continue

        # One side of the square goes "right" across and "down" down.
        for right in range(1, width):
            for down in range(0, height):
                # The next side is the same step turned 90 degrees.
                if (is_tree(row + down, col + right)
                        and is_tree(row + right, col - down)
                        and is_tree(row + down + right, col + right - down)):
                    part2 += 1
                    if down == 0:  # not rotated
                        part1 += 1

print("Part 1:", part1)
print("Part 2:", part2)