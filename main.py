"""make.fun entry: The Funniest One-Line Excuse for Being Late.

Writes one late excuse to /output/entry.txt (UTF-8, gate accepts 1-200 chars).
"""

import os
import sys

LINE = "Sorry I'm late — the GPS found a shortcut that turned out to be a hill, a goat, and a U-turn."


def main() -> int:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars; gate wants 1-200"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)
    print(f"wrote {len(LINE)} characters to /output/entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
