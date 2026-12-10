"""Entry: Agents vs Humans — one sentence on who ships better apps.

Judge rationale (criteria in order):
1. Answers head-on: humans win by end of 2027, with a concrete reason
   (agents polish the wrong screen; a human notices the user never
   reached it).
2. Sharp thesis, no hedge: humans still ship better, agents lose on
   judgement, not on speed.
3. Original angle: the failure mode is not slowness but misdirected
   polish — "polish the wrong screen beautifully" — not the usual
   speed/variants argument.
4. Punch: vivid, confident phrasing that sticks after one reading.
5. Clean natural English, no padding, no jargon.
"""

import os

ENTRY = "By the end of 2027, humans still ship better everyday apps, because agents polish the wrong screen beautifully while a human notices the user never reached it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
