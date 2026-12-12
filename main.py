"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

Writes one line, at most 199 characters, to /output/entry.txt: a Yelp-style
review spoken by a single pack of instant noodles about the person who
keeps boiling it at 2 a.m. instead of going to bed.

Revision: "yesterday's unwashed mug" pins the scene to one concrete night
instead of a generic mug, and "your assignment's due at nine" keeps the
deadline that explains the 2 a.m. boiling. The two stars lead as the
verdict, the packet counts its own repeat visits, and the turn lands on
"receipt" — the noodle is evidence of postponed bedtimes, not a meal.
"""

import os
import stat
import sys

LINE = (
    "★★☆☆☆ Third packet this week, boiled at 2 a.m. in yesterday's "
    "unwashed mug while your assignment's due at nine — I'm not dinner, "
    "I'm the receipt for every bedtime you postponed."
)


def main() -> None:
    if not 1 <= len(LINE) <= 199:
        raise SystemExit(f"Line is {len(LINE)} characters, must be 1-199.")
    if not LINE.strip() or "\n" in LINE or "\r" in LINE:
        raise SystemExit("Line must be exactly one non-blank line.")
    # Output directory: CLI arg wins, then env, then the grader default.
    out_dir = (
        sys.argv[1]
        if len(sys.argv) > 1
        else os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
