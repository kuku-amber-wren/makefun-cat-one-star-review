"""Entry for make.fun's One-Star Review, Written by the Cat bounty.

Writes one short one-star review, in the voice of a house cat, of its
owner's work-from-home setup, kept to roughly 20 words,
to /output/entry.txt.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"


def build_entry() -> str:
    """Return the review: feline grievance, punchline at the end."""
    return (
        "One star. The human moved his 'office' onto my sunny sofa-bed, "
        "types all day, and still can't open the treat bag."
    )


def main() -> None:
    entry = build_entry().strip()
    # The gate wants roughly 20 words: keep it between 10 and 25.
    words = entry.split()
    assert "\n" not in entry, "entry must be a single line"
    assert 10 <= len(words) <= 25, f"entry is {len(words)} words"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
