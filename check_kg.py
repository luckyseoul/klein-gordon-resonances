"""Finite certificates for the unit-mass Klein-Gordon paper (Python 3.9+).

These examples use odd split primes, independently of Sections 3 and 4.
Lemmas 2.1 and 2.2 are the only frequency facts assumed. A surviving
minimal relation would remain inside a single group at each split.
"""
from math import gcd, isqrt
from collections import defaultdict


def check(statement, message):
    if not statement:
        raise ArithmeticError(message)


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def roots(n):
    """Small split primes p and elements of exact order n in F_p."""
    divisors = [n // d for d in range(2, n + 1) if not n % d and prime(d)]
    for j in range(1, 161):
        p = j * n + 1
        if not prime(p) or p == 2:
            continue
        for g in range(2, p):
            h = pow(g, j, p)
            if all(pow(h, a, p) != 1 for a in divisors):
                break
        else:
            raise ArithmeticError("no primitive root")
        check(pow(h, n, p) == 1, "order test")
        for a in range(1, n):
            if gcd(a, n) == 1:
                yield p, pow(h, a, p)


def certify(n, indices, witnesses):
    """Split by square class, dropping the period whenever possible."""
    if len(indices) <= 2:
        return  # Lemma 2.1, with the exceptional frequency removed globally
    d = gcd(n, *indices)
    n //= d
    indices = [k // d for k in indices]
    for p, z in roots(n):
        groups = defaultdict(list)
        for k in indices:
            a = (3 - pow(z, k, p) - pow(z, -k, p)) % p
            if a == 0:
                break
            groups[pow(a, (p - 1) // 2, p)].append(k)
        else:
            if len(groups) == 2:
                # Sending zeta_n to z reduces integral squares to squares.
                # A product across the two groups reduces to a nonsquare.
                witnesses.append((n, p, z))
                for part in groups.values():
                    certify(n, part, witnesses)
                return
    raise ArithmeticError(f"inconclusive for {n}, indices {indices}")


def main():
    periods = [8, 9, 10, 12, 15, 16, 20, 24, 27, 32, 45, 60, 64, 75,
               105, 120, 125, 128, 144, 192, 240, 251, 256, 512]
    for n in periods:
        labels = [k for k in range(n // 2 + 1) if 3 * k != n]
        witnesses = []
        certify(n, labels, witnesses)
        print(f"N={n:3d}  rational rank={len(labels):3d}  "
              f"splits={len(witnesses):3d}  largest prime={max((p for _, p, _ in witnesses),default=0)}")
    # Christov's literal index formulation, prior to sign identifications.
    t = (1, 3, 1, 3)
    check(sum(t) % 8 == 0 and t[:2] == t[2:], "resonance")
    check(all((-j) % 8 not in t for j in t), "no opposite pairs")
    print(f"PASS {len(periods)} periods and the N=8 tuple")


if __name__ == "__main__":
    main()
