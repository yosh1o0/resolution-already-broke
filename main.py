"""One funny line: the New Year's resolution already broken, and how.

Draft candidates:
1. I resolved to wake up at 6 AM, and by January 2nd my alarm had given up on me.
2. My resolution was no snoozing; I snoozed so much my thumb got a promotion.
3. I promised to stop hitting snooze, then treated January 1st as a practice round.

The first candidate has the cleanest setup, but the alarm giving up is a
familiar, gentle ending.

Revision: the final line keeps the snooze resolution, dates the collapse
to January 2nd for instant relatability, and escalates the ending into
legal absurdity — the phone filing for a restraining order — so the
punchline is bigger than the setup and lands in the back half.
"""

import os
from pathlib import Path

LINE = (
    "I resolved to stop snoozing my alarm, then snoozed it so hard on "
    "January 2nd that my phone filed for a restraining order."
)


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
