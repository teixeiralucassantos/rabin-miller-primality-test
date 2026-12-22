# rabin-miller-primality-test

The Miller-Rabin probabilistic primality test, built entirely from
scratch: decides whether a number is prime by checking, for several
random "witnesses", a property every prime satisfies but most
composites fail - without ever actually factoring anything.

## Decisions worth knowing

- **`n - 1` is written as `2^r * d` with `d` odd**, since the test
  examines the sequence `a^d, a^(2d), a^(4d), ..., a^((2^(r-1))d)
  mod n`: a true prime must either start that sequence at 1, or
  hit `n-1` at some point before the end. A base `a` for which
  neither happens is a "witness" that proves `n` composite.
- **A witness never exists for a true prime, but a composite number
  can fool some specific bases** - which is why several random
  bases are tried (20 by default): each one that fails to expose a
  composite number cuts the false-positive probability by at least
  a factor of 4, so 20 witnesses gives a false-positive probability
  of at most `4^-20`, utterly negligible in practice.
- **Carmichael numbers are the specific reason this test exists
  rather than a simpler Fermat test**: they satisfy Fermat's little
  theorem for *every* base coprime to them, fooling a plain Fermat
  primality test into calling them prime. Miller-Rabin's stronger
  squaring-sequence check still correctly identifies them as
  composite - verified directly against 16 known Carmichael numbers
  in the tests and demo.

## Usage

```python
from rabin_miller_primality_test import is_probably_prime

is_probably_prime(97)                  # True
is_probably_prime(100)                 # False
is_probably_prime(2**127 - 1)          # True (a Mersenne prime)
```

## Tests

`pytest` (6 tests) plus an end-to-end demo: checking a 39-digit
Mersenne prime and a large composite built from it (demonstrating
the practical motivation - trial division would be infeasible at
this size, while Miller-Rabin stays fast regardless of `n`'s
magnitude), all 16 commonly-cited Carmichael numbers up to 75361,
and 2000+ consecutive small numbers cross-checked against an
independent trial-division reference.

- `test_carmichael_numbers_are_correctly_identified_as_composite`
  is the most distinctive check here - it specifically targets the
  numbers designed to fool a weaker (Fermat) primality test.
- `test_many_values_match_trial_division` is the strongest general
  correctness check - confirming that with 20 witnesses, the
  test's theoretical false-positive probability never actually
  manifests across thousands of checks.

## Known limitations

- This is a probabilistic test: there is a (vanishingly small,
  bounded by `4^-witness_count`) theoretical chance of a false
  positive on a composite number; it is never wrong about a number
  it calls composite.
- `witness_count` trades confidence for speed; the default of 20
  is far more than needed for numbers in the ranges tested here,
  but is a reasonable default for cryptographic-scale numbers too.
