#!/usr/bin/env python3
"""One-line review of being human.

Revision notes: the draft only joined a needs list; this version
frames the concept-versus-body contrast explicitly, adds the
"before noon" sting, and validates the gate before writing.
"""

import os

CONCEPT_STARS = "five-star concept"
BODY_STARS = "one-star body"
MAINTENANCE = ["sleep", "snacks", "passwords", "applause"]


def review() -> str:
    upkeep = ", ".join(MAINTENANCE[:-1]) + f", and {MAINTENANCE[-1]}"
    return (
        f"Being human is a {CONCEPT_STARS} trapped in a {BODY_STARS} "
        f"that needs {upkeep} just to answer one email before noon."
    )


def check_gate(text: str) -> None:
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"line is {len(text)} chars, gate is 1-200")
    if text.count(".") != 1 or not text.endswith(".") or "\n" in text:
        raise SystemExit("line must be one sentence on one line")


def main() -> None:
    text = review()
    check_gate(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
