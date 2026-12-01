"""The Dinner Table Argument Line -- entry 1.

Writes a single unpopular food opinion, one sentence, to /output/entry.txt.
"""

import os

LINE = "A well-done steak with a hard char beats a flabby medium-rare ribeye, and a steakhouse that refuses to cook it should lose your tip."
# Gate: entry.txt must be 1-180 chars, a single sentence; this line is 132 chars.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
