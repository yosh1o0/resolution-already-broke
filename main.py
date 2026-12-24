"""One funny line: the New Year's resolution already broken, and how.

Draft candidates:
1. I resolved to wake up at 6 AM, and by January 2nd my alarm had given up on me.
2. My resolution was no snoozing; I snoozed so much my thumb got a promotion.
3. I promised to stop hitting snooze, then treated January 1st as a practice round.

The first candidate has the cleanest setup, but the alarm giving up is a
familiar, gentle ending.

Revision: the final line keeps the snooze resolution, pins the collapse
to 7:40 on January 2nd after nine snoozes for instant relatability,
and escalates the ending into legal absurdity — the phone drafting a
restraining order — so the punchline lands in the back half.
"""

import os
from pathlib import Path

LINE = (
    "I resolved to stop snoozing my alarm; by 7:40 on January 2nd I'd "
    "hit snooze nine times and my phone was drafting a restraining order."
)


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
