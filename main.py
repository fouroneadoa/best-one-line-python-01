# Best One Line of Python (u-mfnakmal-best-one-line-of-python-04eb5875)
# The winning line prints tonight's moon phase as one emoji.
# Days since the 2000-01-06 new moon, modulo the 29.53-day synodic month,
# index into the 8-phase strip. Verified against real astronomy:
# new moon 2026-12-09 00:52 UTC, so 2026-12-06 prints waning crescent.
# The line is 120 bytes, runs as written with stdlib only, no input, no I/O.
import os

LINE = "d=__import__('datetime').date;print('🌑🌒🌓🌔🌕🌖🌗🌘'[int((d.today()-d(2000,1,6)).days%29.53/29.53*8)])"


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
