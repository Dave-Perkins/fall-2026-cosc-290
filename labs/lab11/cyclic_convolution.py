"""
Cyclic convolution of two lists, straight from the definition.

The input file holds two lists, one per line, with spaces between the numbers:

    3 5 6
    6 3 2 4

Usage:
    python3 cyclic_convolution.py                  reads lists.txt, picks n
    python3 cyclic_convolution.py other.txt        reads another file
    python3 cyclic_convolution.py lists.txt -n 4   uses length n = 4

Both lists are padded with zeros to length n, and then

    c[m] = sum over j of a[j] * b[(m - j) mod n]      for m = 0 .. n - 1

If -n is not given, n is the smallest power of two that is at least
len(a) + len(b).  That is long enough that nothing wraps around, so the
answer is the ordinary convolution followed by zeros.
"""

import argparse
import sys
from pathlib import Path


def read_lists(path):
    """ The two lists in the file, as lists of ints. Blank lines are skipped. """
    lines = [line.split() for line in Path(path).read_text().splitlines()]
    lists = [[int(x) for x in line] for line in lines if line]
    if len(lists) != 2:
        sys.exit(f"{path}: expected 2 lists, one per line, but found {len(lists)}")
    return lists


def default_length(a, b):
    """ The smallest power of two that is at least len(a) + len(b). """
    n = 1
    while n < len(a) + len(b):
        n *= 2
    return n


def pad(xs, n):
    """ xs followed by enough zeros to make it n long. """
    return xs + [0] * (n - len(xs))


def cyclic_convolution(a, b, n):
    """
    The cyclic convolution of a and b, both of length n, as a list of length n:

        c[m] = sum over j of a[j] * b[(m - j) mod n]      for m = 0 .. n - 1
    """
    pass


def show(xs):
    return " ".join(str(x) for x in xs)


def main():
    here = Path(__file__).parent
    parser = argparse.ArgumentParser(description="Cyclic convolution of two lists.")
    parser.add_argument("file", nargs="?", default=here / "lists.txt",
                        help="text file with one list per line (default: lists.txt)")
    parser.add_argument("-n", type=int, help="length of the cyclic convolution")
    args = parser.parse_args()

    a, b = read_lists(args.file)
    n = args.n if args.n is not None else default_length(a, b)
    if n < max(len(a), len(b)):
        sys.exit(f"n = {n} is too short: the lists have {len(a)} and {len(b)} entries")

    a, b = pad(a, n), pad(b, n)
    c = cyclic_convolution(a, b, n)

    print(f"n = {n}")
    print(f"a = {show(a)}")
    print(f"b = {show(b)}")
    if c is None:
        print("c = (cyclic_convolution is not written yet)")
    else:
        print(f"c = {show(c)}")

main()
