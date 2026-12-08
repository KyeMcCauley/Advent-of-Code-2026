seed = "vnjqwtdb"
start = 1683
length = 16
size = len(seed)

part = 1
while part <= 2:
    password = ""
    count = 0
    while count < length:
        # position in the long string (first letter is 0)
        p = start - 1 + count

        # trace the letter back until it lands in the seed
        while p >= size:
            # guess which step added this letter, then correct it
            n = int((2 * (p - size)) ** 0.5)
            while size + n * (n - 1) // 2 > p:
                n = n - 1
            while size + n * (n + 1) // 2 <= p:
                n = n + 1

            # how far into that step's copy it is
            k = p - (size + n * (n - 1) // 2)

            # copies are reversed, so count back from the end
            p = 2 * n - 2 - k

        password = password + seed[p]
        count = count + 1

    print("Part " + str(part) + ": " + password)
    start = start + 100000000000000
    part = part + 1