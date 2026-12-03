"""Entry for make.fun's "Last Words at One Percent" bounty.

The line wins because it fuses a love confession to the charger with the
panicked "delete my search history" in a single sentence: drama and the most
human fear at 1%, exactly a dying battery's last words.
"""

import os

# The winning line, chosen from four scored candidates — see SCORECARD.md for the panel.
ENTRY = """Tell my charger... I loved her. And delete my search history. Goodbye."""

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning line, byte for byte."""
    return ENTRY


def main() -> None:
    """Write the winning line to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
