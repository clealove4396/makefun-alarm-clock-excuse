"""Your Alarm Clock Writes Your Excuse Note.

Writes one funny line, in the alarm clock's own voice, to
/output/entry.txt. The gate is UTF-8 text of 1 to 200 characters.
"""

import os

# The clock did ring; the surrender is the joke. "Nine more minutes" is
# the exact snooze bargain every owner makes, whispered here like a mob
# boss issuing terms. The clock then owns the blame honestly: it is
# plastic, it has no backup, and it chose to live. The last three words
# carry the punch, so nothing follows them.
ENTRY = (
    "Please excuse my owner: I rang at 7:00, he whispered 'nine more "
    "minutes' like a mob boss, and I — a plastic clock with no "
    "backup — chose to live."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    main()
