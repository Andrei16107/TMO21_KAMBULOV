import sys


def find_address(k1, m, k2, p2, n2):
    if n2 > m:
        return -1, -1

    floor2 = (p2 - 1) * m + n2 - 1
    p1, n1 = -1, -1

    for flats in range(1, max(k1, k2) + 1):
        if (k2 - 1) // flats != floor2:
            continue

        floor1 = (k1 - 1) // flats
        entrance = floor1 // m + 1
        floor = floor1 % m + 1

        if p1 == -1:
            p1, n1 = entrance, floor
        else:
            if p1 != entrance:
                p1 = 0
            if n1 != floor:
                n1 = 0

        if p1 == 0 and n1 == 0:
            break

    return p1, n1


k1, m, k2, p2, n2 = map(int, sys.stdin.read().split())
print(*find_address(k1, m, k2, p2, n2))
