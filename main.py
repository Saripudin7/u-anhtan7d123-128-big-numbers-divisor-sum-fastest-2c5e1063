# SPDX-License-Identifier: MIT
"""Sum of all positive divisors sigma(X) for up to 128 integers < 2^62.

Trial division by the primes below 1000, a deterministic Miller-Rabin
test for numbers below 2^64, and Pollard's rho with Brent's cycle
search (retrying with the next polynomial constant whenever a cycle
closes without exposing a factor).  Sigma is then the product over
prime powers p^e of (1 + p + ... + p^e), in exact integer arithmetic.
"""
import os
from math import gcd, isqrt

# Primes below 1000, sieved once at start-up.
_sieve = bytearray(b"\x01") * 1000
for _i in range(2, 32):
    if _sieve[_i]:
        _sieve[_i * _i :: _i] = b"\x00" * len(_sieve[_i * _i :: _i])
SMALL = [i for i in range(2, 1000) if _sieve[i]]


def is_prime(n):
    """Deterministic Miller-Rabin: bases 2, 7, 61 decide n < 2^32, and
    Sinclair's seven bases decide every n < 2^64 (our n < 2^62)."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    bases = (2, 7, 61) if n < 4294967296 else (
        2, 325, 9375, 28178, 450775, 9780504, 1795265022)
    for a in bases:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    """One nontrivial factor of composite n, via Brent's Pollard rho."""
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    c = 1
    while True:
        y, r, q, g = 2, 1, 1, 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(256 if r - k > 256 else r - k):
                    y = (y * y + c) % n
                    q = q * (x - y) % n  # sign is irrelevant to the gcd
                g = gcd(q, n)
                k += 256
            r *= 2
        if g == n:  # backtrack one step at a time to isolate the factor
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1  # this polynomial closed without a factor: try the next


def factor(n, out):
    """Add the prime factorisation of n into dict out (prime -> exponent)."""
    if n == 1:
        return
    if n < 1000000:
        # No prime factor below 1000 remains (trial division saw to that,
        # and rho/square splits preserve it), so n cannot be composite:
        # two such factors would already multiply past 1009^2 > 10^6.
        out[n] = out.get(n, 0) + 1
        return
    r = isqrt(n)
    if r * r == n:  # perfect square: factor the root twice, no rho needed
        factor(r, out)
        factor(r, out)
        return
    if is_prime(n):
        out[n] = out.get(n, 0) + 1
        return
    d = rho(n)
    factor(d, out)
    factor(n // d, out)


def sigma(x):
    fac = {}
    n = x
    for p in SMALL:
        if p * p > n:
            break
        while n % p == 0:
            fac[p] = fac.get(p, 0) + 1
            n //= p
        if n == 1:
            break
    if n > 1:
        factor(n, fac)
    total = 1
    for p, e in fac.items():
        term, power = 1, 1
        for _ in range(e):
            power *= p
            term += power
        total *= term
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    with open(os.path.join(in_dir, name)) as fh:
        nums = [int(t) for t in fh.read().split()]
    cache = {}
    answers = []
    for x in nums[1 : 1 + nums[0]]:  # the same X may repeat: answer once
        if x not in cache:
            cache[x] = str(sigma(x))
        answers.append(cache[x])
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
