"""The Miller-Rabin probabilistic primality test, built from
scratch: decides whether a number is prime by checking, for several
random "witnesses", a property that every prime number satisfies
but that most composite numbers fail - each witness that fails to
expose a composite number cuts the probability of a wrong answer
by at least a factor of 4, so a handful of witnesses makes the
test overwhelmingly reliable in practice, without ever actually
factoring anything."""

from __future__ import annotations

import random

__all__ = ["MillerRabinError", "is_probably_prime", "is_witness"]


class MillerRabinError(ValueError):
    pass


def _write_as_power_of_two_times_odd(n: int) -> tuple[int, int]:
    """Factors n - 1 as 2^r * d with d odd - the form Miller-Rabin
    needs, since its test examines the sequence of repeated
    squarings of a^d starting from a^d itself."""
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    return r, d


def is_witness(a: int, n: int) -> bool:
    """True if `a` is a "witness" that proves `n` is composite:
    every prime n satisfies a^d = 1 (mod n), or a^(2^i * d) = -1
    (mod n) for some i in [0, r), where n-1 = 2^r * d. If `a`
    satisfies neither, `n` cannot be prime - `a` has witnessed its
    compositeness. (A witness never exists for a true prime; a
    composite number can occasionally fool a specific `a`, which
    is why several different values of `a` are tried.)"""
    r, d = _write_as_power_of_two_times_odd(n)
    x = pow(a, d, n)

    if x == 1 or x == n - 1:
        return False

    for _ in range(r - 1):
        x = pow(x, 2, n)
        if x == n - 1:
            return False

    return True


def is_probably_prime(n: int, witness_count: int = 20, rng: random.Random | None = None) -> bool:
    """Tests whether `n` is prime, by first ruling out the small
    cases directly (n < 2 is never prime; 2 and 3 are prime; any
    other even number is composite) and then trying `witness_count`
    random bases in [2, n-2] - if any of them is a witness to n's
    compositeness, n is definitely composite; if none are, n is
    almost certainly prime (false positive probability at most
    4^-witness_count)."""
    if witness_count < 1:
        raise MillerRabinError("witness_count must be at least 1")

    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False

    rng = rng if rng is not None else random.Random()
    for _ in range(witness_count):
        a = rng.randint(2, n - 2)
        if is_witness(a, n):
            return False

    return True
