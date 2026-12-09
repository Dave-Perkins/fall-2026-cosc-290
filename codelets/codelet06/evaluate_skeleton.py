"""
Codelet 06: evaluating a polynomial by recursion.

A list of coefficients stands for a polynomial, with the constant term first:

    [2, 5, 3, 1, 4]   is   2 + 5x + 3x^2 + x^3 + 4x^4

In Lab 11 you evaluated a polynomial like this one by "sort, factor,
substitute".  Here you write that method as one recursive function,
evaluate_recursively(a, x), which returns A(x).

The tests are read from a file.  Each test gives a list, an x, and the value
that is expected; a blank line ends a test, and anything after a # is ignored:

    # the example from the lab
    a = 2 5 3 1 4
    x = 2
    value = 96

Usage:
    python3 evaluate.py              runs the tests in tests.txt
    python3 evaluate.py xyz.txt      runs the tests in another file (xyz.txt)

When your tests pass, run  python3 check.py  for the full set of checks.
"""

import argparse
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Some helper functions that you should not need to change:
# ---------------------------------------------------------------------------

def read_tests(path):
    """ The tests in the file, as a list of dictionaries with keys a, x and perhaps value. """
    tests, current = [], {}
    for number, raw in enumerate(Path(path).read_text().splitlines(), start=1):
        line = raw.split("#")[0].strip()
        if not line:
            if current:
                tests.append(current)
                current = {}
            continue
        key, equals, values = line.partition("=")
        key = key.strip().lower()
        if not equals or key not in ("a", "x", "value"):
            sys.exit(f"{path}, line {number}: expected a line like  a = 2 5 3 1 4  but found: {raw}")
        try:
            numbers = [int(v) for v in values.split()]
        except ValueError:
            sys.exit(f"{path}, line {number}: these are not all whole numbers: {values.strip()}")
        if key == "a":
            current[key] = numbers
        elif len(numbers) == 1:
            current[key] = numbers[0]
        else:
            sys.exit(f"{path}, line {number}: {key} must be one whole number, but found: {raw}")
    if current:
        tests.append(current)
    for test in tests:
        if not test.get("a") or "x" not in test:
            sys.exit(f"{path}: every test needs a line for a and a line for x")
    return tests

def show(xs):
    """ The numbers with spaces between them; a long list is cut short. """
    if len(xs) > 16:
        return " ".join(str(x) for x in xs[:12]) + f" ... ({len(xs)} numbers)"
    return " ".join(str(x) for x in xs)

# ---------------------------------------------------------------------------
# Your function to write:
# ---------------------------------------------------------------------------

def evaluate_recursively(a, x):
    """
    A(x), where a lists the coefficients of A with the constant term first.
    There is no mod: the answer is an ordinary whole number.

    Use "sort, factor, substitute":
      - sort the coefficients into those of the even powers, a[0::2], and
        those of the odd powers, a[1::2]
      - factor one x out of the odd powers, so that both groups are
        polynomials in x^2
      - substitute: evaluate each group at x * x, by calling
        evaluate_recursively again on the shorter list

    Then  A(x) = (the evens' value) + x * (the odds' value).

    A list with one number in it is a constant, which needs no recursion.
    Make sure that your function also works when len(a) is odd.

    Examples:
        evaluate_recursively([7], 5)              returns 7
        evaluate_recursively([3, 4], 2)           returns 11    (3 + 4*2)
        evaluate_recursively([2, 5, 3, 1, 4], 2)  returns 96
    """
    pass   # TODO

# ---------------------------------------------------------------------------
# Do not change anything below this line.
# ---------------------------------------------------------------------------

def run_test(number, test):
    """ Run one test from the file and print what happened. True if it passed. """
    a, x = test["a"], test["x"]
    print(f"Test {number}")
    print(f"  a = {show(a)}")
    print(f"  x = {x}")

    value = evaluate_recursively(list(a), x)
    if value is None:
        print("  evaluate_recursively returned None: it is not written yet, or a return is missing")
        return False
    print(f"  A(x) = {value}")
    if "value" not in test:
        print("  (no expected value in the file)")
        return True
    if value == test["value"]:
        print("  PASSED")
        return True
    print(f"  FAILED: expected {test['value']}")
    return False

def main():
    here = Path(__file__).parent
    parser = argparse.ArgumentParser(description="Evaluate a polynomial by recursion.")
    parser.add_argument("file", nargs="?", default=here / "tests.txt",
                        help="text file of tests (default: tests.txt)")
    args = parser.parse_args()

    tests = read_tests(args.file)
    passed = 0
    for number, test in enumerate(tests, start=1):
        if run_test(number, test):
            passed += 1
        print()
    print(f"{passed} of {len(tests)} tests passed")

main()
