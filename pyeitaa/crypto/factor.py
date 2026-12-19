"""Pollard-Brent factorization of the 64 bit pq sent during the key exchange."""
import math
import random


def factorize(pq):
    if pq % 2 == 0:
        return 2, pq // 2
    y, c, m = random.randint(1, pq - 1), random.randint(1, pq - 1), random.randint(1, pq - 1)
    g = r = q = 1
    x = ys = 0
    while g == 1:
        x = y
        for _ in range(r):
            y = (pow(y, 2, pq) + c) % pq
        k = 0
        while k < r and g == 1:
            ys = y
            for _ in range(min(m, r - k)):
                y = (pow(y, 2, pq) + c) % pq
                q = q * abs(x - y) % pq
            g = math.gcd(q, pq)
            k += m
        r *= 2
    if g == pq:
        while True:
            ys = (pow(ys, 2, pq) + c) % pq
            g = math.gcd(abs(x - ys), pq)
            if g > 1:
                break
    p, q = sorted((g, pq // g))
    return p, q
