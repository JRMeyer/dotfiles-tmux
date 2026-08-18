#!/usr/bin/env python3
"""FizzBuzz: count from 1 upward, swapping in words for some numbers.

Rules:
  - multiples of 3        -> "Fizz"
  - multiples of 5        -> "Buzz"
  - multiples of 3 and 5  -> "FizzBuzz"
  - everything else       -> the number itself

Run it directly to print 1..100, or pass a limit:

    python fizzbuzz.py 20
"""

# Each rule is a (divisor, word) pair. Keeping them in a list instead of a
# chain of if/elif branches means a new rule (7 -> "Bazz") is one line away.
# Order matters: the words are joined in the order they appear here.
RULES = [
    (3, "Fizz"),
    (5, "Buzz"),
]

# How far to count when the script is run without an argument.
DEFAULT_LIMIT = 100


def fizzbuzz(n):
    """Return the FizzBuzz string for a single number.

    Matching words are concatenated, so 15 satisfies both the 3 rule and
    the 5 rule and yields "FizzBuzz" with no special case of its own.
    """
    word = "".join(word for divisor, word in RULES if n % divisor == 0)
    # An empty string means no rule matched, so fall back to the number.
    return word or str(n)


def main(limit=DEFAULT_LIMIT):
    """Print one FizzBuzz line for every number from 1 through `limit`."""
    # range() stops one short of its end value, hence the + 1.
    for n in range(1, limit + 1):
        print(fizzbuzz(n))


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        # A limit was supplied on the command line; it has to be a number.
        try:
            count = int(sys.argv[1])
        except ValueError:
            sys.exit(f"error: expected an integer limit, got {sys.argv[1]!r}")
        if count < 1:
            sys.exit("error: the limit must be at least 1")
    else:
        # No argument given, so fall back to the classic 1..100 run.
        count = DEFAULT_LIMIT

    main(count)
