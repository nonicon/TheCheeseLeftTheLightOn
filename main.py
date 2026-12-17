"""The Cheese Left the Light On.

Writes one sentence to the output directory: the message a smart fridge
posts to the family group chat after the fourth 2 AM door opening. The
joke pairs a specific late-night snack with a quiet reversal — the food
has stopped being surprised and started expecting its visitor.
"""

import os
from pathlib import Path

# The entry sentence: premise first, punchline in the final words.
LINE = (
    "Fourth 2 AM opening: the shredded cheese has started "
    "leaving the light on for you."
)


def output_dir() -> Path:
    """Return the grader output directory, honouring OUTPUT_DIR."""
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    """Write the single entry sentence as UTF-8 text."""
    if not 1 <= len(LINE) <= 180:
        raise ValueError("entry line must be 1 to 180 characters")
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    # Clean only the contents: the output directory may be a mount point.
    for child in target.iterdir():
        if child.is_file() and child.name != "entry.txt":
            child.unlink()
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
