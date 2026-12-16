"""Outage status one-liner — make.fun bounty entry.

Writes the status line to /output/entry.txt and prints it.
"""

import os

LINE = "3 A.M. outage: production is down, your data is safe, and our engineers—now fully caffeinated—are bringing it back."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
