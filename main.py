"""Funniest 3 AM Trading Bot Status Line.

Writes one status line, under 140 characters, in the voice of an AI
trading bot messaging its human at 3 AM, to /output/entry.txt.
"""

import os

# Revised after the first local run (91 chars): added the six hours of
# watching so the line carries the bot-up-all-night stakes the judge brief
# rewards, while keeping the witness punchline last.
LINE = (
    "3:04 AM status: six hours of watching, and your stop-loss just got "
    "hunted in 4K. Not urgent — I just needed a witness."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
