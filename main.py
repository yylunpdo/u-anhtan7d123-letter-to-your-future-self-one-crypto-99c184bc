#!/usr/bin/env python3
"""A letter to the future self about one crypto lesson.

This is the entry for make.fun's "Letter to Your Future Self: One Crypto
Lesson" bounty. Running it drops a single short letter into
/output/entry.txt: one memory, one lesson, one closing line. Nothing
else is written, nothing is fetched, and the output never changes
between runs.

The letter is 386 characters long, inside the 1-500 gate:

    Dear future me, remember the night a green candle kept climbing
    and you sold the coin you'd held for months to chase it — then
    watched your old coin double while the new one bled? The chart is
    not the plan. Now I write my exit before I enter, and I hold what
    I understand. If you're reading this years later, ask yourself:
    are you holding, or still chasing? Stay the one who holds. — Me

Why this shape: it opens by talking to the future self, names one
concrete night instead of giving advice in general, turns that night
into a rule — write the exit before entering, hold what you
understand — and ends by asking the reader which kind of holder they
still are.
"""

import os

# The exact letter text, kept as one constant. Its length is fixed at
# 386 characters; the pieces below join into it with single spaces and
# no newline is ever appended when it is written out.
LETTER = (
    "Dear future me, remember the night a green candle kept climbing "
    "and you sold the coin you'd held for months to chase it — then "
    "watched your old coin double while the new one bled? The chart "
    "is not the plan. Now I write my exit before I enter, and I hold "
    "what I understand. If you're reading this years later, ask "
    "yourself: are you holding, or still chasing? Stay the one who "
    "holds. — Me"
)

DESTINATION = "/output/entry.txt"


def write_letter() -> None:
    """Save the letter to /output/entry.txt, exactly as it stands.

    The destination folder is made first when it is missing. The file
    gets the letter and nothing else, so it stays a 386-character
    single text with no trailing newline.
    """
    folder = os.path.dirname(DESTINATION)
    os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8") as out:
        out.write(LETTER)


if __name__ == "__main__":
    write_letter()
