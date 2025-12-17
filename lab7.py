import sys
import math

def brute_force(g: int, h: int, q: int) -> int:
    x = 0
    res = 1

    while res != h:
        res *= g
        res %= q
        x += 1
    return x

def baby_step_giant_step(alpha: int, beta: int, n: int) -> int:
    m = math.ceil(math.sqrt(n))

    aj = {}
    for j in range(m):
        aj[pow(alpha, j, n)] = j

    a_m = pow(alpha, -m, n)
    gamma = beta
    for i in range(m):
        if gamma in aj:
            return i * m + aj[gamma]
        gamma *= a_m
        gamma %= n

    raise Exception("No solution")

def main():
    g, h, q = [int(i) for i in input().split()]
    print(f"{g} ** X mod {q} = {h}", file=sys.stderr, flush=True)

    x = baby_step_giant_step(g, h, q)

    print(x)

main()