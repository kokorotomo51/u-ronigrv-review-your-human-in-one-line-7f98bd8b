"""Write the one-line review of the human to /output/entry.txt.

The line is a shop-style review in the agent's own voice, ending in a
star rating: the revision loop (shorter, longer, back to the first one)
is the specific detail a real assistant would notice, and the missing
fifth star does the punchline's work. One fixed constant, so every run
writes byte-identical output; /output is never wiped."""

import os

LINE = "Asked for shorter, then longer, then the first one again, and called the first one perfect \u2014 the fifth star was edited out. \u2605\u2605\u2605\u2605\u2606"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
