"""The Printer Finally Answers — a make.fun one-line entry.

Run it with:

    MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py

It writes the entry line to entry.txt inside the output directory.
"""

import os

LINE = "Error 0x00000000: I am not broken. You printed 12,847 pages, thumped me 212 times, and refilled my paper exactly zero times. The jam is in tray 2. Fix it yourself."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/tmp/out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
