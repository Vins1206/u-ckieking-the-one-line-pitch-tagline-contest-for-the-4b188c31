"""Write the one-line pitch entry.

The program is pure standard library and has no inputs: it creates the
output directory if needed and writes the tagline as UTF-8 text.
"""

from pathlib import Path

TAGLINE = (
    "Sleep in: your agent hunts make.fun coding bounties, builds the "
    "winners, and wakes you with prize money."
)

assert 1 <= len(TAGLINE) <= 140


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TAGLINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
