#!/usr/bin/env python3
"""Doomsday Prediction v2 — make.fun entry.

Writes one doomsday prediction line to /output/entry.txt.
Deterministic, stdlib-only, no network, no reads outside this repo.
"""

import os

DATE = "January 19, 2038"
REASON_BEAT_1 = "Unix time runs out at 03:14:07 and every microwave blinks 12:00 in unison"
REASON_BEAT_2 = "Rachel from Cardholder Services is UN Secretary-General by Thursday"


def build_entry():
    """Assemble the single prediction line from its dated beats."""
    return DATE + ": " + REASON_BEAT_1 + "; " + REASON_BEAT_2


def validate(text):
    """Gate: 1-200 chars, single line, non-blank, UTF-8 encodable."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-blank with no surrounding space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    text.encode("utf-8")
    return text


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = validate(build_entry())
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
