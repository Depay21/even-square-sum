"""Sum the squares of the even integers in one line of numbers.

Grading contract (see the make.fun kit's RULES.txt):
  * The grader does NOT use stdin/stdout. It places the test line in a
    single file ``<id>.in`` inside the input directory and reads the
    answer from ``<id>.out`` inside the output directory.
  * Under --driver process / a container those directories are given by
    the MAKEFUN_INPUT_DIR and MAKEFUN_OUTPUT_DIR environment variables
    (a container sets them to /input and /output). Fall back to
    /input and /output when the variables are unset. Never open
    /input or /output directly: on the process driver that scores 0.
  * Run as ``python3 -P -s main.py`` (Python 3.13, standard library
    only, no network). The program is main.py at the repository root.

Input: exactly one line of space-separated decimal integers (optional
minus sign, no plus sign, no leading zeros; -0 never appears). The
line holds 1 to 500,000 integers of at most 1,000 digits each.

Output: the sum of the squares of the even integers, as one decimal
integer followed by a line feed. Negative evens count (e.g. -2 adds 4);
0 adds 0; with no even integer the answer is 0. Python's exact
integers are used throughout: no floating point, no fixed width.
"""

import os


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    # Pick the first input file in sorted order, so the choice is
    # deterministic instead of depending on os.listdir order.
    in_names = sorted(n for n in os.listdir(input_dir) if n.endswith(".in"))
    if not in_names:
        in_names = sorted(os.listdir(input_dir))
    in_name = in_names[0]
    case_id = in_name[:-3] if in_name.endswith(".in") else in_name

    with open(os.path.join(input_dir, in_name), "r", encoding="utf-8") as f:
        line = f.read()

    # A decimal integer is even exactly when its units digit is even, so
    # test the last character and only parse the even tokens: odd tokens
    # (about half the line) never become big ints. Valid for the stated
    # input format (plain decimal, optional minus, no leading zeros).
    total = sum(
        int(token) ** 2 for token in line.split() if token[-1] in "02468"
    )

    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, case_id + ".out"), "w", encoding="utf-8") as f:
        f.write(str(total) + "\n")


if __name__ == "__main__":
    main()
