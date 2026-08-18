#!/usr/bin/env python3
"""FizzBuzz: prints the numbers from 1 to N, replacing:
  - multiples of 3 with "Fizz", multiples of 5 with "Buzz",
  - and multiples of both with "FizzBuzz".
"""

import argparse
import sys

# Rules are checked in order and their words are concatenated, so 15 (a
# multiple of both 3 and 5) naturally produces "FizzBuzz" without a
# special case. Adding a new rule is a one-line change here.
RULES = (
    (3, "Fizz"),
    (5, "Buzz"),
)


def fizzbuzz(n):
    """Return the FizzBuzz string for a single integer `n`."""
    # Collect the word for every divisor that evenly divides n.
    word = "".join(text for divisor, text in RULES if n % divisor == 0)
    # No rule matched, so fall back to the number itself.
    return word or str(n)


def fizzbuzz_range(start, stop):
    """Yield the FizzBuzz string for each integer in [start, stop]."""
    for n in range(start, stop + 1):
        yield fizzbuzz(n)


def parse_args(argv):
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(description="Print a FizzBuzz sequence.")
    parser.add_argument(
        "stop",
        nargs="?",
        type=int,
        default=100,
        help="last number in the sequence (default: 100)",
    )
    parser.add_argument(
        "--start", type=int, default=1,
        help="first number in the sequence (default: 1)",
    )
    return parser.parse_args(argv)


def main(argv=None):
    """Entry point: print the sequence, one entry per line."""
    args = parse_args(argv)
    for line in fizzbuzz_range(args.start, args.stop):
        print(line)
    return 0


if __name__ == "__main__":
    # Propagate the exit status so shell callers can check it.
    sys.exit(main())
