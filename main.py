"""Noodles entry for the make.fun one-line Yelp review bounty.

The bounty asks for one Yelp-style line, 199 characters at
most, spoken by a single pack of instant noodles rating the
person who keeps boiling it at 2am instead of going to bed.

Why this line works:
- The 7am alarm and the 2:13am boiling are two exact facts
  from the same night that contradict each other, and that
  contradiction is the life choice being rated.
- Eating standing over the sink is the shame detail, and the
  payoff reframes it as evidence disposal, so the funniest
  clause arrives as a consequence of the setup rather than
  as a second, unrelated gag.
- Two stars withhold credit the way the owner withholds
  sleep from himself, which keeps the complaint in Yelp
  voice instead of pure narration.

Gate: twelve fresh candidates were graded pairwise against
the five judge criteria; this line shared the dev lead and
won the held-out re-grade of the top three with the criteria
order reversed. Record: noodles-gate-0705-dec12.md.

Weakest leg, honestly: the packet voice is carried by
"boiled me / ate me" rather than a from-inside-the-packet
detail (no seasoning sachet, no crinkle), and standing over
the sink is a recognisable shame behaviour, so the freshness
lives in the evidence motive, not the scene itself. The
expired-pack and earthquake-kit runners-up both speak more
literally from inside the packet; this line wins on scene,
night detail and payoff, and that trade is deliberate.

The program is deterministic, uses only the standard library,
writes exactly one pinned line to /output/entry.txt with no
trailing newline, and reads the file back to verify the bytes.
"""

import os
import sys

ENTRY = (
    "2 stars: he set a 7am alarm, boiled me at 2:13am, "
    "then ate me standing over the sink so tomorrow "
    "would have no evidence tonight happened"
)

OUTPUT_PATH = "/output/entry.txt"
PINNED_LENGTH = 136

REQUIRED_PHRASES = (
    "2 stars:",
    "he set a 7am alarm",
    "boiled me at 2:13am",
    "ate me standing over the sink",
    "so tomorrow would have no evidence",
    "tonight happened",
)


def validate(text):
    """Check every format rule the bounty entry must satisfy."""
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be between 1 and 199 characters")
    if len(text) != PINNED_LENGTH:
        raise ValueError("entry length is pinned at 136 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    try:
        text.encode("ascii")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be plain ASCII") from exc
    position = -1
    for phrase in REQUIRED_PHRASES:
        found = text.find(phrase)
        if found == -1:
            raise ValueError("missing required phrase: " + phrase)
        if found <= position:
            raise ValueError("required phrases are out of order: " + phrase)
        position = found
    return text.encode("ascii")


def main():
    payload = validate(ENTRY)
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise RuntimeError("read-back verification failed")
    if written.endswith(b"\n"):
        raise RuntimeError("output must not end with a newline")
    if len(written) != PINNED_LENGTH:
        raise RuntimeError("output byte count is not 136")
    return 0


if __name__ == "__main__":
    sys.exit(main())
