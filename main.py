"""One-liner entry: the fridge grumbles at 2 AM.

Prints the line to stdout and, when MAKEFUN_OUTPUT_DIR is set,
writes the exact same line to entry.txt in that directory.
"""

import os

LINE = "That fish turned nine today; you sniffed me twice and blamed the yogurt."


def main():
    print(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
