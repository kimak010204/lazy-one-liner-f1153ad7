"""Lazy one-liner entry for make.fun: The Funniest Lazy One-Liner.

The program writes a single joke about being lazy to entry.txt.
The line was picked by a two-way mock-judge tournament over eight
original candidates and beat the runner-up 2/2 in both orders.
"""

import os

LINE = "I bought a self-cleaning oven because even the oven was tired of watching me not clean it."


def main():
    # Gate: one line, 1-200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
