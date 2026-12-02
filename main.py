"""The Dinner Table Argument Line — entrypoint.

Writes the argument (one line) to the entry output file.
"""
import os

# The argument: one line, undefeated at the dinner table.
LINE = (
    "Instant noodles with an egg is a balanced meal, and I will not be taking "
    "questions from people who pay $18 for avocado toast."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
