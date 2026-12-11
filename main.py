#!/usr/bin/env python3
"""The Houseplant's Long Memory.

Writes one line to /output/entry.txt: the note a houseplant leaves
for the person who forgot to water it.

The note stays polite on the surface and cutting underneath: no
rush, the plant has only been holding the same droop since Tuesday,
and the dust on its leaves has learned the person's schedule better
than the person has. One concrete piece of plant life, one line, no
setup and no explanation of the joke -- the plant's own weary,
pointed voice.

Before writing, the entry is validated against the bounty gate in
RULES.txt (UTF-8 text of 1 to 200 characters, not only white space)
and against the one-line form the judge weighs first: a single line
spoken by the houseplant to the person who forgot to water it,
passive-aggressive in tone, with one concrete detail of plant life.
A bad entry fails loudly instead of shipping a text the gate or the
judge would refuse.
"""

import os
import re

ENTRY = (
    "No rush -- I have only been holding this same droop since "
    "Tuesday, and the dust on my leaves has learned your schedule "
    "better than you have."
)

MIN_CHARS = 1
MAX_CHARS = 200
# One concrete piece of plant life the note must carry.
PLANT_DETAILS = ("droop", "leaves", "soil", "fern", "stem", "roots", "pot")
# Open complaints and explanations the brief rules out.
BANNED = ("you never water", "i am dying", "water me", "i hate you")


def validate(text: str) -> None:
    if not text:
        raise SystemExit("entry text is empty")
    if text.strip() == "":
        raise SystemExit("entry text is only white space")
    if len(text) < MIN_CHARS:
        raise SystemExit(
            f"entry text is {len(text)} chars, under the {MIN_CHARS} minimum"
        )
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry text is {len(text)} chars, over the {MAX_CHARS} limit"
        )
    try:
        text.encode("utf-8").decode("utf-8")
    except UnicodeError:
        raise SystemExit("entry text is not valid UTF-8")
    if "\n" in text.strip():
        raise SystemExit("entry text is more than one line")
    if not text.startswith("No rush"):
        raise SystemExit("entry text does not open with polite patience")
    lowered = text.lower()
    if not any(detail in lowered for detail in PLANT_DETAILS):
        raise SystemExit("entry text carries no concrete piece of plant life")
    for banned in BANNED:
        if banned in lowered:
            raise SystemExit(f"entry text is an open complaint: {banned}")
    if text != text.strip():
        raise SystemExit("entry text has leading or trailing white space")


def main() -> None:
    text = ENTRY.strip()
    validate(text)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
