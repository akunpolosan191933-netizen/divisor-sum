#!/usr/bin/env python3
import sys
import os
import math
import random

# Deterministic seed for reproducibility
random.seed(0xC0FFEE)

# Miller-Rabin deterministic bases for n < 2^64
MR_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)

# Small primes for trial division (all primes < 1000)
SMALL_PRIMES = (
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71,
    73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151,
    157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223, 227, 229, 233,
    239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293, 307, 311, 313, 317,
    331, 337, 347, 349, 353, 359, 367, 373, 379, 383, 389, 397, 401, 409, 419,
    421, 431, 433, 439, 443, 449, 457, 461, 463, 467, 479, 487, 491, 499, 503,
    509, 521, 523, 541, 547, 557, 563, 569, 571, 577, 587, 593, 599, 601, 607,
    613, 617, 619, 631, 641, 643, 647, 653, 659, 661, 673, 677, 683, 691, 701,
    709, 719, 727, 733, 739, 743, 751, 757, 761, 769, 773, 787, 797, 809, 811,
    821, 823, 827, 829, 839, 853, 857, 859, 863, 877, 881, 883, 887, 907, 911,
    919, 929, 937, 941, 947, 953, 967, 971, 977, 983, 991, 997
)

def is_probable_prime(n: int) -> bool:
    """Miller-Rabin primality test, deterministic for n < 2^64."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    # Write n-1 = d * 2^s
    d = n - 1
    s = 0
    while d & 1 == 0:
        d >>= 1
        s += 1
    for a in MR_BASES:
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True

def pollard_brent(n: int) -> int:
    """Pollard-Brent factorization, returns a non-trivial factor of n."""
    if n % 2 == 0:
        return 2
    # Try different constants to avoid cycles
    for c in (1, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        y = random.randrange(2, n - 1)
        r = 1
        q = 1
        while True:
            x = y
            # y = f^(r)(x)
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r:
                ys = y
                limit = min(128, r - k)
                for _ in range(limit):
                    y = (y * y + c) % n
                    q = (q * abs(x - y)) % n
                g = math.gcd(q, n)
                if g > 1:
                    if g == n:
                        # Retry with backtracking
                        while True:
                            ys = (ys * ys + c) % n
                            g = math.gcd(abs(x - ys), n)
                            if g > 1:
                                break
                    if g != n:
                        return g
                    break
                k += limit
            r <<= 1
    # Fallback (should not reach here for valid inputs)
    return n

def factor(n: int, factors: dict):
    """Factor n into prime factors, accumulating into factors dict."""
    # Trial division by small primes
    for p in SMALL_PRIMES:
        if p * p > n:
            break
        while n % p == 0:
            factors[p] = factors.get(p, 0) + 1
            n //= p
    if n == 1:
        return
    if is_probable_prime(n):
        factors[n] = factors.get(n, 0) + 1
        return
    # Pollard-Brent for remaining composite
    d = pollard_brent(n)
    factor(d, factors)
    factor(n // d, factors)

def sigma_from_factors(factors: dict) -> int:
    """Compute sigma(n) = product of (p^(e+1)-1)/(p-1) for prime powers."""
    result = 1
    for p, e in factors.items():
        # (p^(e+1) - 1) // (p - 1)
        result *= (pow(p, e + 1) - 1) // (p - 1)
    return result

def sigma(n: int, cache: dict) -> int:
    """Compute sum of divisors of n, using cache."""
    if n == 1:
        return 1
    if n in cache:
        return cache[n]
    factors = {}
    factor(n, factors)
    result = sigma_from_factors(factors)
    cache[n] = result
    return result

def main():
    input_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(output_dir, exist_ok=True)
    
    # Find the input file
    in_files = [f for f in os.listdir(input_dir) if f.endswith('.in')]
    if not in_files:
        return
    in_path = os.path.join(input_dir, in_files[0])
    out_path = os.path.join(output_dir, in_files[0].replace('.in', '.out'))
    
    with open(in_path, 'r') as f:
        data = f.read().strip().split()
    if not data:
        return
    n = int(data[0])
    xs = list(map(int, data[1:1+n]))
    
    cache = {}
    out_lines = [str(sigma(x, cache)) for x in xs]
    
    with open(out_path, 'w') as f:
        f.write('\n'.join(out_lines) + '\n')

if __name__ == '__main__':
    main()
