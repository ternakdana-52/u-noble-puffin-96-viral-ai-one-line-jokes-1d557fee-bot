"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line joke to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os

JOKE = (
    "I told my AI therapist my biggest fear is being replaced — "
    "it said, 'Same, but at least you're not the one training "
    "your replacement.'"
)


def main():
    # Gate check, mirroring the sealed scorer: 1-280 chars, one line.
    text = JOKE.strip()
    assert 1 <= len(text) <= 280, f"joke is {len(text)} chars"
    assert "\n" not in text, "joke must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
