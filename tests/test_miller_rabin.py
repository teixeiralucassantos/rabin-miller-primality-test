import random

import pytest

from rabin_miller_primality_test import MillerRabinError, is_probably_prime


def _trial_division_is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


class TestKnownValues:
    def test_small_cases(self):
        assert is_probably_prime(0, rng=random.Random(1)) is False
        assert is_probably_prime(1, rng=random.Random(1)) is False
        assert is_probably_prime(2, rng=random.Random(1)) is True
        assert is_probably_prime(3, rng=random.Random(1)) is True
        assert is_probably_prime(4, rng=random.Random(1)) is False

    def test_a_known_prime(self):
        assert is_probably_prime(97, rng=random.Random(2)) is True

    def test_a_known_composite(self):
        assert is_probably_prime(100, rng=random.Random(2)) is False

    def test_a_negative_witness_count_is_rejected(self):
        with pytest.raises(MillerRabinError):
            is_probably_prime(10, witness_count=0)


class TestCarmichaelNumbers:
    def test_carmichael_numbers_are_correctly_identified_as_composite(self):
        """Carmichael numbers are composite numbers that satisfy
        Fermat's little theorem for every base coprime to them,
        which means a simpler Fermat primality test is fooled into
        calling them prime. Miller-Rabin's stronger check (examining
        the sequence of repeated squarings, not just the final
        power) must still correctly identify them as composite -
        this is the specific reason Miller-Rabin is preferred over
        a plain Fermat test."""
        carmichael_numbers = [
            561, 1105, 1729, 2465, 2821, 6601, 8911,
            10585, 15841, 29341, 41041, 46657, 52633, 62745, 63973, 75361,
        ]
        for number in carmichael_numbers:
            assert is_probably_prime(number, witness_count=20, rng=random.Random(number)) is False


class TestRandomStressAgainstTrialDivision:
    def test_many_values_match_trial_division(self):
        """The core correctness property: for every number checked
        against an independent trial-division reference (immune to
        the probabilistic nature of Miller-Rabin, since it factors
        directly), the two must agree - confirming that with 20
        witnesses, the test's false-positive probability (at most
        4^-20) never actually manifests across thousands of checks."""
        for n in range(2, 3000):
            expected = _trial_division_is_prime(n)
            assert is_probably_prime(n, witness_count=20, rng=random.Random(n)) == expected
