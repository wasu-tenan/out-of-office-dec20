"""Write the out-of-office one-liner to the grader output folder.

One line, under the 200-character gate, built around a named
coworker, an exact time, and the reply every office worker fears.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = (
    "Out until Jan 5: Marlene from Payroll has my password, my chair, "
    "my parking spot, and orders to answer any 'quick question' "
    "after 4:47 p.m. "
    "with 'per my last email.'"
)


def output_path():
    """Return where the grader expects the entry text."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return os.path.join(override, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "output", "entry.txt")


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    target = output_path()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"wrote {target} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
