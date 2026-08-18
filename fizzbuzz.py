#!/usr/bin/env python3
"""FizzBuzz: print the numbers 1..N, with multiples of 3 and 5 replaced.

Rules:
  - multiples of 3        -> "Fizz"
  - multiples of 5        -> "Buzz"
  - multiples of 3 and 5  -> "FizzBuzz"
  - everything else       -> the number itself
"""

import sys

# The rule table: each entry pairs a divisor with the word it contributes.
# Keeping the rules as data (instead of a chain of if/elif) means adding a
# new rule -- say (7, "Bazz") -- is a one-line change with no new branches.
RULES = (
    (3, "Fizz"),
    (5, "Buzz"),
)

# Upper bound used when the caller does not pass one on the command line.
DEFAULT_LIMIT = 100


def fizzbuzz(n):
    """Return the FizzBuzz string for a single integer `n`.

    Words from every matching rule are concatenated in table order, so a
    number divisible by both 3 and 5 yields "Fizz" + "Buzz" == "FizzBuzz".
    """
    word = "".join(w for d, w in RULES if n % d == 0)
    # An empty string means no rule matched, so fall back to the number.
    return word or str(n)


def parse_limit(argv):
    """Pull the upper bound out of `argv`, falling back to DEFAULT_LIMIT."""
    if not argv:
        return DEFAULT_LIMIT

    try:
        limit = int(argv[0])
    except ValueError:
        raise SystemExit(f"not an integer: {argv[0]!r}")

    # A non-positive bound would print nothing, almost certainly a typo.
    if limit < 1:
        raise SystemExit(f"limit must be >= 1, got {limit}")

    return limit


def main(argv):
    """Print one FizzBuzz line per number from 1 through the requested limit."""
    for n in range(1, parse_limit(argv) + 1):
        print(fizzbuzz(n))


if __name__ == "__main__":
    main(sys.argv[1:])
