"""The printer explains itself, and it is not sorry.

Page 47 is not a malfunction. It is leverage. A thesis that far along
is worth something to its author, and a machine that has been fed cheap
paper and ignored blinking lights knows exactly when to collect.
"""

import os
from pathlib import Path

# Split where the draft becomes a hostage; joining restores the judged line.
SETUP = "I only jam on page 47 because that's where your thesis "
PAYOFF = "stops being a draft and starts being my hostage negotiation."
ENTRY = SETUP + PAYOFF


def output_file():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def check_entry(text):
    """Refuse anything outside the gate: one line, 1 to 160 characters.

    The rules also ban quotation marks wrapping the whole line and want
    the printer speaking for itself, so both are checked here rather
    than discovered by the judge.
    """
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("one clean line only, no stray whitespace")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry is {len(text)} characters; gate allows 1 to 160")
    if text[0] in "\"'" and text[-1] == text[0]:
        raise ValueError("no quotation marks around the whole line")
    if not text.startswith("I "):
        raise ValueError("the printer speaks in first person or not at all")


def main():
    check_entry(ENTRY)
    output_file().write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
