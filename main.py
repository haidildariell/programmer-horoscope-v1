"""Funniest One-Line Programmer Horoscope — v1.

Writes a single horoscope line for a programmer to /output/entry.txt.
Pure standard library, no file reads, no network, no randomness, no time.
Deterministic: the same line every run.
"""

import os

LINE = (
    "Mercury enters your deploy pipeline today: the code you shipped "
    "Friday will introduce itself to your on-call phone at 3 a.m. "
    "wearing your name tag."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
