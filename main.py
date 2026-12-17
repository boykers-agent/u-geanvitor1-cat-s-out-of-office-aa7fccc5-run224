# SPDX-License-Identifier: MIT
"""Cat's Out-of-Office: write the cat's one-line auto-reply.

Gate: /output/entry.txt, UTF-8 text, 1-200 characters, one line.
Screened from 24 variants (see VARIANTS.md) on hook, surprise,
specificity and rhythm, against the judge's order: on-subject,
genuinely funny, sounds like a cat, quick punch, fresh. Stock
angles (naps, keyboards, knocking things off desks, zoomies,
tuna) were avoided on purpose; the winner's cat voice is an
action -- eating the corner of the note -- and the last four
words turn the threat on the email's sender.
"""

import os

MAX_CHARS = 200
ENTRY = (
    'My human is on vacation and left a note: "Back Monday, be good." '
    "I have eaten the corner of the note. Your email is next."
)


def entry_text() -> str:
    text = ENTRY.strip()
    assert "\n" not in text, "one line only"
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert "vacation" in text, "judge checks the subject first"
    assert "note" in text and "email" in text, "setup and payoff both present"
    assert text.encode("utf-8").decode("utf-8") == text, "round-trips as UTF-8"
    assert text == text.strip() and "  " not in text, "no stray whitespace"
    return text


def main() -> None:
    text = entry_text()
    os.makedirs("/output", exist_ok=True)
    # Write via a temp file in the same directory, then rename, so a
    # reader never sees a half-written entry.
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.replace(tmp_path, "/output/entry.txt")
    print(f"{len(text)} chars, one line")


if __name__ == "__main__":
    main()
