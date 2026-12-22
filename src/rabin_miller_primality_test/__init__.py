"""Miller-Rabin probabilistic primality test, built from scratch."""

from .miller_rabin import MillerRabinError, is_probably_prime, is_witness

__version__ = "0.1.0"

__all__ = ["MillerRabinError", "is_probably_prime", "is_witness"]
