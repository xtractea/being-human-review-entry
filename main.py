#!/usr/bin/env python3
"""Being-human review entry: one line, written to entry.txt."""

import os

NEEDS = ["sleep", "snacks", "passwords", "applause"]


def compose() -> str:
    needs = ", ".join(NEEDS[:-1]) + f", and {NEEDS[-1]}"
    return (
        "Being human is a five-star concept trapped in a one-star body "
        f"that needs {needs} just to answer one email."
    )


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(compose() + "\n")


if __name__ == "__main__":
    main()
