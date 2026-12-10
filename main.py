#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late (make.fun).

Writes exactly one funny excuse to /output/entry.txt: the excuse
someone gives for being late.

The line (52 characters, 11 words):
    Mom texted my boss: 'He's dead.' I was just on mute.

Why this line: Mom opens it (named person, hook in the first two
words), the stakes are real (the boss believes the speaker died),
the scene is a text message that escalated, the detail is concrete
(on mute, mid-call), and the last clause twists the first — the
"death" was just a muted microphone, and the speaker was alive
the whole time. Warm and self-recognising: the reader laughs with
the panic, not at anyone. One breath, no padding.

Self-judge over 3 variants (ATM method, playbook rules 1-9):
  A. "Mom texted my boss: 'He's dead.' I was just on mute."
     (52 chars, 11 words) — CHOSEN. Strongest hook ("Mom texted
     my boss"), the twist reframes the death as a mute button,
     tightest of the three.
  B. "My alarm rang 47 times. I snoozed it 48." (44 chars,
     9 words) — the number twist is excellent and it is the
     punchiest, but the hook is an object and there is no named
     person and no real stakes.
  C. "Grandma hid my keys — said the meeting could wait, I
     couldn't." (60 chars, 12 words) — named person and a nice
     second layer (Grandma's priority vs mine), but 12 words is
     the ceiling and the stakes (hidden keys) are weaker than
     a boss who thinks you died.
"""

import os

LINE = "Mom texted my boss: 'He's dead.' I was just on mute."
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Gate: one line, UTF-8, 1-200 chars; ours is 52."""
    text = line.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars"
    assert "\n" not in text, "line must be a single line"
    assert text.endswith("."), "line must be one sentence"
    return text


def main() -> None:
    text = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
