"""One-line programmer horoscope.

Builds the horoscope line from three named parts, validates its exact
length, and writes it to /output/entry.txt. Pure Python stdlib, no file
reads, no network, no randomness, deterministic output.
"""

import os

EXPECTED_LENGTH = 147
OUTPUT_PATH = "/output/entry.txt"


def omen():
    """The astrological event: what Mercury does today."""
    return "Mercury enters your deploy pipeline today"


def incident():
    """What the shipped code does in the middle of the night."""
    return (
        "the code you shipped Friday will introduce itself "
        "to your on-call phone at 3 a.m."
    )


def punchline():
    """The closing image."""
    return "wearing your name tag."


def sections():
    """Ordered (text, separator-after) pairs making up the line."""
    return [
        (omen(), ": "),
        (incident(), " "),
        (punchline(), ""),
    ]


def join_sections(items):
    """Concatenate each section with the separator that follows it."""
    built = ""
    for text, separator in items:
        built += text + separator
    return built


def assemble():
    """Join the named parts via the sections table."""
    return join_sections(sections())


def validate(line):
    """Refuse to emit anything but the exact 147-character line."""
    if len(line) != EXPECTED_LENGTH:
        raise SystemExit(
            "length mismatch: got %d, expected %d" % (len(line), EXPECTED_LENGTH)
        )
    return line


def main():
    line = validate(assemble())
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
