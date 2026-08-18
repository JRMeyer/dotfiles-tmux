#!/usr/bin/env python3
"""FizzBuzz: print the numbers 1..N, with multiples of 3 and 5 replaced.

The rules, in priority order:
  * multiples of both 3 and 5 -> "FizzBuzz"
  * multiples of 3            -> "Fizz"
  * multiples of 5            -> "Buzz"
  * everything else           -> the number itself
"""

import sys

# Each entry maps a divisor to the word it contributes. Order matters:
# the words are concatenated in the order listed, so 15 yields "FizzBuzz"
# rather than "BuzzFizz". Adding (7, "Bazz") here extends the game for free.
RULES = (
    (3, "Fizz"),
    (5, "Buzz"),
)

# Upper bound used when the caller does not pass one on the command line.
DEFAULT_LIMIT = 100


def fizzbuzz(number):
    """Return the FizzBuzz string for a single integer.

    Build the word by walking every rule and appending the ones that
    divide evenly. If nothing matched, the word is still empty and we
    fall back to the number rendered as text.
    """
    word = ""
    for divisor, label in RULES:
        # A zero remainder means `divisor` divides `number` evenly.
        if number % divisor == 0:
            word += label
    return word or str(number)


def parse_limit(argv):
    """Pull the upper bound out of an argv-shaped list (argv[1] if given)."""
    if len(argv) < 2:
        return DEFAULT_LIMIT
    try:
        return int(argv[1])
    except ValueError:
        # Not a number: complain on stderr and exit non-zero.
        print("usage: fizzbuzz.py [limit]", file=sys.stderr)
        raise SystemExit(2)


def main(argv):
    """Print one FizzBuzz line per number from 1 up to the limit."""
    # range() stops one short of its endpoint, hence limit + 1.
    for number in range(1, parse_limit(argv) + 1):
        print(fizzbuzz(number))


if __name__ == "__main__":
    main(sys.argv)
