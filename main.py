"""make.fun entry: The Funniest One-Line Excuse Your Elevator Gave for
Stopping Between Floors.

Writes exactly one line of English (<=160 chars), in the elevator's own
first-person voice, to /output/entry.txt. Stdlib only, deterministic.
"""
import os
import sys

LINE = (
    "Floor nine keeps sending me a man who sighs at my doors like I chose "
    "the traffic, so I parked between floors and let him sigh at the wall "
    "instead."
)


def main():
    if not (1 <= len(LINE) <= 160):
        print(f"line is {len(LINE)} chars, must be 1-160", file=sys.stderr)
        return 1
    if LINE != LINE.strip() or "\n" in LINE or "\r" in LINE:
        print("line must be a single clean line", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify what was written by reading it back.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        print("read-back mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
