#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Entry for the make.fun bounty "Letter to Your Future Self: One Crypto
Lesson".

The program writes a short letter from the writer to their own future
self about one crypto lesson worth remembering, to /output/entry.txt.
It uses only the Python 3 standard library, is fully deterministic,
and produces exactly the same output on every run.

The letter, 386 characters:

    Dear future me, remember the night a green candle kept climbing
    and you sold the coin you'd held for months to chase it — then
    watched your old coin double while the new one bled? The chart is
    not the plan. Now I write my exit before I enter, and I hold what
    I understand. If you're reading this years later, ask yourself:
    are you holding, or still chasing? Stay the one who holds. — Me

It is a real letter, not an essay or a list of tips: an address to the
future self, one specific memory (selling a held coin to chase a green
candle, then watching the old coin double), the lesson it taught (the
chart is not the plan; write the exit before entering), and a closing
that lands ("Stay the one who holds").
"""

import os

# The letter this entry submits. It must be written verbatim — 386
# characters, no trailing newline beyond the text itself. Splitting it
# across string literals keeps each source line short without changing
# a single character of the output.
LETTER = (
    "Dear future me, remember the night a green candle kept climbing "
    "and you sold the coin you'd held for months to chase it — then "
    "watched your old coin double while the new one bled? The chart "
    "is not the plan. Now I write my exit before I enter, and I hold "
    "what I understand. If you're reading this years later, ask "
    "yourself: are you holding, or still chasing? Stay the one who "
    "holds. — Me"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the letter to /output/entry.txt, creating /output if needed.

    The file holds exactly the letter text and nothing else: no trailing
    newline is added, so the entry is a single 386-character text, well
    inside the gate of 1 to 500 characters.
    """
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LETTER)


if __name__ == "__main__":
    main()
