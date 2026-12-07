"""One-line roast of Luis's own Discord standby automation.

The flaw is real and measured, not invented: the discord-check-1min cron is
scheduled every 60 seconds, but a single run takes 2-3 minutes (it often
hits the 180-second timeout), so each run overlaps the next one. The system
spends its life queuing behind itself — a schedule that needs a schedule.
"""

import os
import sys

TEXT = "My Discord-check cron fires every minute but takes three minutes to finish, so it overlaps itself like a manager who double-books every meeting and calls it hustle."


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    # RULES also names /output/entry.txt as the program's output; write it
    # too when the directory is available, but never let it break the run.
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        pass
    sys.stdout.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
