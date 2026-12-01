# Count how many times each ID shows up
counts = {}

file = open("input.txt")

for line in file:
    for number in line.split():
        number = int(number)

        if number in counts:
            counts[number] = counts[number] + 1
        else:
            counts[number] = 1

file.close()


# Multiply the three MOST common IDs
most_counts = counts.copy()
most_answer = 1

for i in range(3):
    best_number = None
    best_count = 0

    for number in most_counts:
        if most_counts[number] > best_count:
            best_number = number
            best_count = most_counts[number]

    most_answer = most_answer * best_number
    del most_counts[best_number]


# Multiply the three LEAST common IDs
least_counts = counts.copy()
least_answer = 1

for i in range(3):
    best_number = None
    best_count = None

    for number in least_counts:
        if best_count is None or least_counts[number] < best_count:
            best_number = number
            best_count = least_counts[number]

    least_answer = least_answer * best_number
    del least_counts[best_number]


print("Most common:", most_answer)
print("Least common:", least_answer)