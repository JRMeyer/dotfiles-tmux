#!/usr/bin/env python3
"""FizzBuzz: print the numbers 1..N, substituting words for multiples.

Rules:
    - multiples of 3        -> "Fizz"
    - multiples of 5        -> "Buzz"
    - multiples of 3 and 5  -> "FizzBuzz"
    - everything else       -> the number itself
"""

import sys

# Each rule is a (divisor, word) pair. Order matters: matching words are
# concatenated in the order listed, which is what makes 15 come out as
# "Fizz" + "Buzz" rather than needing its own special case.
RULES = (
    (3, "Fizz"),
    (5, "Buzz"),
)

# Upper bound used when the caller does not pass one on the command line.
DEFAULT_LIMIT = 100


def fizzbuzz(n):
    """Return the FizzBuzz string for a single integer `n`.

    Building the answer from RULES keeps the function open to extension:
    adding (7, "Bazz") to RULES needs no change here.
    """
    word = "".join(w for divisor, w in RULES if n % divisor == 0)
    # An empty string means no rule matched, so fall back to the number.
    return word or str(n)


def parse_limit(argv):
    """Read the upper bound from `argv`, falling back to DEFAULT_LIMIT."""
    if len(argv) < 2:
        return DEFAULT_LIMIT
    try:
        limit = int(argv[1])
    except ValueError:
        raise SystemExit(f"not an integer: {argv[1]!r}")
    if limit < 1:
        raise SystemExit(f"limit must be >= 1, got {limit}")
    return limit


def main(argv):
    """Print one FizzBuzz line per number from 1 up to the limit."""
    limit = parse_limit(argv)
    for n in range(1, limit + 1):
        print(fizzbuzz(n))
    return 0


# Only run when executed directly, so the module stays importable (and
# therefore testable) from other code.
if __name__ == "__main__":
    sys.exit(main(sys.argv))
