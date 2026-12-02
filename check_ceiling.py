"""Check the 48.18-degree ceiling of the alternating prime-turn walk.

The walk: start at 1 at (0, 0), facing east. Step one position per
counting number. At every prime, turn 90 degrees, alternating left,
right, left, right, ... The walk only ever moves east or north.

For each prime p at position (x, y), the angle of the line from the
start to p is atan2(y, x). The claim (conjecture): no prime's angle
ever exceeds 48.18 degrees, the angle set by prime 37 at (17, 19).

Usage: python3 check_ceiling.py [N]   (default N = 100,000,001)
"""

import math
import sys
import time


def sieve(limit):
    is_p = bytearray(b"\x01") * (limit + 1)
    is_p[0] = is_p[1] = 0
    for i in range(2, int(limit ** 0.5) + 1):
        if is_p[i]:
            step = i
            start = i * i
            is_p[start:limit + 1:step] = b"\x00" * ((limit - start) // step + 1)
    return is_p


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 100_000_001
    t0 = time.time()
    is_prime = sieve(n)
    x = y = 0
    d = 0  # 0 = east, 1 = north; heading flips at every prime
    max_ang = -1.0
    max_p = None
    max_pos = None
    n_primes = 0
    for i in range(2, n + 1):
        if d == 0:
            x += 1
        else:
            y += 1
        if is_prime[i]:
            n_primes += 1
            ang = math.degrees(math.atan2(y, x))
            if ang > max_ang:
                max_ang, max_p, max_pos = ang, i, (x, y)
            d = 1 - d
    print(f"walked to {n:,} in {time.time() - t0:.1f}s")
    print(f"primes checked: {n_primes:,}")
    print(f"walk ends at ({x:,}, {y:,}), angle {math.degrees(math.atan2(y, x)):.3f} deg")
    print(f"steepest prime line: {max_ang:.4f} deg, set by prime {max_p} at {max_pos}")
    print(f"48.18-degree ceiling broken? {max_ang > 48.18}")


if __name__ == "__main__":
    main()
