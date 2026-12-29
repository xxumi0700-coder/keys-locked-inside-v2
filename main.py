"""Write the Keys bounty entry to /output/entry.txt.

The program stores the approved entry text in ENTRY and writes it
exactly as-is, UTF-8 encoded with no trailing newline, so the
output file matches the candidate sentence character for character.
"""

import os

ENTRY = "We're right here on the hall table, watching you in your towel beg the locksmith at 7:03—next time, take us out before you take out the trash: grounded."


def write_entry():
    """Create /output if needed and write ENTRY to entry.txt verbatim."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


def main():
    write_entry()


if __name__ == "__main__":
    main()
