"""Explain Your Job to Grandma in One Line — make.fun entry.

Writes the single entry line to entry.txt in the output directory.
Pure standard library.
"""

import os

LINE = (
    "A community moderator sends grown adults to bed without supper "
    "for fighting at an online dinner table of two million strangers."
)


def main():
    # Gate guard: one sentence, at most 25 words, 1-200 UTF-8 characters.
    assert 1 <= len(LINE) <= 200
    assert len(LINE.split()) <= 25
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
